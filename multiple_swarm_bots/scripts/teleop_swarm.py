#!/usr/bin/env python3
"""Keyboard teleop: pick a robot, drive it, spin its front wheel, tilt it and dock it."""
import math
import os
import re
import select
import sys
import termios
import tty

import rclpy
from geometry_msgs.msg import Twist
from std_msgs.msg import Empty, Float64, String

HELP = """
Swarm teleop
---------------------------------
Pick a robot:  1..9 = bot1..bot9     n / p = next / previous robot

Drive:            Front wheel:
   w                 q : spin CCW (seen from front)
 a s d               e : spin CW
 space/x : stop      r : stop front wheel

Tilt body:        Docking:
   i : nose up       t : dock this robot's front wheel to the robot in front
   k : nose down     y : undock
   o : level

 z / c : slower / faster (scales all speeds)
 Ctrl-C : quit (sends stop)
"""

LIN, ANG, FRONT = 0.3, 1.0, 5.0   # m/s, rad/s, rad/s at scale 1.0
TILT_STEP, TILT_MAX = 0.02, 0.2        # rad
DRIVE = {'w': (1, 0), 's': (-1, 0), 'a': (0, 1), 'd': (0, -1)}


def get_key(settings, timeout):
    tty.setraw(sys.stdin.fileno())
    ready, _, _ = select.select([sys.stdin], [], [], timeout)
    key = os.read(sys.stdin.fileno(), 1).decode(errors='ignore') if ready else ''
    termios.tcsetattr(sys.stdin, termios.TCSADRAIN, settings)
    return key


def find_bots(node):
    """Names of all robots in the simulation, in number order."""
    found = {m.group(1) for topic, _ in node.get_topic_names_and_types()
             if (m := re.fullmatch(r'/(bot\d+)/joint_states', topic))}
    return sorted(found, key=lambda n: int(n[3:]))


def main():
    settings = termios.tcgetattr(sys.stdin)
    rclpy.init()
    node = rclpy.create_node('teleop_swarm')
    name = node.declare_parameter('name', 'bot1').value
    pubs = {}

    def publishers(bot):
        if bot not in pubs:
            pubs[bot] = (node.create_publisher(Twist, f'/{bot}/cmd_vel', 10),
                         node.create_publisher(Float64, f'/{bot}/front_wheel_cmd', 10),
                         node.create_publisher(Float64, f'/{bot}/tilt_cmd', 10),
                         node.create_publisher(Empty, f'/{bot}/dock_request', 10),
                         node.create_publisher(Empty, f'/{bot}/undock_request', 10))
            node.create_subscription(
                String, f'/{bot}/dock_status', lambda m: print(f'{bot} | {m.data}'), 10)
        return pubs[bot]

    lin = ang = front = 0.0
    scale = 1.0
    tilts = {}                             # last tilt target of each robot
    print(HELP)
    print(f'>>> controlling {name}')

    def publish():
        cmd_pub, front_pub = publishers(name)[:2]
        t = Twist()
        t.linear.x = lin * LIN * scale
        t.angular.z = ang * ANG * scale
        cmd_pub.publish(t)
        f = Float64()
        f.data = front * FRONT * scale
        front_pub.publish(f)

    def pick(key):
        """Robot chosen by a number key or n / p, or None if there is no such robot."""
        bots = find_bots(node)
        if key.isdigit():
            wanted = f'bot{key}'
            if wanted in bots:
                return wanted
            print(f'there is no {wanted}; robots: {", ".join(bots) or "none found yet"}')
            return None
        if not bots:
            print('no robots found yet; is the simulation running?')
            return None
        here = bots.index(name) if name in bots else 0
        return bots[(here + (1 if key == 'n' else -1)) % len(bots)]

    try:
        while rclpy.ok():
            key = get_key(settings, 0.1).lower()
            rclpy.spin_once(node, timeout_sec=0)
            if key and key in '123456789np':
                new = pick(key)
                if new:
                    lin = ang = front = 0.0
                    publish()          # stop the robot we are leaving
                    name = new
                    publishers(name)       # connect now, so the first key press is not lost
                    print(f'>>> controlling {name}')
                continue
            if key and key in 'iko':
                step = {'i': TILT_STEP, 'k': -TILT_STEP}.get(key)
                angle = 0.0 if step is None else tilts.get(name, 0.0) + step
                tilts[name] = max(-TILT_MAX, min(TILT_MAX, angle))
                publishers(name)[2].publish(Float64(data=tilts[name]))
                print(f'{name} | tilt target {math.degrees(tilts[name]):+.1f} deg')
                continue
            if key and key in 'ty':
                lin = ang = 0.0            # stand still while docking
                publish()
                publishers(name)[3 if key == 't' else 4].publish(Empty())
                continue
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
                print(f'{name} | drive: {lin * LIN * scale:+.2f} m/s, {ang * ANG * scale:+.2f} rad/s | '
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
