#!/usr/bin/env python3
"""Dock manager + command coordinator.

User topics (per robot <name>):
  /<name>/cmd_vel       Twist     drive command (from teleop)
  /<name>/tilt_cmd      Float64   body tilt target in rad (+ = nose up)
  /<name>/dock_request, /<name>/undock_request   Empty
This node turns them into what Gazebo listens to:
  /<name>/drive_cmd     Twist     (docked bots get a command that every wheel set can actually follow)
  /<name>/tilt_target   Float64
and does the docking itself (Gazebo DetachableJoint attach/detach topics).
"""
import math
import time

import rclpy
from geometry_msgs.msg import Twist
from nav_msgs.msg import Odometry
from rclpy.node import Node
from sensor_msgs.msg import JointState
from std_msgs.msg import Empty, Float64, String

HALF = 0.05          # half of the cube edge
FRONT_TIP = 0.065    # robot centre -> outer face of the front wheel (0.05 + 0.005 gap + 0.01 width)
LEN = 0.1            # length scale used to make (vx, vy, w) dimensionally consistent
TILT_MAX = 0.2       # rad, user tilt command is clamped to this


def yaw_of(q):
    return math.atan2(2 * (q.w * q.z + q.x * q.y), 1 - 2 * (q.y * q.y + q.z * q.z))


def wrap(a):
    return math.atan2(math.sin(a), math.cos(a))


def feasible_commands(group, pose, k, v, w):
    """Project the command (v, w) given to robot k onto the motions the whole docked group can do.

    Every robot's wheels forbid sideways sliding. Writing the group motion as a planar twist
    (vx, vy, w) about robot k's centre, each robot i gives one constraint
        n_i . (v_ref + w x d_i) = 0     (n_i: its sideways direction, d_i: offset from k)
    We remove the part of the requested twist that violates them, then convert the result back to a
    (forward speed, turn rate) pair for every robot. Returns {name: (v, w)}.
    """
    xk, yk, thk = pose[k]
    req = [v * math.cos(thk), v * math.sin(thk), w * LEN]
    basis = []
    for i in group:
        xi, yi, thi = pose[i]
        dx, dy = xi - xk, yi - yk
        nx, ny = -math.sin(thi), math.cos(thi)
        row = [nx, ny, (-nx * dy + ny * dx) / LEN]
        for q in basis:
            d = sum(a * b for a, b in zip(row, q))
            row = [a - d * b for a, b in zip(row, q)]
        n = math.sqrt(sum(a * a for a in row))
        if n > 1e-6:
            basis.append([a / n for a in row])
    tw = list(req)
    for q in basis:
        d = sum(a * b for a, b in zip(tw, q))
        tw = [a - d * b for a, b in zip(tw, q)]
    vx, vy, wl = tw
    wg = wl / LEN
    out = {}
    for i in group:
        xi, yi, thi = pose[i]
        dx, dy = xi - xk, yi - yk
        vix, viy = vx - wg * dy, vy + wg * dx
        out[i] = (vix * math.cos(thi) + viy * math.sin(thi), wg)
    return out


