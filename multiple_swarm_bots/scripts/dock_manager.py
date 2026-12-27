#!/usr/bin/env python3
"""Docking, latching and driving for any number of robots.

Any robot's front wheel can dock to any other robot's back face, so robots build up into chains.
The front wheel carries a motor-driven latch: docking presses the two robots together, turns the
wheel until its four hooks face the windows in the back of the other robot, runs the latch motor,
and only then holds the robots together.
A docked chain drives as one body: whichever of its robots was commanded last leads, and every
robot gets the wheel command that matches the motion the whole chain can make.
"""
import math
from dataclasses import dataclass

import numpy as np
import rclpy
from geometry_msgs.msg import Twist
from nav_msgs.msg import Odometry
from rclpy.executors import ExternalShutdownException
from rclpy.impl.implementation_singleton import rclpy_implementation as _rclpy
from rclpy.node import Node
from sensor_msgs.msg import JointState
from std_msgs.msg import Empty, Float64, String

RCLError = _rclpy.RCLError

# Robot dimensions, metres (keep in step with urdf/robot.urdf.xacro)
FRONT_FACE = 0.078          # cube centre to the outer face of the front wheel
BACK_FACE = 0.05            # cube centre to the back face
MAX_TILT = 0.2              # rad
DOCKED_SPIN = 1.0           # rad/s, front wheel limit while it turns another robot
LENGTH = 0.1                # metres per radian when weighing turning against sliding
LATCH_OPEN, LATCH_CLOSED = 0.0, math.pi / 2     # latch motor angle, rad
LATCH_FREE = math.radians(60)   # below this motor angle the hooks have let go of the other plate
HOOK_REACH = 0.0015         # the hooks only catch the other plate if the gap is below this
PRESS_GAP = 0.0005          # press the robots together until the gap is below this
PRESS_SPEED = 0.03          # m/s
LATCH_TOL = 0.03            # rad
HOOK_TOL = 0.03             # rad, how exactly the hooks must face the windows
STEP_TIME = 15.0            # seconds allowed for each step of docking (slow simulations need it)


def rotation(q):
    x, y, z, w = q.x, q.y, q.z, q.w
    return np.array([
        [1 - 2 * (y * y + z * z), 2 * (x * y - z * w), 2 * (x * z + y * w)],
        [2 * (x * y + z * w), 1 - 2 * (x * x + z * z), 2 * (y * z - x * w)],
        [2 * (x * z - y * w), 2 * (y * z + x * w), 1 - 2 * (x * x + y * y)]])


class Robot:
    def __init__(self):
        self.pos = None                 # cube centre in the world
        self.rot = None                 # 3x3 rotation, columns = robot x, y, z axes
        self.cmd = (0.0, 0.0)           # requested forward speed, turn rate
        self.cmd_time = -math.inf       # last command of any kind
        self.lead_time = -math.inf      # last non-zero command
        self.wheel = 0.0                # front wheel angle
        self.latch = 0.0                # latch motor angle

    def nose_up(self):
        return math.asin(max(-1.0, min(1.0, self.rot[2, 0])))


@dataclass
class Job:
    carried: str
    state: str                          # press > align > close > hold, or open > fold
    deadline: float


