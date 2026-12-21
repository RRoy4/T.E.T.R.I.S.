# Swarm Bot Simulation – How to Run It and What Is Happening

ROS 2 Jazzy + Gazebo Harmonic simulation of a small cube robot (differential drive, rotating front wheel,
tilting body) with a simple docking system. Built as the starting point for a swarm simulation.

> **Status:** written without being able to run Gazebo in the authoring environment. Values marked
> *assumed* are guesses and the tilt and docking behaviour needs checking in your own runs.

---

## 1. The robot

A 10 cm cube with three wheels, all mounted on shafts that stick out of the walls with a 5 mm gap.

| Part | Geometry | Axis | Driven by |
|---|---|---|---|
| Left / right wheel | radius 6 cm, 5 mm from the side walls | along y | `DiffDrive` (velocity) |
| Front wheel | radius 5 cm, 5 mm from the front wall | along x | `JointController` (velocity, rad/s) |
| Body tilt | whole cube rotates about the side shaft axis | along y | `JointPositionController` (angle) |

Frame convention: x = forward, y = left, z = up. Positive tilt = nose up. Positive front-wheel speed =
counter-clockwise seen from the front.

### Link structure

```
base_link  (the cube, ROOT link, centre sits on the shaft axis)
 ├── front_wheel_joint ─ front_wheel          (continuous, axis x)
 └── tilt_joint ──────── drive_base           (revolute, ±0.25 rad, positive = nose up)
        ├── left_wheel_joint  ─ left_wheel    (continuous, axis y)
        ├── right_wheel_joint ─ right_wheel   (continuous, axis y)
        └── front_caster / rear_caster        (fixed frictionless support balls)
```

`drive_base` is the shaft/axle assembly. The body tilts relative to it, so the wheels and support balls stay
flat on the ground while the cube (and the front wheel) rocks. The support balls are what keep the drive base
level; without them a two-wheeled body whose centre of mass sits on the axle would simply roll or tip over.

The cube is the **root link** on purpose: when two robots are welded together, Gazebo's physics engine (DART)
moves the whole child robot only if the welded link is its root.

*Assumed values* (edit at the top of `urdf/robot.urdf.xacro`): wheel widths 1 cm, shaft radius 4 mm,
masses (cube 1 kg, shaft assembly 0.2 kg, side wheel 0.1 kg, front wheel 0.05 kg), tilt gains.

---

## 2. Repository layout

```
swarm_bot/
├── CMakeLists.txt
├── package.xml
├── launch/sim.launch.py        starts Gazebo, spawns robots, bridges topics, starts dock manager
├── urdf/robot.urdf.xacro       robot model + all Gazebo plugins
├── worlds/empty.sdf            flat ground, light, physics
└── scripts/
    ├── teleop_swarm.py         keyboard teleop
    └── dock_manager.py         docking + command coordination
```

---

## 3. Setup

Requirements: ROS 2 **Jazzy** with Gazebo **Harmonic** (Ubuntu 24.04, or a Jazzy Docker image).

```bash
sudo apt install ros-jazzy-ros-gz ros-jazzy-xacro ros-jazzy-teleop-twist-keyboard
```

Put the package in a workspace and build:

```bash
mkdir -p ~/ws/src && cd ~/ws/src
git clone -b <branch> <repo-url> swarm_bot
cd ~/ws
chmod +x src/swarm_bot/scripts/*.py        # needed if files came from a web upload / Windows
colcon build --symlink-install
source install/setup.bash
```

With `--symlink-install`, edits to the launch, xacro and Python files take effect without rebuilding.
Rebuild only after changing `CMakeLists.txt` or adding new files.

---

## 4. Running it

Terminal 1 – simulation:

```bash
source /opt/ros/jazzy/setup.bash
source ~/ws/install/setup.bash
ros2 launch swarm_bot sim.launch.py
```

Wait for this line in the output before docking or tilting:

