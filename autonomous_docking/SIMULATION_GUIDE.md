# Multiple Swarm Bots Simulation:

ROS 2 Jazzy + Gazebo Harmonic simulation of small cube robots.Any no.of bots can be spawned. Docked robots form chains using the latching principle that drive as one body.

---

## 1. Setup (once)

Needs Ubuntu 24.04 with ROS 2 Jazzy (WSL works).

```bash
sudo apt install -y ros-jazzy-ros-gz ros-jazzy-xacro python3-colcon-common-extensions python3-numpy build-essential
mkdir -p ~/tetris_ws/src
```

Put the `swarm_bot` folder in `~/tetris_ws/src`, then build it:

```bash
cd ~/tetris_ws
source /opt/ros/jazzy/setup.bash
colcon build
```

Build again after every change to the files.

---

## 2. Running it

**Terminal 1: the simulation.** Change the 5 to any number of robots.

```bash
source /opt/ros/jazzy/setup.bash && source ~/tetris_ws/install/setup.bash
ros2 launch swarm_bot sim.launch.py bots:=5
```

Wait for `5 robots ready - docking is available`.

| Option | Default | Meaning |
|---|---|---|
| `bots` | 2 | how many robots to spawn |
| `per_row` | 5 | robots per row; bot1 is at (0, 0), the next ones stand in front of it |
| `spacing` | 0.6 | distance between robots in metres, at least 0.25 |
| `gui` | true | `gui:=false` runs without the Gazebo window |

**Terminal 2: the keyboard.** Keep this terminal focused when pressing keys.

```bash
source /opt/ros/jazzy/setup.bash && source ~/tetris_ws/install/setup.bash
ros2 run swarm_bot teleop_swarm.py
```

| Key | Action |
|---|---|
| `1` to `9` | control bot1 to bot9 |
| `n` / `p` | next / previous robot (for more than 9) |
| `w` / `s` | forward / backward |
| `a` / `d` | turn left / right |
| `space` or `x` | stop driving |
| `q` / `e` / `r` | spin front wheel one way / the other way / stop it |
| `i` / `k` / `o` | tilt nose up / nose down / level |
| `t` | dock to the robot in front |
| `y` | undock |
| `z` / `c` | all speeds slower / faster |
| Ctrl-C | quit |

### Try it: dock two robots

1. Press `1`, then `w`. bot1 drives towards bot2. Press `space` when they are about to touch.
2. Press `t`. bot1 presses against bot2, turns its front wheel until the hooks face the windows, and
   closes the latch. The terminal prints `DOCKED to bot2, latch closed`.
3. Press `s`: both robots drive backwards together.
4. Press `y` to undock.

To make a longer chain, press `2`, drive the pair up to bot3, and press `t` again.

---

## 3. The latch

The latch follows `mechanism_designer_v2.m`. It sits in the front wheel. One motor turns a crank by 90
degrees, four rods push four sliders outward, and each slider swings a hooked horn from -60 degrees (open,
below the wheel face) to +25 degrees (locked). The horns reach through four windows in the back of the
other robot and clamp behind its 2 mm plate.

| From the design file | Value |
|---|---|
| Crank radius / rod length | 11 mm / 22 mm |
| Slider travel | 13.95 mm (19.05 to 33.00 mm from the centre) |
| Active diameter | 74.5 mm (limit 80 mm, wheel 90 mm) |
| Preload when locked | 0.17 mm |
| Depth needed | about 22.3 mm |
| Largest gap the hooks can bridge | about 1.6 mm |

### Docking steps (`dock_manager.py`)

1. Gap up to 2 cm, sideways up to 5 mm, heading up to 5 degrees, both robots level. If it fails,
   the message gives the measured values.
2. Creep forward until the faces touch.
3. Run the latch motor to 90 degrees. If the robots are then more than 1.5 mm apart, the hooks have
   missed and open again.

Undocking runs the motor back, and the robots separate once the hooks have let go of the plate (below 60
degrees).


- **The hold is a simulated weld, not hook contact.** The horns move exactly as designed, but they have no
  collision shape. Once the latch is locked, the `SwarmDock` plugin fixes the two robots together. So this
  simulation shows the motion and sequence. It does not test how much load the hooks can carry.
- **The linkage is calculated.** Gazebo's physics engine cannot simulate closed linkages, so the plugin works
  out each slider and horn from the motor angle, with the formulas of the design file. Rods are not drawn.
- **Windows are painted on.** The cube is solid, so horns disappear into it.
- The design file counts the crank angle from locked (0) to open (90). The simulation counts from open (0) to
  locked (90).
- Assumed because the design file does not give them: horn width 5 mm, window width 8 mm, motor speed 1.5 rad/s.



- **The front wheel must be thick enough.** The latch needs about 22.3 mm of depth. The model used 10 mm, which
  was only an assumed value, so it is now 23 mm.