class DockManager(Node):
    def __init__(self):
        super().__init__('dock_manager')
        self.robots = list(self.declare_parameter('robots', ['bot1', 'bot2']).value)
        pair_list = self.declare_parameter('pairs', ['bot1:bot2']).value
        self.pairs = {tuple(p.split(':')) for p in pair_list}   # (attacker, target) with a dock plugin
        self.gap_tol = self.declare_parameter('gap_tol', 0.02).value        # m, wheel face to back face
        self.lat_tol = self.declare_parameter('lat_tol', 0.03).value        # m, sideways offset
        self.yaw_tol = math.radians(self.declare_parameter('yaw_tol_deg', 10.0).value)
        self.tilt_tol = math.radians(self.declare_parameter('tilt_tol_deg', 3.0).value)
        self.cmd_timeout = self.declare_parameter('cmd_timeout', 0.3).value  # s

        self.pose = {}          # name -> (x, y, yaw) in the world frame
        self.tilt = {}          # name -> current tilt joint angle
        self.cmd = {}           # name -> last (v, w) from the user
        self.cmd_time = {}      # name -> last time a NON-zero drive command arrived
        self.tilt_cmd = {}      # name -> last user tilt target
        self.tilt_warn = {}
        self.docked = {}        # attacker -> target
        self.ready_at = None
        self.initialized = False
        self.attach_pub, self.detach_pub = {}, {}
        self.status_pub, self.drive_pub, self.tilt_pub = {}, {}, {}

        for a in self.robots:
            self.status_pub[a] = self.create_publisher(String, f'/{a}/dock_status', 10)
            self.drive_pub[a] = self.create_publisher(Twist, f'/{a}/drive_cmd', 10)
            self.tilt_pub[a] = self.create_publisher(Float64, f'/{a}/tilt_target', 10)
            self.create_subscription(Odometry, f'/{a}/ground_truth',
                                     lambda m, a=a: self.on_odom(a, m), 10)
            self.create_subscription(JointState, f'/{a}/joint_states',
                                     lambda m, a=a: self.on_joints(a, m), 10)
            self.create_subscription(Twist, f'/{a}/cmd_vel',
                                     lambda m, a=a: self.on_cmd(a, m), 10)
            self.create_subscription(Float64, f'/{a}/tilt_cmd',
                                     lambda m, a=a: self.on_tilt_cmd(a, m), 10)
            self.create_subscription(Empty, f'/{a}/dock_request',
                                     lambda m, a=a: self.dock(a), 10)
            self.create_subscription(Empty, f'/{a}/undock_request',
                                     lambda m, a=a: self.undock(a), 10)
            for b in self.robots:
                if (a, b) in self.pairs:
                    self.attach_pub[(a, b)] = self.create_publisher(Empty, f'/{a}/dock/{b}/attach', 10)
                    self.detach_pub[(a, b)] = self.create_publisher(Empty, f'/{a}/dock/{b}/detach', 10)
        self.create_timer(0.5, self.tick)
        self.create_timer(0.05, self.control)
        self.get_logger().info(f'Dock manager up for {self.robots}, dock pairs {sorted(self.pairs)}')

    # ---------------- inputs ----------------
    def on_odom(self, name, msg):
        p = msg.pose.pose
        self.pose[name] = (p.position.x, p.position.y, yaw_of(p.orientation))

    def on_joints(self, name, msg):
        if 'tilt_joint' in msg.name:
            self.tilt[name] = msg.position[msg.name.index('tilt_joint')]

    def on_cmd(self, name, msg):
        self.cmd[name] = (msg.linear.x, msg.angular.z)
        if abs(msg.linear.x) > 1e-6 or abs(msg.angular.z) > 1e-6:
            self.cmd_time[name] = time.monotonic()

    def on_tilt_cmd(self, name, msg):
        val = max(-TILT_MAX, min(TILT_MAX, msg.data))
        carrier = next((a for a, b in self.docked.items() if b == name), None)
        if carrier is not None and abs(val) > 0.01:
            if time.monotonic() - self.tilt_warn.get(name, 0.0) > 3.0:
                self.tilt_warn[name] = time.monotonic()
                self.say(name, f'cannot tilt: it is carried by {carrier}. Tilt {carrier} instead '
                               f'(the docked bot follows).')
            return
        self.tilt_cmd[name] = val

    # ---------------- startup ----------------
    def tick(self):
        # The Gazebo plugin starts with its pair attached; release it once, after all bots exist.
        if self.initialized or len(self.pose) < len(self.robots):
            return
        if self.ready_at is None:
            self.ready_at = time.monotonic()
        elif time.monotonic() - self.ready_at > 2.0:
            for pub in self.detach_pub.values():
                pub.publish(Empty())
            self.initialized = True
            self.get_logger().info('Initial joints released - docking is available')

    # ---------------- command coordination ----------------
    def groups(self):
        parent = {r: r for r in self.robots}

        def find(x):
            while parent[x] != x:
                x = parent[x]
            return x
        for a, b in self.docked.items():
            parent[find(a)] = find(b)
        out = {}
        for r in self.robots:
            out.setdefault(find(r), []).append(r)
        return list(out.values())

    def control(self):
        now = time.monotonic()
        carried = set(self.docked.values())
        for g in self.groups():
            drive = {n: (0.0, 0.0) for n in g}
            if len(g) == 1 or all(n in self.pose for n in g):
                active, newest = None, -1.0
                for n in g:
                    t = self.cmd_time.get(n)
                    if t is not None and now - t < self.cmd_timeout and t > newest:
                        active, newest = n, t
                if active is not None:
                    v, w = self.cmd[active]
                    drive = ({g[0]: (v, w)} if len(g) == 1
                             else feasible_commands(g, self.pose, active, v, w))
            for n, (v, w) in drive.items():
                t = Twist()
                t.linear.x, t.angular.z = float(v), float(w)
                self.drive_pub[n].publish(t)
        for n in self.robots:
            target = 0.0 if n in carried else self.tilt_cmd.get(n, 0.0)
            self.tilt_pub[n].publish(Float64(data=float(target)))

    # ---------------- docking ----------------
    def metrics(self, a, b):
        """Where a's front wheel face is relative to b's back face."""
        ax, ay, ayaw = self.pose[a]
        bx, by, byaw = self.pose[b]
        px = ax + FRONT_TIP * math.cos(ayaw)
        py = ay + FRONT_TIP * math.sin(ayaw)
        dx, dy = px - bx, py - by
        lx = math.cos(byaw) * dx + math.sin(byaw) * dy
        ly = -math.sin(byaw) * dx + math.cos(byaw) * dy
        gap = -HALF - lx                     # >0: still in front of the back face
        return gap, abs(ly), abs(wrap(ayaw - byaw))

    def say(self, name, text):
        self.status_pub[name].publish(String(data=text))
        self.get_logger().info(f'[{name}] {text}')

    def dock(self, a):
        if not self.initialized:
            return self.say(a, 'not ready yet (waiting for simulation poses)')
        if a in self.docked:
            return self.say(a, f'already docked to {self.docked[a]}')
        best = None
        for b in self.robots:
            if (a, b) not in self.pairs or b not in self.pose or a not in self.pose:
                continue
            gap, lat, dyaw = self.metrics(a, b)
            d = math.hypot(gap, lat)
            if best is None or d < best[0]:
                best = (d, b, gap, lat, dyaw)
        if best is None:
            return self.say(a, 'this bot has no dock partner configured')
        _, b, gap, lat, dyaw = best
        ok = (-0.01 <= gap <= self.gap_tol and lat <= self.lat_tol and dyaw <= self.yaw_tol)
        info = f'gap {gap * 100:.1f} cm, sideways {lat * 100:.1f} cm, heading diff {math.degrees(dyaw):.0f} deg'
        if not ok:
            return self.say(a, f'NOT in range of {b} ({info}); need gap <= {self.gap_tol * 100:.0f} cm, '
                               f'sideways <= {self.lat_tol * 100:.0f} cm, heading <= {math.degrees(self.yaw_tol):.0f} deg')
        ta, tb = self.tilt.get(a, 0.0), self.tilt.get(b, 0.0)
        if abs(ta) > self.tilt_tol or abs(tb) > self.tilt_tol:
            return self.say(a, f'level both bots before docking (tilt {a} {math.degrees(ta):.1f} deg, '
                               f'{b} {math.degrees(tb):.1f} deg)')
        self.attach_pub[(a, b)].publish(Empty())
        self.docked[a] = b
        self.say(a, f'DOCKED to {b} ({info})')

    def undock(self, a):
        b = self.docked.pop(a, None)
        if b is None:
            return self.say(a, 'not docked')
        self.detach_pub[(a, b)].publish(Empty())
        self.say(a, f'undocked from {b}')


def main():
    rclpy.init()
    node = DockManager()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
