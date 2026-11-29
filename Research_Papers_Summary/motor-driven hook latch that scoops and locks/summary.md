# An Active Connection Mechanism for Modular Self-Reconfigurable Robotic Systems Based on Physical Latching

**Authors:** A. Sproewitz, M. Asadpour, Y. Bourquin, A. J. Ijspeert  
**Year:** 2008

## 1. Overview

This paper presents a robust, motor-actuated physical latching mechanism for modular self-reconfigurable (MSR) robots. The mechanism is designed to actively connect and disconnect robot modules while maintaining a compact, lightweight, mechanically strong and energy-efficient connection.

The primary objective is to develop a **hermaphrodite connector** that supports 90° rotational symmetry, tolerates small docking misalignments, withstands external loads and consumes no energy in the locked state.

The key contribution is a **scoop-like latch motion**, achieved through pin-in-slot guidance, which improves the ability of the connector to capture and lock onto an opposing module despite small gaps or misalignments.

## 2. Modular Self-Reconfigurable Robots (MSR)

MSR robots consist of multiple autonomous robotic modules that can be physically connected to form larger structures capable of performing different tasks.

### Advantages
- **Redundancy and self-repair:** Failed modules can potentially be replaced autonomously.
- **Morphological adaptability:** Structures can change configurations, such as transforming from a quadruped into a snake-like robot.
- **Compact transportation:** Modules can reconfigure into dense structures for transportation.
- **Parallel exploration:** Individual modules can explore independently and subsequently assemble.
- **Research flexibility:** Different robot configurations can be tested using the same modules.
- **Hazardous environments:** Suitable for disaster sites, space and deep-sea applications.

### Limitations
- Less optimized mechanical and dynamic properties compared to task-specific monolithic robots.
- Increased cost and mechanical complexity.
- Difficult coordination and locomotion planning with many modules.
- Complex self-reconfiguration planning and collision avoidance.

## 3. Active Connection Mechanisms (ACMs)

The paper categorizes active connection mechanisms based on the forces used to maintain the connection.

| Mechanism | Principle | Limitation |
|---|---|---|
| Permanent magnets | Magnetic attraction | Can require heavy magnets and may be vulnerable to shear |
| Electromagnets | Electrically generated magnetic force | May require continuous power |
| Electrostatic | Electrostatic attraction | High voltage and safety concerns |
| Physical latching | Mechanical hooks, pins and latches | Requires mechanical alignment and actuation |
| Pressure-based | Suction or pressure forces | Not the primary approach explored |

The authors choose physical latching because it provides a strong mechanical connection without continuous energy consumption in the locked state.

## 4. Requirements of a Docking Mechanism

### 4.1 Locking Degrees of Freedom
The connector should restrict relative movement between connected modules, including translations and rotations, to maintain a stable mechanical connection.

### 4.2 Guidance and Alignment (X-Y)
The connector faces must be aligned before engagement. Alignment can be achieved through:

- **Passive guidance:** Pins, grooves and structured surfaces.
- **Active guidance:** Cameras or IR sensors.
- **Force-based alignment:** Magnetic or electrostatic attraction.

### 4.3 Grasping Movement (Z-direction)
Small gaps may occur due to dust, uneven surfaces, bending or angular misalignment. The connector should be able to compensate for these gaps.

The proposed mechanism introduces a scoop-like latch motion to improve the grasping range along the Z-direction.

### 4.4 Communication and Power
The connection interface may also support electrical power transfer, communication and inter-module charging.

### 4.5 Symmetry and Gender
The connector is designed to be hermaphrodite, allowing identical interfaces to connect without male/female constraints. The 90° symmetry enables four possible docking orientations.

## 5. Proposed Latching Mechanism

The proposed mechanism uses a hook-like latch driven by a slider and guided by a specially shaped driving pin.

### Mechanical Components
- **Hook/latch:** Captures the opposing module's connection surface.
- **Slider:** Moves the latch into and out of the locking position.
- **Driving pin:** Controls and guides the latch movement.
- **Pin-in-slot guidance:** Produces the scoop-like trajectory.
- **Motor and gearbox:** Provide actuation.
- **Torque distribution mechanism:** Distributes motor torque to multiple latches.

### Working Principle

1. **Initial position:** The latch is positioned to initiate engagement.
2. **Hook engagement:** The driving pin initiates movement of the hook.
3. **Scooping motion:** The pin-in-slot mechanism causes the latch tip to follow a scoop-like trajectory rather than a simple circular path.
4. **Capture:** The hook captures the opposing module's connection plate.
5. **Locking:** The latch shifts into the final position, mechanically trapping the opposing surface.
6. **Unlocking:** Reverse slider movement disengages the latch, with carefully timed driving-pin motion controlling the release sequence.

The mechanism is designed to direct external forces through the latch and supporting structure rather than relying on the motor to resist the load continuously.

## 6. Scoop-Like Motion

The scoop-like trajectory is one of the paper's central contributions.

A conventional rotating hook may have limited grasping capability when the opposing connection faces are separated by a small gap. The proposed pin-in-slot guidance modifies the trajectory of the latch tip to produce a scooping movement.

### Benefits
- Improved tolerance to Z-direction misalignment.
- Better capture of opposing connection plates.
- Reduced dependence on perfectly aligned connector faces.
- Improved force routing through the mechanical latch.

