
# M-Blocks: Self-Assembling Modular Robots (MIT, 2013)

**Research Group:** MIT Computer Science and Artificial Intelligence Laboratory (CSAIL)  
**Researchers:** John Romanishin, Daniela Rus and Kyle Gilpin  

**Resources:**
- [MIT News - Surprisingly Simple Scheme for Self-Assembling Robots](https://news.mit.edu/2013/simple-scheme-for-self-assembling-robots-1004)
- [M-Blocks 2.0 - MIT CSAIL Video](https://www.youtube.com/watch?v=hI5UDKaWJOo)

---

## 1. Executive Summary

The MIT researchers developed a modular robotic system called **M-Blocks**, consisting of small cubic robots that can move independently, attach to one another and collectively form larger structures.

The most interesting feature is that these cubes have no external moving parts.

Instead of using wheels, legs, robotic arms or external docking actuators, each cube uses an internal high-speed flywheel to generate movement.

When the flywheel is suddenly braked, the angular momentum produces a reaction torque that makes the cube rotate, flip or jump.

For docking, the researchers use specially arranged permanent magnets on the faces and edges of the cubes.

This combination allows the modules to:

- Move independently.
- Roll and flip over one another.
- Jump onto neighbouring modules.
- Attach to other modules in different orientations.
- Assemble into larger structures.

**Central Takeaway:** M-Blocks achieves modular self-assembly using a combination of inertial movement and passive magnetic docking, without requiring external mechanical arms or complicated docking actuators.

## 2. Purpose and Objectives of the Research

The main objective is to create simple, independently mobile robotic modules that can assemble themselves into larger structures.

Traditional modular robots often have:
- Complicated external mechanisms.
- Multiple motors for locomotion and docking.
- Dedicated connectors.
- Restricted movement between modules.

The researchers wanted to simplify the design.

| Objective | What the Researchers Want to Achieve |
|---|---|
| Independent locomotion | Each cube should move without external assistance |
| Simple mechanical design | Eliminate external moving parts |
| Flexible docking | Allow different cube faces to connect |
| Self-assembly | Allow multiple cubes to form larger structures |
| Cooperative movement | Allow modules to help move other modules |
| Scalability | Make it possible to use large numbers of relatively simple modules |

The broader idea is that instead of manufacturing a complete robot for every application, identical building blocks can assemble into different machines.

Potential configurations include:
- Ladders.
- Bridges.
- Robotic arms.
- Inspection structures.
- Reconfigurable furniture and equipment.

---

## 3. Physical Architecture

The M-Block is essentially a cube containing an internal actuation mechanism and a passive magnetic docking system.

There are two major subsystems:

1. **Inertial Locomotion System:** Allows the cube to move, rotate and jump.
2. **Magnetic Docking System:** Allows cubes to connect and remain attached.

These two systems work together to achieve self-assembly and reconfiguration.

---

## 4. Main Innovation: Flywheel-Based Locomotion

### 4.1 What is a Flywheel?

A flywheel is a rotating disc or cylindrical mass that stores rotational energy.

When it spins rapidly, it stores angular momentum and resists changes in its rotational motion.

M-Blocks uses this principle to move the entire cube.

The flywheel can reach approximately **20,000 RPM**.

The original mechanism uses two motors:

| Motor | Function |
|---|---|
| Flywheel motor | Accelerates the internal flywheel |
| Braking actuator | Rapidly brakes the flywheel to generate movement |

Neither motor directly drives an external wheel. Movement is generated through the transfer of angular momentum.

### 4.2 How Does Braking the Flywheel Move the Cube?

Angular momentum is given by:

\[
L = I\omega
\]

Where:

- \(L\) = Angular momentum.
- \(I\) = Moment of inertia of the flywheel.
- \(\omega\) = Angular velocity.

When the flywheel spins, it stores angular momentum.

When the flywheel is suddenly stopped, it experiences a change in angular momentum. Due to conservation of angular momentum, the cube experiences an equal and opposite angular impulse.

This creates a torque on the cube.

\[
\tau = \frac{dL}{dt}
\]

The shorter the braking time, the larger the average torque for the same change in angular momentum.

This torque can rotate the entire cube.

### 4.3 How Does This Make a Cube Jump?

The movement sequence is:

1. **Flywheel acceleration:** The internal motor spins the flywheel to a high speed.
2. **Sudden braking:** The braking mechanism rapidly stops the flywheel.
3. **Reaction torque:** The cube experiences a sudden rotational impulse.
4. **Cube rotation or jump:** The cube rotates around an edge or corner and can become airborne.
5. **Magnetic landing:** Magnets help the cube attach to a neighbouring cube when it lands.

The cube can temporarily become airborne. The magnets help it attach when it lands.

This is different from SnailBot, which maintains magnetic contact with a neighbouring spherical surface while moving over it.

---

## 5. Docking Mechanism: How Do Two M-Blocks Connect?

The second major contribution is the magnetic docking system.

Unlike conventional male-female connectors, M-Blocks use magnets arranged on both the faces and edges of the cubes.

There are two important magnetic arrangements.

### 5.1 Face Magnets

Each face contains four pairs of smaller permanent magnets arranged symmetrically.

Their purposes are:

- Attract neighbouring modules.
- Help align the cubes when they approach.
- Hold two modules together after face-to-face contact.
- Help a jumping cube snap into position when it lands.

Because the arrangement is symmetrical, the cubes do not require one unique face orientation to connect.

### 5.2 Edge Magnets

Each edge has two cylindrical magnets mounted like rolling pins.

These magnets can rotate freely.

This is one of the most interesting aspects of the design.

When two cubes approach one another, the cylindrical magnets naturally rotate so that opposite magnetic poles face one another.

- North attracts South.
- South attracts North.

This helps the cubes connect even if their relative orientation is not precisely controlled.

### 5.3 Why Are the Edges Bevelled?

The edges of the cubes are slightly bevelled.

This creates a small gap between the cylindrical edge magnets when two cubes are attached face-to-face.

When one cube tries to flip over the edge of another, the bevelled geometry allows the edge magnets to come into closer contact.

The magnetic connection becomes stronger, providing an anchoring point around which the moving cube can pivot.

This is important because the cube needs a strong temporary connection during its flipping motion.

### 5.4 Complete Docking Sequence

1. **Approach:** Two cubes move towards each other.
2. **Magnetic self-alignment:** The rotating cylindrical edge magnets adjust their orientation through magnetic interaction.
3. **Initial attachment:** The edge magnets attract and establish contact.
4. **Face alignment:** The symmetrically arranged face magnets help pull the cubes into their final position.
5. **Stable connection:** The face and edge magnetic arrangements maintain the connection.

**Important:** The magnets are permanent and passive. There is no separate servo-driven locking mechanism or electrical switching of the magnetic field.

This reduces the electronics and actuation required for docking.

---

## 6. Movements Demonstrated by M-Blocks

### 6.1 Rolling and Flipping

The internal flywheel produces rotational impulses that allow the cube to move from one face to another.

**Purpose:** Independent movement without wheels or legs.

### 6.2 Jumping

A rapid impulse can make the cube jump.

**Purpose:** Cross gaps or reach another module.

### 6.3 Climbing Over Other Modules

The cube uses its inertial actuator and magnetic edge connection to flip onto a neighbouring cube.

**Purpose:** Reconfigure an existing assembly.

### 6.4 Moving on Metallic Surfaces

Magnetic attraction allows the cubes to attach to ferromagnetic surfaces and move while inverted.

**Purpose:** Expand the environments in which the modules can operate.

The important point is that movement and docking are coordinated.

The flywheel generates motion, while the magnets provide temporary attachment and final connection.

---

## 7. M-Blocks 2.0: Improvements in the 2019 Version

The original M-Blocks established the mechanical concept.

However, another major challenge remained:

**How can dozens of modules coordinate without a human controlling every movement?**

M-Blocks 2.0 addresses this by adding communication and module identification.

### 7.1 Barcode-Like Identification System

The researchers introduced a barcode-like pattern on each face.

This allows a module to identify:

- Which neighbouring module it is connected to.
- Which face of the neighbouring module it is connected to.
- How it is oriented within the overall structure.

This is important because a module must understand its position in the structure before deciding which direction to move.

### 7.2 Communication and Coordination

The modules can communicate with one another and use information about their connections to determine their actions.

The researchers demonstrated a fleet of 16 blocks performing behaviours such as:

- Forming a line.
- Following arrows.
- Tracking light.

One experiment involved transforming a random configuration into a line. Approximately 90% of the modules successfully reached the intended arrangement.

### 7.3 Original M-Blocks vs M-Blocks 2.0

| Original M-Blocks | M-Blocks 2.0 |
|---|---|
| Mechanical self-assembly | Mechanical self-assembly plus coordination |
| Inertial locomotion | Inertial locomotion |
| Passive magnetic docking | Passive magnetic docking |
| Limited autonomous coordination | Face identification and communication |
| Demonstrates physical movement | Demonstrates collective behaviours |

The 2019 version takes the concept closer to a coordinated modular robotic swarm.

---

## 8. Applications

The larger goal is to create robots that can build different structures depending on the task.

### 8.1 Emergency Infrastructure

Multiple modules could assemble into temporary bridges, ladders or support structures.

### 8.2 Inspection in Inaccessible Environments

Small modules could move into confined or hazardous environments and assemble into useful configurations.

### 8.3 Reconfigurable Robotic Manipulators

Modules could assemble into robotic arms with different lengths and configurations.

### 8.4 Reconfigurable Furniture and Equipment

The same building blocks could assemble into chairs, desks, ladders or other structures when required.

### 8.5 Space Exploration

Modular robots could assemble into different structures and adapt to changing exploration requirements.

The researchers also propose specialised modules containing cameras, lights, batteries and other equipment.

---

## 9. Relevance to the TETRIS Project

The TETRIS project also involves mobile modules that need to connect, detach and form different configurations.

M-Blocks offers two particularly useful ideas:

1. A passive magnetic docking system that does not require a servo to operate the connector.
2. An inertial movement mechanism that allows a module to flip and climb over another module.

However, the architecture is quite different from the current TETRIS design.

### 9.1 Features Worth Adapting

| M-Blocks Feature | Potential Application in TETRIS | Priority |
|---|---|---|
| Rotating cylindrical edge magnets | Orientation-tolerant docking | High |
| Symmetrical face magnets | Magnetic self-alignment | High |
| Inertial actuation | Flipping or repositioning modules | Exploratory |
| Bevelled cube edges | Pivoting and magnetic contact | Medium |
| Barcode identification | Module identification and communication | High |

### 9.2 Features Not Necessary to Copy Directly

| M-Blocks Feature | Recommendation for TETRIS |
|---|---|
| Internal high-speed flywheel | Not necessary for the existing wheeled chassis |
| Braking actuator | Not necessary unless using inertial locomotion |
| Cylindrical rotating magnets | Worth investigating |
| Symmetrical face magnets | Worth adapting |
| Bevelled cube edges | Potentially useful |
| Barcode identification | Worth adapting for module communication |
| No external moving parts | Useful design philosophy, but existing servos may still be necessary |

Adding a 20,000 RPM flywheel would introduce balancing, vibration, containment, braking and safety challenges.

The existing N20 motors and servos already provide controlled movement.

---

## 10. SnailBot vs M-Blocks vs TETRIS

These three systems solve related problems using different mechanical principles.

| Parameter | SnailBot | M-Blocks | TETRIS (Current Concept) |
|---|---|---|---|
| Module shape | Spherical shell | Cube | Mobile chassis with docking faces |
| Docking | Permanent magnets and ferromagnetic shell | Permanent magnets | Magnets and guide features |
| Alignment | Continuous 3D surface | Magnetic self-alignment between cube faces | Depends on final connector |
| Locomotion | Six-wheel rocker chassis | Internal flywheel | N20 geared motors |
| Climbing | Rocker mechanism | Inertial flipping | To be developed |
| Docking actuation | Passive | Passive | Servo-assisted face movement |
| Identification | Not fully autonomous in demonstrated experiments | Barcode-like face identification in 2.0 | ESP32-based system to be developed |

### Which Paper Is More Relevant?

- **SnailBot:** Study it for 3D continuous docking and movement over other modules.
- **M-Blocks:** Study it for magnetic connector geometry, passive alignment and flipping movements.
- **TETRIS:** Combine suitable ideas while retaining a simpler, controlled mechanical architecture.

**Important distinction:** M-Blocks provides orientation-tolerant connections between cube faces, but it does not have the same continuous spherical docking surface as SnailBot.

---

## 11. Engineering Considerations Before Implementation

| Consideration | Why It Matters | What to Investigate |
|---|---|---|
| Magnet polarity | Incorrect arrangement can cause repulsion | North-South orientation |
| Magnet rotation | Edge magnets must rotate freely | Shaft and bearing design |
| Magnetic strength | Connection must withstand movement | Pull-off force |
| Shear resistance | Prevents modules from sliding | Lateral load testing |
| Bevel geometry | Determines edge contact during pivoting | CAD geometry and tolerances |
| Impact during docking | Jumping modules experience impact loads | Structural strength |
| Module mass | Affects flywheel torque and movement | Mass distribution |
| Flywheel balancing | High RPM causes vibration if unbalanced | Dynamic balancing |
| Braking time | Determines the generated impulse | Motor and braking design |
| Battery requirements | Flywheel acceleration consumes energy | Current and runtime |
| Module identification | Necessary for coordinated assembly | Sensors and communication |
| Safety | High-speed rotating components can be hazardous | Rotor containment |

### Three Particularly Important Considerations

**A. Magnetic Alignment Is Not Mechanical Locking**

M-Blocks uses magnetic attraction to establish and maintain connections. It does not have a separate mechanical locking claw.

For TETRIS, investigate whether magnets alone provide sufficient resistance to sliding and twisting.

**B. Jumping Is Not Necessarily Desirable**

M-Blocks accepts temporary instability to achieve movement.

TETRIS modules may need more predictable and controlled motion, particularly when carrying loads.

**C. Edge Magnets and Face Magnets Serve Different Purposes**

- Face magnets help establish and maintain face-to-face attachment.
- Rotating edge magnets help create magnetic alignment and anchoring during pivoting.

This distinction is important when developing the CAD model.

---

## 12. Proposed Development Direction for TETRIS

Based on both M-Blocks and SnailBot, a hybrid docking face could be investigated.

A possible design could include:

1. Symmetrically distributed permanent magnets on the docking face.
2. Rotating cylindrical magnets or magnetic rollers around the perimeter.
3. Bevelled edges to facilitate pivoting.
4. Guide features to prevent excessive lateral movement.
5. Contact switches to verify docking.
6. Servo-actuated rotation of the docking face where required.

This is a proposed adaptation, not a mechanism already demonstrated by M-Blocks.

### Suggested Development Stages

**Stage 1: Magnetic Arrangement Prototype**

Test symmetrical face magnets and rotating edge magnets separately.

**Stage 2: Mechanical Geometry**

Design and 3D-print a bevelled docking face with provisions for rotating magnets.

**Stage 3: Docking Experiments**

Measure:
- Pull-off force.
- Sliding resistance.
- Rotational stability.
- Docking reliability at different orientations.

**Stage 4: Servo and ESP32 Integration**

Incorporate existing servos and contact switches to automate docking and undocking.

**Stage 5: Multiple-Module Experiments**

Test whether three or more modules can reliably connect and form different TETRIS configurations.

---

## 13. Final Consolidated Findings

### Problem Addressed

Conventional modular robots often require complex mechanisms and precise docking alignment.

### Proposed Solution

Small cubic robots use internal flywheels for inertial locomotion and permanent magnets for passive docking.

### Mechanical Innovation

- High-speed flywheel reaching approximately 20,000 RPM.
- Sudden braking generates reaction torque.
- Symmetrical face magnets provide attachment.
- Rotating cylindrical edge magnets provide alignment and pivot anchoring.
- Bevelled edges facilitate magnetic engagement during flipping.

### Demonstrated Capabilities

- Rolling and flipping.
- Jumping.
- Climbing over other modules.
- Magnetic attachment.
- Cooperative movement and self-assembly.

### M-Blocks 2.0 Advancement

Face identification, communication and collective behaviours, including forming lines and following arrows.

### Main Limitations

- High-speed flywheel introduces mechanical complexity and energy requirements.
- Movement involves temporary instability and impact.
- Magnetic connections need to withstand dynamic loads.
- Original experiments relied on remote control; the later version introduced more autonomous coordination.

### Relevance to TETRIS

The most valuable features to investigate are:

1. Rotating edge magnets.
2. Symmetrical face magnets.
3. Bevelled docking geometry.
4. Module identification.
5. Passive magnetic self-alignment.

---

## 14. Recommendations and Future Research

The central research direction for TETRIS could be:

**Developing a reliable, orientation-tolerant and mechanically stable docking mechanism for modular mobile robots, inspired by M-Blocks' passive magnetic docking and SnailBot's continuous magnetic docking principles.**

The following questions should be investigated:

1. Can rotating cylindrical magnets be integrated into a flat or rotating docking face?
2. What magnet arrangement provides the best balance between pull-off strength and rotational stability?
3. Can mechanical guide features improve stability without reintroducing strict alignment requirements?
4. How can modules achieve controlled separation when permanent magnets are always attracting?
5. Can the existing MG996R servo provide sufficient torque for the proposed locking or release mechanism?
6. Should TETRIS prioritise continuous docking, or is a finite number of reliable docking orientations sufficient?
7. How can ESP32-based communication identify neighbouring modules and their orientations?



- 360-degree docking around a flat face; or
- Arbitrary three-dimensional docking.

These are different engineering requirements and will substantially affect the final CAD design