class DockManager(Node):
    def __init__(self):
        super().__init__('dock_manager')
        names = self.declare_parameter('robots', ['bot1', 'bot2']).value
        self.gap_tol = self.declare_parameter('gap_tol', 0.02).value
        self.lat_tol = self.declare_parameter('lat_tol', 0.005).value
        self.yaw_tol = self.declare_parameter('yaw_tol_deg', 5.0).value
        self.tilt_tol = self.declare_parameter('tilt_tol_deg', 3.0).value
        self.cmd_timeout = self.declare_parameter('cmd_timeout', 0.3).value

        self.robots = {n: Robot() for n in names}
        self.docks = None               # {carrier: carried}, as reported by Gazebo
        self.jobs = {}                  # {carrier: Job}, docking or undocking in progress
        self.ready = False

        self.dock_pub = self.create_publisher(String, '/swarm/dock_cmd', 10)
        self.create_subscription(String, '/swarm/docks', self.on_docks, 10)
        self.drive_pub, self.tilt_pub, self.spin_pub = {}, {}, {}
        self.latch_pub, self.status_pub = {}, {}
        for n in names:
            self.drive_pub[n] = self.create_publisher(Twist, f'/{n}/drive_cmd', 10)
            self.tilt_pub[n] = self.create_publisher(Float64, f'/{n}/tilt_target', 10)
            self.spin_pub[n] = self.create_publisher(Float64, f'/{n}/front_wheel_target', 10)
            self.latch_pub[n] = self.create_publisher(Float64, f'/{n}/latch_target', 10)
            self.status_pub[n] = self.create_publisher(String, f'/{n}/dock_status', 10)
            for msg, topic, callback in (
                    (Odometry, 'ground_truth', self.on_pose),
                    (JointState, 'joint_states', self.on_joints),
                    (Twist, 'cmd_vel', self.on_cmd),
                    (Float64, 'tilt_cmd', self.on_tilt),
                    (Float64, 'front_wheel_cmd', self.on_spin),
                    (Empty, 'dock_request', self.on_dock),
                    (Empty, 'undock_request', self.on_undock)):
                self.create_subscription(
                    msg, f'/{n}/{topic}', lambda m, n=n, cb=callback: cb(n, m), 10)
        self.create_timer(0.05, self.update)

    def now(self):
        return self.get_clock().now().nanoseconds * 1e-9

    def say(self, name, text):
        self.get_logger().info(f'[{name}] {text}')
        self.status_pub[name].publish(String(data=text))

    # ---- input ---------------------------------------------------------------------------

    def on_pose(self, name, msg):
        p = msg.pose.pose.position
        self.robots[name].pos = np.array([p.x, p.y, p.z])
        self.robots[name].rot = rotation(msg.pose.pose.orientation)

    def on_joints(self, name, msg):
        angles = dict(zip(msg.name, msg.position))
        self.robots[name].wheel = angles.get('front_wheel_joint', 0.0)
        self.robots[name].latch = angles.get('latch_motor_joint', 0.0)

    def on_cmd(self, name, msg):
        r = self.robots[name]
        r.cmd = (msg.linear.x, msg.angular.z)
        r.cmd_time = self.now()
        if any(r.cmd):
            r.lead_time = r.cmd_time

    def on_docks(self, msg):
        self.docks = dict(pair.split('>') for pair in msg.data.split())

    # ---- docking -------------------------------------------------------------------------

    def carrier_of(self, name):
        return next((a for a, b in self.docks.items() if b == name), None)

    def chain(self, name):
        """All robots docked together with this one, rearmost first."""
        while (behind := self.carrier_of(name)) is not None:
            name = behind
        out = [name]
        while out[-1] in self.docks:
            out.append(self.docks[out[-1]])
        return out

    def describe(self, name):
        chain = self.chain(name)
        return 'Chain: ' + ' > '.join(chain) if len(chain) > 1 else f'{name} is on its own'

    def fit(self, a, b):
        """How well a's front wheel lines up with b's back: gap, sideways, height, heading."""
        ra, rb = self.robots[a], self.robots[b]
        face = ra.pos + FRONT_FACE * ra.rot[:, 0]
        back = rb.pos - BACK_FACE * rb.rot[:, 0]
        gap, side, height = rb.rot.T @ (back - face)
        angle = math.degrees(math.acos(max(-1.0, min(1.0, ra.rot[:, 0] @ rb.rot[:, 0]))))
        return gap, side, height, angle

    def in_range(self, a, b, max_gap=None):
        gap, side, height, angle = self.fit(a, b)
        return (abs(gap) <= (max_gap or self.gap_tol) and math.hypot(side, height) <= self.lat_tol
                and angle <= self.yaw_tol)

    def hook_error(self, a, b):
        """Angle a's front wheel must turn for its hooks to face the windows, 90 deg apart."""
        c, s = math.cos(self.robots[a].wheel), math.sin(self.robots[a].wheel)
        wheel = self.robots[a].rot @ np.array([[1, 0, 0], [0, c, -s], [0, s, c]])
        rel = self.robots[b].rot.T @ wheel
        angle = math.atan2(rel[2, 1], rel[1, 1])
        return round(angle / (math.pi / 2)) * (math.pi / 2) - angle

    def on_dock(self, name, _):
        if not self.ready:
            return self.say(name, self.waiting_for())
        if name in self.jobs:
            return self.say(name, 'still working on the last request')
        if name in self.docks:
            return self.say(name, f'front is already docked to {self.docks[name]}')
        own = self.chain(name)
        taken = set(self.docks.values()) | {job.carried for job in self.jobs.values()}
        others = [n for n in self.robots if n not in own and n not in taken]
        if not others:
            return self.say(name, 'there is no robot with a free back face')

        fits = {n: self.fit(name, n) for n in others}

        def error(n):
            gap, side, height, angle = fits[n]
            # A robot facing us or beside us has no reachable back face: list it last.
            return math.hypot(gap, side, height) + (0 if angle < 90 else 100)
        target = min(others, key=error)
        gap, side, height, angle = fits[target]
        if not self.in_range(name, target):
            return self.say(
                name, f'NOT in range. Nearest is {target}: gap {gap * 100:.1f} cm '
                f'(max {self.gap_tol * 100:.1f}), sideways {side * 100:.1f} cm '
                f'(max {self.lat_tol * 100:.1f}), heading {angle:.0f} deg '
                f'(max {self.yaw_tol:.0f})')
        tilted = [n for n in (name, target)
                  if abs(math.degrees(self.robots[n].nose_up())) > self.tilt_tol]
        if tilted:
            return self.say(name, f'level both bots first (tilted: {", ".join(tilted)})')
        self.jobs[name] = Job(target, 'press', self.now() + STEP_TIME)
        self.say(name, f'pressing against {target}')

    def on_undock(self, name, _):
        if not self.ready:
            return self.say(name, self.waiting_for())
        carrier = name if name in self.docks else self.carrier_of(name)
        if carrier is None:
            return self.say(name, 'is not docked')
        if carrier in self.jobs:
            return self.say(name, 'still working on the last request')
        if carrier != name:
            self.say(name, f'front is free, so releasing the back from {carrier}')
        self.jobs[carrier] = Job(self.docks[carrier], 'open', self.now() + STEP_TIME)
        self.say(carrier, f'opening the latch on {self.docks[carrier]}')

    def waiting_for(self):
        missing = [n for n, r in self.robots.items() if r.pos is None]
        if missing:
            return f'not ready yet, waiting for {", ".join(missing)} to spawn'
        if self.docks is None:
            return ('not ready yet, waiting for the SwarmDock plugin; if this does not go away, '
                    'look for SwarmDock errors in the launch terminal')
        return ''

    def work(self, name, job, now):
        """One step of docking or undocking. Each state hands over to the next when it is done."""
        robot, carried = self.robots[name], job.carried

        def go(state):
            job.state, job.deadline = state, now + STEP_TIME

        if now > job.deadline:
            self.say(name, f'gave up: the "{job.state}" step with {carried} took too long')
            if job.state == 'open':         # still docked, so close the latch again
                self.latch_pub[name].publish(Float64(data=LATCH_CLOSED))
                del self.jobs[name]
            elif job.state == 'fold':
                del self.jobs[name]
            else:
                go('fold')
            return

        if job.state == 'press':            # drive() creeps forward until the faces touch
            if self.fit(name, carried)[0] < PRESS_GAP:
                go('align')
        elif job.state == 'align':          # turn the front wheel until the hooks face the windows
            error = self.hook_error(name, carried)
            aligned = abs(error) < HOOK_TOL
            speed = 0.0 if aligned else max(-1.0, min(1.0, 4 * error))
            self.spin_pub[name].publish(Float64(data=speed))
            if aligned:
                self.say(name, 'closing the latch')
                go('close')
        elif job.state == 'close':          # run the latch motor
            self.latch_pub[name].publish(Float64(data=LATCH_CLOSED))
            if robot.latch > LATCH_CLOSED - LATCH_TOL:
                if self.in_range(name, carried, HOOK_REACH):
                    go('hold')
                else:
                    self.say(name, f'the hooks missed {carried}, opening them again')
                    go('fold')
        elif job.state == 'hold':           # the hooks have caught: hold the robots together
            if self.docks.get(name) == carried:
                del self.jobs[name]
                self.say(name, f'DOCKED to {carried}, latch closed. {self.describe(name)}')
            else:
                self.dock_pub.publish(String(data=f'attach {name} {carried}'))
        elif job.state == 'open':           # run the latch motor back, let go once hooks are clear
            self.latch_pub[name].publish(Float64(data=LATCH_OPEN))
            if name not in self.docks:
                self.say(name, f'UNDOCKED from {carried}. {self.describe(name)}')
                go('fold')
            elif robot.latch < LATCH_FREE:
                self.dock_pub.publish(String(data=f'detach {name} {carried}'))
        elif job.state == 'fold':           # finish folding the hooks away
            self.latch_pub[name].publish(Float64(data=LATCH_OPEN))
            if robot.latch < LATCH_OPEN + LATCH_TOL:
                del self.jobs[name]

    # ---- tilting and front wheel -------------------------------------------------------------------------

    def on_tilt(self, name, msg):
        carrier = self.carrier_of(name) if self.docks else None
        if carrier is not None:
            return self.say(name, f'is held by {carrier} and cannot tilt; '
                                  f'tilt {self.chain(name)[0]} instead')
        self.tilt_pub[name].publish(Float64(data=max(-MAX_TILT, min(MAX_TILT, msg.data))))

    def on_spin(self, name, msg):
        """Front wheel speed. A docked front wheel turns the robots it holds, so go gently."""
        if name in self.jobs:
            return                      # the latch is using the wheel
        limit = DOCKED_SPIN if self.docks and name in self.docks else math.inf
        self.spin_pub[name].publish(Float64(data=max(-limit, min(limit, msg.data))))

    # ---- driving -------------------------------------------------------------------------

    def update(self):
        now = self.now()
        for name, job in list(self.jobs.items()):
            self.work(name, job, now)
        if not self.ready:
            if self.waiting_for():
                return
            self.ready = True
            self.get_logger().info(f'{len(self.robots)} robots ready - docking is available')

        todo = set(self.robots)
        while todo:
            chain = self.chain(todo.pop())
            todo -= set(chain)
            self.drive(chain, now)

    def drive(self, chain, now):
        leader = max(chain, key=lambda n: self.robots[n].lead_time)
        lead = self.robots[leader]
        speed, turn = lead.cmd if now - lead.cmd_time < self.cmd_timeout else (0.0, 0.0)
        if any(n in chain or job.carried in chain for n, job in self.jobs.items()):
            speed = turn = 0.0          # stand still while a latch is moving
            for n, job in self.jobs.items():
                if n in chain and job.state == 'press':
                    leader, lead, speed = n, self.robots[n], PRESS_SPEED
        if len(chain) == 1:
            return self.send(leader, speed, turn)

        # Chain motion as (vx, vy, turn * LENGTH) at the leader. Wheels cannot slide sideways, so
        # each robot standing on its wheels rules out motion along its own axle.
        rolling, axles = {}, []
        for n in chain:
            r = self.robots[n]
            axle = r.rot[:2, 1]
            flat = np.linalg.norm(axle)
            if flat < 0.9:              # rolled on its side: its wheels do not touch the ground
                continue
            axle = axle / flat
            offset = r.pos[:2] - lead.pos[:2]
            rolling[n] = (axle, offset)
            axles.append([axle[0], axle[1],
                          (axle[1] * offset[0] - axle[0] * offset[1]) / LENGTH])
        motion = np.zeros(3)
        if leader in rolling and (speed or turn):
            axle = rolling[leader][0]
            wanted = np.array([axle[1] * speed, -axle[0] * speed, turn * LENGTH])
            # Keep the motions no axle objects to. Robots are never docked perfectly straight, so
            # with 3 or more there may be none; then use the one they object to least.
            _, size, directions = np.linalg.svd(np.array(axles))
            size = np.append(size, np.zeros(3 - len(size)))
            allowed = [d for i, d in enumerate(directions) if size[i] < 1e-3 or i == 2]
            motion = sum((wanted @ d) * d for d in allowed)

        spin = motion[2] / LENGTH
        for n in chain:
            if n not in rolling:
                self.send(n, 0.0, 0.0)
                continue
            axle, offset = rolling[n]
            v = motion[:2] + spin * np.array([-offset[1], offset[0]])
            upright = 1.0 if self.robots[n].rot[2, 2] > 0 else -1.0
            self.send(n, v @ np.array([axle[1], -axle[0]]), spin * upright)

    def send(self, name, speed, turn):
        msg = Twist()
        msg.linear.x, msg.angular.z = float(speed), float(turn)
        self.drive_pub[name].publish(msg)


def main():
    rclpy.init()
    node = DockManager()
    try:
        rclpy.spin(node)
    except (KeyboardInterrupt, ExternalShutdownException):
        pass
    except RCLError:
        if rclpy.ok():                  # anything but Ctrl-C arriving mid-cycle is a real error
            raise
    finally:
        node.destroy_node()
        rclpy.try_shutdown()


if __name__ == '__main__':
    main()