## 7. Mechanical Design and Implementation

The mechanism uses a motor-driven gearbox system to distribute actuation to multiple latches.

| Parameter | Four-latch design | Two-latch design |
|---|---|---|
| Board size | 80 x 80 mm | 65 mm diameter |
| Overall height | 16 mm | 16 mm |
| Latch count | 4 | 2 |
| Torque distribution | More complex | Simpler |
| Friction | Higher | Lower |

The two-latch version reduces friction, simplifies torque distribution and decreases the overall board size.

### Motor Options

| Motor | Gear ratio | Retraction time |
|---|---|---|
| 12 mm flat motor | 75:1 | 15 seconds |
| 15 mm flat motor | 30:1 | 5 seconds |

The authors were working on reducing internal friction to improve docking speed and reduce the required gearing.

## 8. Load and Misalignment Experiments

The connector was tested under tensile, shear and rotational loading conditions.

### Experimental Setup
- One connector board was fixed against a wall.
- The motor was removed during testing.
- Two active latches were used.
- The other two positions were replaced with spring-loaded blockers.
- The opposing board contained notches for latch engagement.
- Each latch was made from two 1.6 mm glass-fiber-reinforced plastic pieces.

### Experimental Results

| Test | Load |
|---|---|
| Tensile load | 18 kg static load |
| Shear load | 18 kg static load |
| Shear torque | 7 Nm |

The torque test used a 40 mm lever arm.

### Misalignment Tolerance
- Angular misalignment around the Y-axis: **1.7°**
- Z-direction distance misalignment: **1 mm**

These tolerance values were measured using the CAD model in SolidWorks, rather than reported as experimentally verified tolerance limits.

## 9. Self-Reconfiguration Planning (SRP)

Self-reconfiguration planning determines how modular robot units can move from an initial configuration to a desired configuration.

The authors identify three main challenges:

1. **Possibility:** Does a feasible path exist between the initial and final configurations?
2. **Optimality:** Which path is optimal according to criteria such as the number of reconfiguration steps?
3. **Computability:** How long does it take to compute the solution, and how does computation scale with the number of modules?

### Importance of Hermaphrodite Connectors
- Increase the number of possible docking configurations.
- Reduce male/female compatibility constraints.
- Increase the probability of finding feasible reconfiguration paths.
- Potentially reduce the number of reconfiguration steps.

However, a larger configuration space can also increase search complexity and computational cost.

## 10. Simulation in Webots

The authors extended Webots to simulate active connection mechanisms more realistically.

### 10.1 Snap Mechanism
When compatible connectors are sufficiently close and the latch is triggered, the simulator can automatically:
- Align the connector positions.
- Pull the connection faces together.
- Rotate them into the nearest compatible 90° docking orientation.

### 10.2 Alignment Parameters
- `distanceTolerance` – distance tolerance.
- `rotationTolerance` – rotational tolerance.
- `axisTolerance` – tolerance associated with the angle between connector axes.

### 10.3 Rupture Simulation
The simulator measures instantaneous forces at each simulation timestep. If the force exceeds the specified tensile or shear strength, the connection is destroyed in the simulation.

### 10.4 Drop Experiment
Connected robot modules were dropped onto a solid block.

- Higher drop heights caused connection rupture.
- Lower drop heights resulted in the connection remaining intact.

## 11. Limitations

- The mechanism is more complex than simpler existing latching designs.
- It is not as compact as some alternative connectors.
- Misalignment tolerance depends on latch and notch geometry.
- Increasing grasping range competes with connector compactness.
- Two-latch configurations distribute loads less evenly.
- Supporting walls may bend under load.
- Detachment performance under tensile and shear stress in larger assemblies was not fully established.
- Further testing was required to predict the behavior of larger modular robot structures.

## 12. Key Takeaways

- Physical latching enables strong mechanical connections without continuous power in the locked state.
- Hermaphrodite connectors simplify modular assembly and increase possible docking configurations.
- Pin-in-slot guidance produces a scoop-like latch trajectory that improves Z-direction misalignment tolerance.
- External forces can be routed through the mechanical latch rather than continuously loading the actuator.
- Multi-latch actuation enables stronger and more distributed connections.
- Webots simulation was extended with snapping, alignment tolerance and rupture simulation capabilities.

## 13. Relevance to T.E.T.R.I.S.

| Paper concept | Potential application in T.E.T.R.I.S. |
|---|---|
| Hermaphrodite connector | Identical modules can connect |
| 90° symmetry | Multiple docking orientations |
| Scoop-like latch motion | Tolerance to small docking gaps |
| Mechanical force routing | Reduce actuator holding-load requirements |
| Retractable latch | Active disconnection |
| Multi-latch design | Distributed and stronger locking |
| Snap simulation | Evaluate docking tolerances |
| Rupture simulation | Evaluate connection strength under loads |

The scoop-like latch mechanism is particularly relevant if T.E.T.R.I.S. requires robust docking despite slight misalignment between module faces.

---

## Reference

Sproewitz, A., Asadpour, M., Bourquin, Y., & Ijspeert, A. J. (2008). *An Active Connection Mechanism for Modular Self-Reconfigurable Robotic Systems Based on Physical Latching.*
