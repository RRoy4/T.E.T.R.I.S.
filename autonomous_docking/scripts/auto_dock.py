#!/usr/bin/env python3
"""Autonomous navigation and docking node (6-state FSM with front-approach detour)."""
import math
import rclpy
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node
from nav_msgs.msg import Odometry
from geometry_msgs.msg import Twist
from std_msgs.msg import Empty, String

FRONT_FACE = 0.078   # m, cube center to front wheel outer face
BACK_FACE = 0.050    # m, cube center to back face

STAGE_DIST = 0.35    # m, staging point distance behind target center
DETOUR_DIST = 0.35   # m, lateral clearance when starting in front of target
MAX_LIN = 0.25       # m/s
MAX_ANG = 1.0        # rad/s
APPROACH_MIN = 0.03  # m/s
APPROACH_MAX = 0.10  # m/s

TRIGGER_GAP = 0.015  # m (1.5 cm)
TRIGGER_LAT = 0.004  # m (4.0 mm)
TRIGGER_YAW = math.radians(4.0)


def quat_to_yaw(q) -> float:
    siny_cosp = 2.0 * (q.w * q.z + q.x * q.y)
    cosy_cosp = 1.0 - 2.0 * (q.y * q.y + q.z * q.z)
    return math.atan2(siny_cosp, cosy_cosp)


def wrap_angle(a: float) -> float:
    return math.atan2(math.sin(a), math.cos(a))


def clamp(val: float, lo: float, hi: float) -> float:
    return max(lo, min(hi, val))


class AutoDock(Node):
    def __init__(self):
        super().__init__('auto_dock')
        self.chaser = self.declare_parameter('chaser', 'bot1').value
        self.target = self.declare_parameter('target', 'bot2').value

        self.pose_a = None
        self.pose_b = None
        self.state = 'INIT'
        self.detour_sign = 1.0

        self.create_subscription(Odometry, f'/{self.chaser}/ground_truth', self.on_pose_a, 10)
        self.create_subscription(Odometry, f'/{self.target}/ground_truth', self.on_pose_b, 10)
        self.create_subscription(String, f'/{self.chaser}/dock_status', self.on_status, 10)

        self.cmd_pub = self.create_publisher(Twist, f'/{self.chaser}/cmd_vel', 10)
        self.dock_pub = self.create_publisher(Empty, f'/{self.chaser}/dock_request', 10)

        self.create_timer(0.05, self.loop)
        self.get_logger().info(f'AutoDock started: {self.chaser} -> {self.target}')

    def on_pose_a(self, msg: Odometry):
        p = msg.pose.pose.position
        self.pose_a = (p.x, p.y, quat_to_yaw(msg.pose.pose.orientation))

    def on_pose_b(self, msg: Odometry):
        p = msg.pose.pose.position
        self.pose_b = (p.x, p.y, quat_to_yaw(msg.pose.pose.orientation))

    def on_status(self, msg: String):
        text = msg.data
        self.get_logger().info(f'[dock_status] {text}')
        if self.state == 'WAIT_DOCK':
            if 'DOCKED' in text:
                self.set_state('DONE')
                rclpy.shutdown()
            elif any(k in text for k in ('NOT in range', 'gave up', 'missed')):
                self.get_logger().warn('Docking failed; retrying from INIT.')
                self.set_state('INIT')

    def set_state(self, new_state: str):
        if self.state != new_state:
            self.get_logger().info(f'State: {self.state} -> {new_state}')
            self.state = new_state

    def send_vel(self, v: float, w: float):
        msg = Twist()
        msg.linear.x = float(v)
        msg.angular.z = float(w)
        self.cmd_pub.publish(msg)

    def drive_to_point(self, tx: float, ty: float, tol: float) -> bool:
        """Proportional go-to-point controller. Returns True when within tol."""
        xa, ya, ya_yaw = self.pose_a
        dx, dy = tx - xa, ty - ya
        dist = math.hypot(dx, dy)
        if dist < tol:
            self.send_vel(0.0, 0.0)
            return True
        alpha = wrap_angle(math.atan2(dy, dx) - ya_yaw)
        v = 0.0 if abs(alpha) > math.radians(20.0) else clamp(0.8 * dist * math.cos(alpha), 0.0, MAX_LIN)
        w = clamp(2.0 * alpha, -MAX_ANG, MAX_ANG)
        self.send_vel(v, w)
        return False

    def compute_dock_error(self):
        xa, ya, ya_yaw = self.pose_a
        xb, yb, yb_yaw = self.pose_b

        fx = xa + FRONT_FACE * math.cos(ya_yaw)
        fy = ya + FRONT_FACE * math.sin(ya_yaw)
        bx = xb - BACK_FACE * math.cos(yb_yaw)
        by = yb - BACK_FACE * math.sin(yb_yaw)

        dx, dy = bx - fx, by - fy
        c, s = math.cos(yb_yaw), math.sin(yb_yaw)
        gap = c * dx + s * dy
        side = -s * dx + c * dy
        yaw_err = wrap_angle(yb_yaw - ya_yaw)
        return gap, side, yaw_err

    def loop(self):
        if self.pose_a is None or self.pose_b is None:
            return

        xb, yb, yb_yaw = self.pose_b
        gap, side, yaw_err = self.compute_dock_error()

        if self.state == 'INIT':
            if gap < 0.05:
                self.detour_sign = 1.0 if side < 0 else -1.0
                self.set_state('DETOUR')
            else:
                self.set_state('STAGING')

        elif self.state == 'DETOUR':
            wx = xb - DETOUR_DIST * self.detour_sign * math.sin(yb_yaw)
            wy = yb + DETOUR_DIST * self.detour_sign * math.cos(yb_yaw)
            if self.drive_to_point(wx, wy, 0.05):
                self.set_state('STAGING')

        elif self.state == 'STAGING':
            sx = xb - STAGE_DIST * math.cos(yb_yaw)
            sy = yb - STAGE_DIST * math.sin(yb_yaw)
            if self.drive_to_point(sx, sy, 0.03):
                self.set_state('ALIGN')

        elif self.state == 'ALIGN':
            if abs(yaw_err) < math.radians(1.7):
                self.send_vel(0.0, 0.0)
                self.set_state('APPROACH')
                return
            self.send_vel(0.0, clamp(2.5 * yaw_err, -MAX_ANG, MAX_ANG))

        elif self.state == 'APPROACH':
            if gap <= TRIGGER_GAP:
                self.send_vel(0.0, 0.0)
                if abs(side) <= TRIGGER_LAT and abs(yaw_err) <= TRIGGER_YAW:
                    self.set_state('DOCK')
                else:
                    self.get_logger().warn(
                        f'Misaligned at gap={gap*100:.1f}cm (side={side*100:.1f}cm, '
                        f'yaw={math.degrees(yaw_err):.1f}deg). Retrying.'
                    )
                    self.set_state('INIT')
                return
            v = clamp(0.4 * gap, APPROACH_MIN, APPROACH_MAX)
            w = clamp(2.5 * yaw_err + 8.0 * side, -0.6, 0.6)
            self.send_vel(v, w)

        elif self.state == 'DOCK':
            self.send_vel(0.0, 0.0)
            self.dock_pub.publish(Empty())
            self.set_state('WAIT_DOCK')


def main():
    rclpy.init()
    node = AutoDock()
    try:
        rclpy.spin(node)
    except (KeyboardInterrupt, ExternalShutdownException):
        pass
    finally:
        if rclpy.ok():
            node.send_vel(0.0, 0.0)
        node.destroy_node()
        rclpy.try_shutdown()


if __name__ == '__main__':
    main()