- **The side wheels can block docking.** They have a 6 cm radius on a 10 cm cube, so they stick out 1 cm in front
  and behind. If the front wheel face is less than 7 cm from the cube centre, the side wheels of the two
  robots touch before the docking faces do.

---

## 4. Moving docked robots

- Any robot in the chain can be driven; the one commanded last leads.
- **A straight chain only drives forward and backward.** Wheels cannot slide sideways, so turn commands are
  dropped. A chain docked at a slight angle follows a gentle arc.
- **Tilt:** only the rearmost robot of a chain can tilt. It cannot lift the robots in front: they weigh as much
  as it does, so its own axle rocks and rises instead.
- **Front wheel:** while docked, the wheel turns slowly (1 rad/s) and **twists the chain**. Small turns are fine; a
  long turn rolls robots over. Press `r` to stop, or the opposite key to turn back.
- `y` releases the front of the selected robot. If its front is free, it releases its back.

---

## 5. How it is built

```
swarm_bot/
├── launch/sim.launch.py        starts Gazebo, spawns the robots, bridges topics, starts dock manager
├── urdf/robot.urdf.xacro       robot model, dimensions at the top
├── meshes/horn.stl             latch horn, exact outline from the design file
├── worlds/empty.sdf            ground, light, physics, SwarmDock plugin
├── src/SwarmDock.cc            Gazebo plugin: moves the latch, holds docked robots together
└── scripts/
    ├── teleop_swarm.py         keyboard
    └── dock_manager.py         docking steps, chain driving
```

```
 teleop_swarm.py                  dock_manager.py                 Gazebo
 /botN/cmd_vel          ───────►  chain driving       ─────────►  /botN/drive_cmd
 /botN/tilt_cmd         ───────►  who may tilt        ─────────►  /botN/tilt_target
 /botN/front_wheel_cmd  ───────►  speed limit, align  ─────────►  /botN/front_wheel_target
 /botN/dock_request     ───────►  docking steps       ─────────►  /botN/latch_target, /swarm/dock_cmd
 /botN/undock_request   ───────►
 /botN/dock_status      ◄───────  messages            ◄─────────  /botN/ground_truth, /botN/joint_states,
                                                                  /swarm/docks
```

Gazebo's own `DetachableJoint` plugin needs every pair of robots fixed in advance and welds them at start-up.
`SwarmDock` creates and removes the weld on request, so any robot can dock to any other. It refuses a second
robot on the same face and closed rings, which the physics engine cannot handle.

Dock manager limits can be changed in `sim.launch.py` with parameters: `gap_tol`, `lat_tol`, `yaw_tol_deg`,
`tilt_tol_deg`, `cmd_timeout`.

---

## 6. Troubleshooting

| Symptom | Fix |
|---|---|
| `Duplicate package names not supported` | there are two copies of `swarm_bot` in the workspace; delete one |
| `Package 'swarm_bot' not found` | run the two `source` commands in this terminal |
| Many robots move in slow motion | the computer cannot keep up; use fewer robots or `gui:=false` |
| `t` says `NOT in range` | drive closer or straighter; the message lists gap, sideways offset and heading |
| `t` says `level both bots first` | press `o` on the tilted robot |
| `waiting for the SwarmDock plugin` | look for `SwarmDock` errors in terminal 1, then run `colcon build` again |
| An old simulation is still running | `pkill -f "gz sim"; pkill -f ros_gz; pkill -f dock_manager` |

---

## Autonomous Navigation & Docking (`auto_dock.py`)

Added a closed-loop ROS 2 node (`scripts/auto_dock.py`) that autonomously navigates any chaser robot to any target robot's back face and triggers the latching sequence via `dock_manager.py`.

### Key points:
* Collision Avoidance: Automatically detours around the nearer side if the chaser starts in front of the target.
* Precision Approach: Uses target-frame lateral and heading P-control to satisfy dock_manager.py tolerances before publishing /dock_request.
* Auto-Retry & Exit: Retries from INIT if latching misses, and exits cleanly once DOCKED is confirmed on /dock_status.

### Control Flow
```text
INIT ─(in front)─► DETOUR (0.35m side clearance) ─► STAGING (0.35m behind) ─► ALIGN (<1.7°) ─► APPROACH ─► DOCK ─► DONE
```

Terminal 1:

```ros2 launch swarm_bot sim.launch.py bots:=3```

Terminal 2:
Default: bot1 docks to bot2

```ros2 run swarm_bot auto_dock.py```

Custom pair / multi-bot chain (e.g., bot2 -> bot3, then bot1 -> bot2)

```ros2 run swarm_bot auto_dock.py --ros-args -p chaser:=bot2 -p target:=bot3```

```ros2 run swarm_bot auto_dock.py --ros-args -p chaser:=bot1 -p target:=bot2```