```
Initial joints released - docking is available
```

Terminal 2 – teleop (keep this terminal focused when pressing keys):

```bash
source /opt/ros/jazzy/setup.bash
source ~/ws/install/setup.bash
ros2 run swarm_bot teleop_swarm.py                       # controls bot1
ros2 run swarm_bot teleop_swarm.py --ros-args -p name:=bot2   # controls bot2
```

If a leftover simulation is still running: `pkill -f "gz sim"; pkill -f ros_gz; pkill -f dock_manager`.

### Keys

| Key | Action |
|---|---|
| `w` / `s` | forward / backward |
| `a` / `d` | turn left / right |
| `space` or `x` | stop driving |
| `q` / `e` | spin front wheel counter-clockwise / clockwise |
| `r` | stop front wheel |
| `i` / `k` | tilt body nose up / nose down (steps of ~1.1°, limit ±11.5°) |
| `o` | level the body |
| `t` | dock (attach this bot's front wheel to the bot in front) |
| `y` | undock |
| `z` / `c` | all speeds slower / faster |
| Ctrl-C | quit (sends a stop command) |

Defaults at scale 1.0: 0.3 m/s, 1.0 rad/s, front wheel 5 rad/s.

### Suggested first test

1. Launch. `bot1` is at the origin, `bot2` is 60 cm ahead facing the same way.
2. Press `i`, `k`, `o` – the cube rocks about the wheel shaft and the wheels stay on the ground.
3. Drive bot1 forward until its front wheel touches bot2's back (about 48.5 cm of travel) and stop.
4. Press `t`. You should see `DOCKED to bot2`.
5. Press `w` / `s` – both robots drive together. Press `a` / `d` – nothing happens (see section 7).
6. Press `i` – bot1's tilt lifts bot2 with it.
7. Press `q` / `e` – the front wheel spins and rotates bot2 with it.
8. Press `y` to release.

---

## 5. What is happening (data flow)

```
 teleop_swarm.py                dock_manager.py                    Gazebo (via ros_gz_bridge)
 ───────────────                ───────────────                    ──────────────────────────
 /botN/cmd_vel      ─────────►  group & project command ────────►  /botN/drive_cmd     → DiffDrive plugin
 /botN/tilt_cmd     ─────────►  gate (carried bots can't tilt) ──►  /botN/tilt_target   → tilt position controller
 /botN/front_wheel_cmd ──────────────────────────────────────────►  front wheel velocity controller
 /botN/dock_request ─────────►  check range, then ──────────────►  /botN/dock/<other>/attach → DetachableJoint
 /botN/undock_request ───────►                      ───────────►  /botN/dock/<other>/detach

                                ◄─ /botN/ground_truth (world pose)  ◄─ OdometryPublisher plugin
                                ◄─ /botN/joint_states (tilt angle)  ◄─ JointStatePublisher plugin
 prints status  ◄─────────────  /botN/dock_status
```

### Launch file (`sim.launch.py`)

1. Starts Gazebo with `worlds/empty.sdf` and a `/clock` bridge.
2. For each entry in the `ROBOTS` list (name, spawn position and yaw, dock `partner`):
   - runs `xacro` on the robot description, passing the robot name and partner,
   - starts a `robot_state_publisher` in the robot's namespace (frames are prefixed `botN/`),
   - spawns the robot in Gazebo,
   - starts a `ros_gz_bridge` with that robot's topics.
3. Starts `dock_manager.py`.

Every topic and frame is prefixed with the robot name, so extra robots do not clash.

### Gazebo plugins in the robot (`robot.urdf.xacro`)

| Plugin | Job |
|---|---|
| `DiffDrive` | turns `drive_cmd` into left/right wheel speeds; publishes wheel odometry (`/botN/odom`) |
| `JointController` | spins the front wheel at the commanded rad/s |
| `JointPositionController` | PD servo holding the body tilt at the target angle (0 = level when idle) |
| `JointStatePublisher` | publishes all joint angles/velocities |
| `OdometryPublisher` | publishes ground-truth world pose (`/botN/ground_truth`) |
| `DetachableJoint` | welds this bot's front wheel to the partner's cube on request (only on bots with a partner) |

---

## 6. Docking

### How it works

- The Gazebo `DetachableJoint` plugin lives on **bot1** and can weld `bot1/front_wheel` to `bot2/base_link`
  (bot2's cube) and release it again.
- That plugin attaches its pair as soon as both models exist. So after spawning, the dock manager waits until
  every robot's pose is received, then releases the joint once (≈2 s). That is why docking only becomes
  available after `Initial joints released`.
- Pressing `t` makes the dock manager compare bot1's front-wheel face with bot2's back face using ground-truth
  poses. It attaches only if **all** of these hold:

| Check | Default | Parameter |
|---|---|---|
| gap between wheel face and back face | ≤ 2 cm | `gap_tol` |
| sideways offset | ≤ 3 cm | `lat_tol` |
| heading difference | ≤ 10° | `yaw_tol_deg` |
| both bodies level | ≤ 3° tilt | `tilt_tol_deg` |

If a check fails, the teleop prints the actual numbers.

- The weld freezes the current relative pose; it does not snap the robots into place, so dock when touching.
- Only the **back face** can be docked to: the side faces have wheels 5 mm off the wall, and the front face has
  the front wheel in the way.

### Why only one direction (bot1 → bot2)

Gazebo's physics engine represents a weld by hanging one robot's body tree off the other's, and it forbids
loops. A plugin on both robots would weld both ways at startup and crash the simulator. So only bot1 has a dock
plugin, and bot2 cannot initiate a dock (it reports "no dock partner configured").

---

## 7. Moving and tilting while docked

### Driving

Teleop publishes `/botN/cmd_vel`; nothing listens to it in Gazebo directly. The dock manager turns it into
`/botN/drive_cmd` for every robot:

1. It builds groups of robots connected by docks.
2. In each group, the robot that most recently received a non-zero command (within 0.3 s) leads.
3. Wheels cannot slide sideways, so each robot's wheels forbid motion along its own axle. The manager removes
   the part of the requested motion that violates any robot's constraint, and gives each robot the forward
   speed and turn rate that matches the remaining motion.

Result for two robots docked in a line: their axles are parallel but not on the same line, so the only motion
they can both follow is **straight forward/backward**. Turn commands are dropped, and a mixed command
keeps only its forward part. A single undocked robot is unaffected. If robots end up docked at an angle
(up to the 10° tolerance), the allowed motion becomes a gentle arc.

You can command either docked robot; the most recent one leads.

### Tilting

- The tilt command is a **target angle** (position servo), clamped to ±0.2 rad. The cube's lower corners touch
  the ground at about 13°, so the ground is the real limit.
- Because bot2's cube is welded to bot1's front wheel (which moves with bot1's cube), bot1 tilting carries
  bot2 with it. **Nose up lifts bot2; nose down pushes bot2's wheels into the floor** and is blocked by the
  ground.
- Rules enforced by the dock manager: a **carried bot cannot tilt on its own** (the teleop tells you to tilt
  the carrier), and **both bots must be level to dock**.

---

## 8. Topics

| Topic | Type | Direction | Purpose |
|---|---|---|---|
| `/botN/cmd_vel` | `geometry_msgs/Twist` | user → manager | drive command (what you publish) |
| `/botN/tilt_cmd` | `std_msgs/Float64` | user → manager | tilt target, rad, + = nose up |
| `/botN/front_wheel_cmd` | `std_msgs/Float64` | user → Gazebo | front wheel speed, rad/s |
| `/botN/dock_request`, `/botN/undock_request` | `std_msgs/Empty` | user → manager | dock / undock |
| `/botN/dock_status` | `std_msgs/String` | manager → user | result messages |
| `/botN/drive_cmd` | `geometry_msgs/Twist` | manager → Gazebo | final per-robot drive command |
| `/botN/tilt_target` | `std_msgs/Float64` | manager → Gazebo | final tilt target |
| `/botN/odom` | `nav_msgs/Odometry` | Gazebo → ROS | wheel odometry |
| `/botN/ground_truth` | `nav_msgs/Odometry` | Gazebo → ROS | true world pose |
| `/botN/joint_states` | `sensor_msgs/JointState` | Gazebo → ROS | all joint angles |
| `/tf` | `tf2_msgs/TFMessage` | both | frames prefixed `botN/` |

Manual examples:

```bash
ros2 topic pub /bot1/front_wheel_cmd std_msgs/msg/Float64 "{data: 3.0}"
ros2 topic pub --once /bot1/tilt_cmd std_msgs/msg/Float64 "{data: 0.1}"
ros2 topic pub --once /bot1/dock_request std_msgs/msg/Empty "{}"
```

Dock manager parameters can be set in the launch file's `dock_manager` node
(`gap_tol`, `lat_tol`, `yaw_tol_deg`, `tilt_tol_deg`, `cmd_timeout`, `robots`, `pairs`).

---

## 9. Changing things

- **Robot count and positions:** edit the `ROBOTS` list at the top of `sim.launch.py`. `partner` is the robot
  whose back face that robot's front wheel can dock to (empty = none).
- **Dimensions, masses, tilt strength:** properties at the top of `robot.urdf.xacro`.
- **Spawn positions** also decide how far bot1 must drive before docking (60 cm start − 11.5 cm = 48.5 cm).

---

## 10. Known limitations and unverified assumptions

- **Not yet tested in Gazebo by the author.** Tilt servo gains (`tilt_kp`, `tilt_kd`, `tilt_max_torque`) are
  guesses. Lifting a docked bot needs roughly 1.4 N·m; the torque limit is 6 N·m.
- **Ground-truth pose:** docking assumes `/botN/ground_truth` reports world-frame poses. Check with
  `ros2 topic echo /bot2/ground_truth --once --field pose.pose.position` (x should be ≈ 0.6 at start).
- **Front wheel vs. docked bot:** spinning the front wheel rolls the docked bot about the x axis. While that bot's
  wheels are on the ground, they collide with the floor, so expect jitter or lifting unless the bot is raised.
- **One docking direction** only (see section 6). A real swarm needs joints created on demand (for example a
  custom Gazebo plugin) rather than one pre-declared plugin per pair.
- **Docking uses the back face only**, with a frozen relative pose (no snap-to-fit).
- The docked group can only drive along directions every robot's wheels allow, by design.

---

## 11. Troubleshooting

| Symptom | Likely cause / fix |
|---|---|
| `Duplicate package names not supported` | a second copy of `swarm_bot` is inside the workspace; delete it |
| `ros2 run` says executable not found or permission denied | `chmod +x src/swarm_bot/scripts/*.py`, then rebuild |
| Teleop help has no "Tilt body" line | old teleop file; update `teleop_swarm.py` |
| Bot does not move | check `ros2 topic echo /bot1/drive_cmd --once` while pressing `w`; if empty the dock manager is not running, if it has values the bridge or `drive_cmd` bridge line is missing |
| `t` says "not ready yet" | wait for `Initial joints released`; check `ground_truth` topics are publishing |
| `t` says "NOT in range" | drive closer/straighter; the message lists the measured gap, sideways offset and heading |
| `t` says "level both bots" | press `o` on the teleop of the bot that is tilted |
| Simulator crashes with "closed kinematic chain" | two dock plugins attached in a loop; only one direction may have a plugin |
| Robot spawns huge/tiny or sideways | check wheel/body dimensions in the xacro |
| No Gazebo window in Docker | open the container's desktop (browser) and launch from there |
