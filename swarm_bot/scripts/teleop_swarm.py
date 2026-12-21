#!/usr/bin/env python3
"""Keyboard teleop: drive the differential base and spin the front wheel."""
import select
import sys
import termios
import tty

import rclpy
from geometry_msgs.msg import Twist
from std_msgs.msg import Float64

HELP = """
Teleop for {name}
---------------------------------
Drive:            Front wheel:
   w                 q : spin CCW (seen from front)
 a s d               e : spin CW
 space/x : stop      r : stop front wheel

 z / c : slower / faster (scales all speeds)
 Ctrl-C : quit (sends stop)
"""

LIN, ANG, FRONT = 0.3, 1.0, 5.0   # m/s, rad/s, rad/s at scale 1.0
DRIVE = {'w': (1, 0), 's': (-1, 0), 'a': (0, 1), 'd': (0, -1)}


def get_key(settings, timeout):
    tty.setraw(sys.stdin.fileno())
    ready, _, _ = select.select([sys.stdin], [], [], timeout)
    key = sys.stdin.read(1) if ready else ''
    termios.tcsetattr(sys.stdin, termios.TCSADRAIN, settings)
    return key


def main():
    settings = termios.tcgetattr(sys.stdin)
    rclpy.init()
    node = rclpy.create_node('teleop_swarm')
    name = node.declare_parameter('name', 'bot1').value
    cmd_pub = node.create_publisher(Twist, f'/{name}/cmd_vel', 10)
    front_pub = node.create_publisher(Float64, f'/{name}/front_wheel_cmd', 10)

    lin = ang = front = 0.0
    scale = 1.0
    print(HELP.format(name=name))

    def publish():
        t = Twist()
        t.linear.x = lin * LIN * scale
        t.angular.z = ang * ANG * scale
        cmd_pub.publish(t)
        f = Float64()
        f.data = front * FRONT * scale
        front_pub.publish(f)

    try:
        while rclpy.ok():
            key = get_key(settings, 0.1).lower()
            if key in DRIVE:
                lin, ang = DRIVE[key]
            elif key in (' ', 'x'):
                lin = ang = 0.0
            elif key == 'q':
                front = 1.0
            elif key == 'e':
                front = -1.0
            elif key == 'r':
                front = 0.0
            elif key == 'z':
                scale = max(0.1, scale * 0.8)
            elif key == 'c':
                scale = min(3.0, scale * 1.25)
            elif key == '\x03':
                break
            if key:
                print(f'drive: {lin * LIN * scale:+.2f} m/s, {ang * ANG * scale:+.2f} rad/s | '
                      f'front wheel: {front * FRONT * scale:+.1f} rad/s | scale {scale:.2f}')
            publish()
    finally:
        lin = ang = front = 0.0
        publish()
        termios.tcsetattr(sys.stdin, termios.TCSADRAIN, settings)
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
