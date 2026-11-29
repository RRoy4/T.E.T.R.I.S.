
# An Active Connection Mechanism for Modular Self-Reconfigurable Robotic Systems Based on Physical Latching

**Authors:** A. Sproewitz, M. Asadpour, Y. Bourquin and A. J. Ijspeert

---

## 1. Overview

This paper presents the design and implementation of a robust, active mechanical connection mechanism for Modular Self-Reconfigurable (MSR) robotic systems. The mechanism allows individual robotic modules to physically connect to and disconnect from one another, enabling the construction of larger robotic structures that can change their configuration according to the task.

The proposed connection system is based on physical latching, where mechanical hooks or latches engage with specially designed notches on another module. A DC motor and a mechanical transmission system actuate the latches, allowing the connection to be actively controlled.

The primary objective of the research is to develop a connector that is simultaneously strong, compact, lightweight, energy-efficient, tolerant to alignment errors, and capable of supporting multiple docking orientations.

The mechanism is designed to be hermaphrodite, meaning that identical connector interfaces can connect to one another without requiring separate male and female connector types. Additionally, the connector provides 90-degree symmetry, allowing four possible docking orientations.

A particularly important feature of the proposed mechanism is its **scooping motion**, which allows the latch to capture the opposing connection plate despite small positional misalignments. The latch geometry is also designed to direct external forces through the latch structure, reducing the tendency of the connection to open under load.

The authors experimentally demonstrate the strength and alignment capabilities of the mechanism and introduce simulation features in Webots to model docking, alignment correction and connector rupture under external forces.

---

## 2. Introduction to Modular Self-Reconfigurable Robotics

### 2.1 What are Modular Self-Reconfigurable Robots?

Modular Self-Reconfigurable (MSR) robotic systems consist of multiple individual robotic modules that can connect together to form larger robotic structures.

Each module typically possesses:

- A limited number of degrees of freedom.
- Independent computational capability.
- Its own energy source or energy autonomy.
- Sensors.
- Communication capabilities.
- Mechanical interfaces for connecting with other modules.

An individual module may have limited functionality when operating independently. However, when multiple modules are physically connected, they can form larger structures capable of performing more complex tasks.

The fundamental idea is that instead of designing a robot with a fixed physical structure, the robotic system can alter its physical arrangement by connecting, disconnecting and rearranging its modules.

The paper discusses modular robotic systems that generally use a small number of module types, often consisting of one type of active module, two active module types, or a combination of active and passive modules.

The ability to change physical structure introduces flexibility that is difficult to achieve with conventional monolithic robots.

---

### 2.2 Advantages of Modular Self-Reconfigurable Robotics

#### A. Redundancy and Self-Repair

MSR robots are composed of multiple interconnected modules.

If one module fails, another module may potentially replace it, depending on the system's configuration and available reconfiguration capabilities.

This introduces redundancy into the overall robotic structure.

In the ideal case, the system could autonomously detect a damaged module, disconnect it and reorganize itself to continue operating.

This creates the possibility of self-repairing robotic systems.

#### B. Morphological Adaptability

A modular robot can change its physical configuration depending on the task or environment.

For example:

- A quadruped configuration may be suitable for walking.
- A snake-like configuration may be suitable for moving through narrow passages.
- A compact configuration may be useful for transportation.
- Other configurations may be created to perform specialized tasks.

The physical structure of the robot is therefore not permanently fixed.

The robot can adapt its morphology to overcome environmental constraints.

#### C. Scientific Research and Experimentation

Modular robotics provides a useful experimental platform for studying robotic configurations, locomotion, structural arrangements and self-reconfiguration algorithms.

Researchers can experiment with different robot morphologies without necessarily designing and manufacturing an entirely new robot for each configuration.

A limited collection of modules can be assembled into multiple structures.

#### D. Swarm Robotics Applications

Modular robotics can also be used in swarm-related applications.

Instead of sending one large robot to explore an environment, multiple smaller robotic units may explore different areas in parallel.

After exploration, these modules may be reorganized into a larger structure capable of following a route, carrying out a task or moving through the environment.

#### E. Potential Cost Advantages

Modular systems may offer economic advantages when manufactured in large quantities.

However, the authors note that the cost advantage is primarily relevant when modular robotic systems are produced at sufficiently large scales.

---

### 2.3 Disadvantages of Modular Self-Reconfigurable Robotics

Despite their flexibility, modular robotic systems introduce several challenges.

#### A. Less Optimal Mechanical and Dynamic Properties

A robot assembled from identical modules may not have the same mechanical or dynamic performance as a robot specifically designed and optimized for a particular task.

A modular structure may introduce additional mass, mechanical complexity, joints, interfaces and structural limitations.

#### B. High System Complexity and Cost

A modular robot requires numerous individual units.

Each unit may contain actuators, sensors, electronics, batteries, communication systems and connection mechanisms.

The overall system can therefore become expensive and mechanically complex.

#### C. Coordination of Multiple Modules

Coordinating a large number of modules presents a significant computational and control challenge.

The robot must coordinate movements, maintain structural stability, avoid collisions between modules and determine how individual modules should interact.

#### D. Reconfiguration Planning

The system must determine how to transition from one configuration to another.

This involves identifying feasible module movements, avoiding collisions, maintaining connectivity and finding efficient reconfiguration sequences.

The complexity of this planning process increases as the number of modules and possible configurations increases.

---

## 3. Importance of the Active Connection Mechanism

The feasibility of a modular robotic system depends heavily on the design of its individual modules.

The modules must possess:

- Reliable mechanical structures.
- Appropriate actuation.
- Sufficient energy.
- Computational capability.
- Communication systems.
- Sensors.
- Reliable connection mechanisms.

Among these components, the active connection mechanism is particularly important because it determines whether individual modules can reliably form and break mechanical connections.

A connector must not only attach two modules but also maintain the connection under external forces while allowing controlled disconnection during reconfiguration.

The paper focuses specifically on active connection mechanisms based on physical latching.

The authors examine the mechanical requirements of such connectors and develop a latch design intended to improve robustness, docking tolerance and structural strength.

---

## 4. Different Active Connection Mechanism Principles

Active Connection Mechanisms (ACMs) can be categorized according to the physical forces used to connect robotic modules.

### 4.1 Permanent-Magnet-Based Connections

These mechanisms use permanent magnets to attract opposing connection surfaces.

Advantages:

- Passive attraction.
- Potentially simple mechanical implementation.
- Self-alignment properties.
- No continuous electrical power required to maintain magnetic attraction.

Disadvantages:

- Magnetic attraction may not provide sufficient strength for heavily loaded structures.
- Strong magnets may increase weight.
- Additional magnetic material may be necessary to achieve sufficient holding force.
- Magnetic connections may be vulnerable to shear forces depending on connector geometry.

### 4.2 Electromagnetic Connections

Electromagnetic connectors use electrically generated magnetic fields to establish or modify connection forces.

Advantages:

- Connection forces can potentially be controlled electrically.
- Magnetic strength may be adjustable.

Disadvantages:

- Electrical power may be required to maintain the connection.
- Continuous power consumption can be problematic for autonomous robotic modules.

The paper notes that electromagnetic systems can also be combined with permanent magnets, where electromagnetic actuation selectively weakens or strengthens an existing magnetic connection.

### 4.3 Electrostatic Connections

Electrostatic connection mechanisms use electrostatic forces to connect modules.

These mechanisms can be useful for modular systems requiring adhesion or connection between surfaces.

However, the authors note concerns regarding systems that apply high voltages directly to connection surfaces, particularly when human interaction is involved.

### 4.4 Physical Latching Connections

Physical latching mechanisms use mechanical structures such as hooks, pins, latches and locking elements to connect two modules.

The connection is established through mechanical engagement rather than relying primarily on magnetic or electrostatic forces.

Advantages:

- Strong mechanical connections.
- Potentially high resistance to tensile loads.
- No continuous motor power required once mechanically locked.
- Mechanical forces can be directed through the latch and supporting structure.
- Connection and disconnection can be actively controlled.

However, physical latching mechanisms can require accurate positioning and may be vulnerable to misalignment during docking.

The paper focuses on improving this category of connector.

---

## 5. Mechanical Requirements for an Active Connection Mechanism

The authors identify several important requirements for an active connector intended for modular self-reconfigurable robotic systems.

### 5.1 Locking the Degrees of Freedom

When two robotic modules are connected, the connector should prevent unwanted relative movement between them.

The connection should ideally constrain the relative motion of the two modules.

The authors discuss the need to block:

- Translation along the x-axis.
- Translation along the y-axis.
- Translation along the z-axis.
- Rotation around the z-axis.

The coordinate system is defined relative to the connection face.

The z-axis is perpendicular to the connection surface, while the x and y axes lie in the plane of the connection surface.

The connector must prevent the two modules from separating or moving relative to one another in undesirable ways.

The precise mechanical constraints depend on the connector geometry and the relative arrangement of the modules.

---

### 5.2 Guidance Along the x and y Directions

Before the latch can engage, the two connection surfaces must be positioned sufficiently close to one another.

The x and y directions correspond to positional alignment within the plane of the connection face.

The paper discusses several methods for achieving this alignment.

#### Passive Guidance

Passive guidance uses mechanical features such as pins, grooves, structured surfaces and other geometrical elements to guide the modules into the correct relative position.

The modules may also perform small movements or wiggling motions to improve alignment.

This approach relies on the geometry of the connection interface to help guide the docking process.

The effectiveness of passive guidance depends on:

- The geometry of the pins and grooves.
- The dimensions of the connection structures.
- The available movement of the robotic modules.
- The ability of the modules to perform corrective motions.

Larger pins, latches and grooves can generally make docking easier and more robust.

#### Active Guidance

Active guidance uses sensors and control systems to determine the relative positions of the modules.

Examples discussed in the paper include infrared sensors and camera systems.

The robotic modules can use sensor feedback to guide their movement toward a suitable docking position.

#### Magnetic or Electrostatic Self-Alignment

Magnetic and electrostatic connection mechanisms can provide passive self-alignment due to the forces generated between opposing connection surfaces.

This alignment behavior can simplify docking.

---

### 5.3 Grasping Movement Along the z-Direction

The z-axis is perpendicular to the connection face.

Even when the two modules are aligned in the x and y directions, there may still be a gap between their connection surfaces.

This gap may arise because of:

- Dust or debris.
- Uneven surfaces.
- Surface deformation.
- Mechanical bending.
- Small angular misalignment.
- Manufacturing tolerances.

The authors emphasize the importance of a connector capable of overcoming these gaps.

They refer to this capability as a grasping or scooping movement.

A latch that can mechanically capture the opposing connection surface despite a small gap is more robust than a connector that requires perfect face-to-face alignment.

The proposed latch design specifically addresses this problem.

---

### 5.4 Communication and Power Transfer

The connection interface may also need to support communication and electrical power transfer between modules.

The authors discuss different communication approaches:

- Infrared communication.
- Wireless communication.
- Communication using existing sensing components.
- Physical electrical contact connections.

The connection mechanism may potentially serve a dual-purpose by also providing electrical contact for communication or power transfer.

The paper notes that using the mechanical hooks or pins as electrical contact elements could allow relatively flat connection surfaces.

Alternatively, conventional spring-based electrical contacts may be used, although they typically protrude slightly from the surface.

The proposed mechanism is primarily focused on mechanical connection, while electrical communication and power transfer are discussed as additional possible requirements.

---

### 5.5 Symmetry and Hermaphrodite Connectors

The connector should support a large number of possible docking orientations.

#### 90-Degree Symmetry

The authors aim for a connector with 90-degree rotational symmetry.

This allows the connection interface to support four possible docking orientations around the relevant rotational axis.

Such symmetry increases the number of possible ways in which modules can connect.

#### Hermaphrodite Connection

A hermaphrodite connector is one in which identical connection interfaces can connect to one another.

Both modules possess compatible connection structures.

This eliminates the need for separate male and female connector designs.

Hermaphrodite connectors can simplify:

- Module manufacturing.
- Module compatibility.
- Docking orientation selection.
- Reconfiguration planning.
- Structural assembly.

The connector proposed in this paper is designed to be hermaphrodite.

---

### 5.6 Mechanical Strength

The connector must withstand forces experienced by the assembled robot.

The authors specifically consider:

- Tensile forces.
- Shear forces.
- Torque caused by external loading.

A connector that works during unloaded docking may not necessarily be suitable for a robot carrying loads or performing dynamic movements.

The mechanism must therefore be mechanically designed to withstand external forces while preventing accidental disengagement.

---

### 5.7 Power Consumption

MSR robots typically operate with limited battery capacity.

Therefore, the connection mechanism should ideally consume energy only during docking and undocking.

The proposed connector achieves this through a mechanical locking arrangement.

Once the latch is locked, the motor does not need to continuously apply torque to maintain the connection.

This is an important advantage over mechanisms that require continuously energized actuators to maintain connection forces.

---

### 5.8 Compactness and Geometry

The connector should occupy as little space as possible.

A smaller connector allows multiple connection interfaces to be integrated into a single robotic module.

This increases the number of possible docking positions and therefore the number of possible robot configurations.

The authors target modular robotic units based on a cubic grid with a grid size of approximately 110 mm.

The connection mechanism is designed to fit within the available space while providing sufficient strength and docking functionality.

---

## 6. Why the Authors Chose Physical Latching

The authors examine existing active connection mechanism principles and select physical latching because it provides a suitable balance between strength, energy efficiency and mechanical robustness.

The connector is intended to support relatively high forces while remaining compact and suitable for autonomous modular robotic systems.

The authors identify several desired characteristics:

1. A strong physical connection.
2. No continuous motor power required while locked.
3. A compact connector.
4. A hermaphrodite interface.
5. 90-degree rotational symmetry.
6. Retractable latches.
7. Resistance to tensile and shear forces.
8. Robustness against small alignment errors.
9. A mechanism capable of grasping across small gaps in the z-direction.

The main mechanical design challenge is to achieve all of these characteristics simultaneously.

---

## 7. Existing Latch Designs and Their Limitations

The paper compares several hook and latching principles.

### 7.1 Simple Hook Design

A simple hook can mechanically engage with an opposing connection surface.

However, the direction in which external forces act on the hook is important.

If the external force generates a torque that tends to rotate the hook toward its open position, the connection may become vulnerable to disengagement.

The force may pass through the hook, its rotational axis and the supporting structure.

The authors seek to reduce the tendency of external loading to rotate the latch open.

---

### 7.2 Clamping-Type Designs

The paper refers to existing mechanisms used in modular robotic systems such as AMAS and MTRAN III.

These systems provide mechanical locking and can direct external forces through the latch and supporting hull structures.

However, the authors are interested in increasing the grasping range, particularly along the z-direction.

This is important because their intended robotic system may experience higher mechanical forces and less precise z-axis alignment.

---

### 7.3 The Proposed Design

The proposed mechanism combines characteristics of existing robust latch designs with an additional scooping movement.

The authors aim to:

- Direct external forces through the latch structure.
- Prevent external loading from producing a strong opening torque.
- Increase the allowable z-axis misalignment.
- Improve docking robustness.
- Maintain a compact mechanical arrangement.

The resulting latch geometry is designed to move in a way that allows it to capture the opposing plate rather than merely rotate along a circular trajectory.

---

## 8. Detailed Mechanical Design of the Proposed Latching Mechanism

### 8.1 Basic Structure

The mechanism consists of several interconnected mechanical components.

The prototype shown in Figure 1 includes:

1. A DC motor.
2. A gearbox associated with the motor.
3. A spur gear system.
4. A torque-distributing gearbox.
5. Multiple latch mechanisms.

The motor generates rotational motion.

The transmission system distributes the motor's torque to the latch mechanisms.

The latches then move into or out of their locking positions.

The connector uses a common actuation system to operate multiple latch elements.

---

### 8.2 Motor and Gearbox

A DC motor provides the mechanical power required to move the latches.

The motor is coupled to a gearbox that increases the available output torque.

The mechanism is designed around the trade-off between:

- Motor size.
- Gear ratio.
- Available torque.
- Connection time.
- Friction.
- Overall mechanical dimensions.

The authors aim to minimize the motor torque required while maintaining an acceptable docking and unlocking time.

---

### 8.3 Spur Gear System

The spur gear system transfers motion from the motor-side transmission to the rest of the mechanism.

Its role is to transmit the motor's rotational motion through the mechanical assembly.

The gear system contributes to the overall transmission and torque distribution arrangement.

---

### 8.4 Torque-Distributing Gearbox

The torque-distributing gearbox allows the motor's output to be transmitted to multiple latch mechanisms.

Instead of using separate motors for each latch, a single actuation system operates several latches.

This reduces the number of actuators required.

However, distributing torque among several latch mechanisms introduces mechanical complexity and friction.

The authors specifically mention friction associated with the torque-distribution arrangement and the multiple worm gears involved.

Reducing this friction would allow the mechanism to use smaller gear ratios and potentially achieve faster docking procedures.

---

### 8.5 Latch Mechanism

The latch is the primary mechanical component responsible for locking the two modules together.

Its geometry allows it to engage with a notch or receiving structure on the opposing connection plate.

The latch does not simply rotate in a circular path.

Instead, it is guided through a specially designed movement that produces a scooping trajectory.

This trajectory enables the latch to capture the opposing plate across small positional gaps.

The latch is also designed so that the applied external forces can be redirected through the latch and the directly supporting structural area.

---

## 9. How the Scooping Motion Works

The scooping motion is one of the most important concepts in the paper.

The authors introduce a guided movement that allows the latch to move into a position where it can capture the opposing connection plate.

### 9.1 Why a Conventional Circular Hook Motion Is Insufficient

A conventional rotating hook follows a circular trajectory around its pivot.

When the opposing connection plate is slightly displaced, a purely circular hook movement may not provide sufficient capture range.

The hook may fail to engage with the notch, particularly if there is a gap between the two plates along the z-direction.

The connection mechanism may therefore require the modules to be positioned very precisely before the latch can engage.

---

### 9.2 Pin-in-Slot Guidance

The proposed design uses a specially shaped guiding arrangement involving a driving pin and a slot.

The driving pin is constrained by the slot geometry.

As the slider moves, the pin follows the slot and forces the latch to move along a prescribed trajectory.

This produces a motion that combines aspects of translation and rotation.

Instead of moving purely along a circular path, the latch tip follows a scoop-like trajectory.

The trajectory allows the latch to move underneath or capture the opposing plate.

---

### 9.3 How the Scooping Trajectory Is Generated

The mechanism uses a slider and a guided pin.

The slider moves along a defined path.

The pin interacts with the slot geometry in the latch, forcing the latch to change its orientation and position during the slider movement.

The shape of the slot controls the movement of the latch.

This guided movement creates the scoop-like trajectory.

The geometry is specifically designed so that the latch tip moves into the receiving region of the opposing connection surface.

The latch therefore has a larger effective capture range than a simple rotating hook.

---

### 9.4 Why the Scooping Motion Matters

The scooping motion allows the connector to compensate for small gaps and misalignment.

If the opposing plate is slightly displaced along the z-direction, the latch can still engage with the receiving notch.

This is particularly useful when:

- The module surfaces are not perfectly flat.
- The connection plates have bent slightly under load.
- Small gaps exist between the modules.
- Docking is performed with imperfect positioning.
- The robot cannot achieve precise alignment before attempting to connect.

The mechanism improves the robustness of docking without requiring the robotic system to perfectly align the connection surfaces.

---

## 10. How the Mechanism Locks and Unlocks

The latch mechanism is controlled through a slider and a specially shaped driving pin.

The authors describe the mechanism through the sequence illustrated in Figure 5.

### 10.1 Initial Position

The latch and slider begin in an arrangement where the hook is not yet engaged with the opposing plate.

The driving pin is positioned to initiate the latch movement.

The latch can rotate and translate according to the mechanical guidance provided by the slot.

---

### 10.2 Latch Engagement

The slider moves.

The driving pin interacts with the latch's guiding geometry.

The latch begins to move toward the opposing connection surface.

The guided motion causes the hook to approach the receiving notch.

The latch tip follows its scoop-like path.

---

### 10.3 Capture of the Opposing Plate

As the latch moves, it captures the opposing connection plate.

The hook engages with the notch or receiving region on the opposing module.

The connection begins to mechanically constrain the relative motion of the two modules.

---

### 10.4 Closing the Force Path

The latch moves into its final locked configuration.

The geometry redirects external forces through the latch and the supporting structural region.

The authors aim to ensure that external loading does not create a significant torque that would rotate the hook toward its open position.

The latch is therefore positioned so that the external force is mechanically contained within the locking arrangement.

---

### 10.5 Special Driving-Pin Mechanism

The mechanism includes a specially shaped driving pin that is important for controlling the latch movement.

The driving pin must disengage from its rotational position after the latch reaches a specific configuration.

The slider continues moving while the latch is positioned underneath the hook.

This arrangement allows the slider to complete its movement without forcing the latch to continue rotating in an undesirable manner.

The driving-pin geometry is therefore critical to the sequence of latch rotation, translation and final positioning.

---

### 10.6 Unlocking Sequence

The unlocking movement is the reverse of the locking process.

However, the timing of the mechanism is important.

During the reverse movement, the latch must begin rotating at the appropriate time.

The authors arrange the latch such that its rotation begins immediately after the latch leaves the gap between the wall and the hook.

This timing prevents the hook from reaching an undefined position before the driving pin reaches its rotational position again.

The authors mention that a spring can help maintain the hook's position during this transition.

The spring can support the mechanism by maintaining the appropriate orientation while the driving pin re-engages with the rotational mechanism.

---

## 11. Force Transmission and Mechanical Robustness

### 11.1 External Force Handling

The connector must withstand external forces applied to the assembled modular robotic structure.

The paper focuses on three types of mechanical loading:

- Tensile force.
- Shear force.
- Torque.

The latch geometry is designed to direct external forces through the hook and its supporting structural region.

This reduces the possibility of the external force directly producing an opening torque on the latch.

---

### 11.2 Force Paths

A force path describes how an applied load is transmitted through the mechanical structure.

In a simple hook design, external forces may pass through:

- The hook.
- The hook's rotational axis.
- The surrounding housing.

This may produce a torque that tends to open the hook.

In the proposed design, the authors seek to redirect the force path so that the load is primarily contained within the latch and the directly supporting structural region.

This is intended to improve mechanical robustness.

The design attempts to prevent the external force from acting in a way that easily disengages the latch.

---

### 11.3 Why the Latch Geometry Is Important

The strength of a physical connector is not determined only by the thickness or material of the latch.

The geometry of the hook and the way it interacts with the receiving plate determine how forces are transmitted.

A mechanically strong latch may still be vulnerable if the applied force creates an opening torque.

Therefore, the design focuses on the force path in addition to the latch material and dimensions.

---

## 12. Prototype Dimensions and Configuration

The paper presents both four-latch and two-latch versions of the mechanism.

### 12.1 Four-Latch Version

The four-latch mechanism is designed to fit within a connection board approximately 80 mm × 80 mm.

The arrangement allows multiple latch mechanisms to be distributed around the connector.

The four-latch configuration provides multiple engagement points.

---

### 12.2 Two-Latch Version

The authors also developed a two-latch version.

This version simplifies the mechanical arrangement.

The two-latch design reduces:

- Torque-distribution complexity.
- Friction in the overall mechanism.
- Mechanical size.

The two-latch version fits within a circular board approximately 65 mm in diameter and has a height of approximately 16 mm in the configuration described.

---

### 12.3 Board Dimensions

The prototype connection board shown in Figure 2 has a size of approximately 80 mm × 80 mm.

The authors also describe the smaller two-latch version.

The mechanism's compact dimensions are important because the connector must be integrated into multiple faces of a modular robotic unit.

---

## 13. Load and Alignment Experiments

The authors perform experiments to evaluate the strength and alignment tolerance of the proposed latching mechanism.

The purpose of these tests is to determine whether the mechanism can withstand substantial mechanical loads while maintaining a reliable connection.

### 13.1 Experimental Setup

The experimental setup uses two connection boards.

The first board, B1, contains the active connection mechanism.

It is fixed against a wall using screws.

The second board, B2, acts as the opposing connection surface.

The opposing board contains notches that allow the latches from B1 to engage.

For the load experiments:

- The DC motor is removed.
- The mechanism is tested using two latches.
- The other two latch positions are replaced by spring-loaded blockers.
- The blockers provide rotational support without acting as additional latches.

This setup allows the researchers to evaluate the mechanical connection under external loads.

The motor is removed because the experiment is focused on the strength of the locked mechanical connection rather than motor actuation.

---

### 13.2 Latch Construction

Each latch is constructed from two identical pieces.

The pieces are approximately 1.6 mm thick.

The two pieces are glass-fiber-reinforced plastic.

They are copper-plated and soldered together.

The resulting latch has a total thickness of approximately 3.2 mm.

The weakest cross-sectional area of the latch is approximately 7.7 mm².

This cross-sectional area is important because it represents a region where mechanical stresses may be concentrated.

---

### 13.3 Tensile Load Test

The tensile test evaluates the connector's ability to resist a force pulling the two connection boards apart.

The force is applied along the z-axis.

The purpose is to evaluate whether the latch can maintain the connection when the two modules experience a separation force.

The connection is tested with a static load of 18 kg.

---

### 13.4 Shear Load Test

The shear test evaluates the connector's ability to resist lateral forces.

The applied shear force is directed along the negative y-axis in the experimental coordinate system.

Shear loading is important because modular robotic structures may experience lateral forces during locomotion, manipulation or interaction with their environment.

The connection is tested with a static load of 18 kg.

---

### 13.5 Torque Test

The torque test evaluates the connector's resistance to rotational loading.

The authors apply the load using the housing as a lever.

The lever length is approximately 40 mm.

A static load of 18 kg applied at this lever produces a torque of approximately 7 Nm.

The torque test evaluates the ability of the connector to resist rotation caused by external loading.

---

### 13.6 Experimental Results

The authors report successful tests under the three loading conditions:

| Test | Loading condition | Reported result |
|---|---|---|
| Tensile test | 18 kg static load | Successfully tested |
| Shear test | 18 kg static load | Successfully tested |
| Torque test | 18 kg static load with 40 mm lever | Successfully tested |

The torque corresponds to approximately 7 Nm.

The authors demonstrate that the mechanism is capable of supporting substantial loads in the tested configurations.

However, the experiments use only two active latches.

The authors also note that using two latches instead of four results in less evenly distributed forces and torques.

The supporting walls of the connection boards may eventually bend under loading.

---

## 14. Alignment Tolerance

The mechanism is designed to tolerate small positional and angular misalignments.

The authors evaluate the alignment capabilities of the mechanism using the geometry of the latch and the opposing receiving notch.

### 14.1 Angular Misalignment

The mechanism is designed to compensate for an angular misalignment around the y-axis.

The reported angular tolerance is:

**1.7 degrees**

This tolerance is achieved through the geometry of the latch's scooping movement.

---

### 14.2 z-Axis Misalignment

The mechanism is also designed to tolerate a positional gap along the z-axis.

The reported z-axis misalignment tolerance is:

**1 mm**

This tolerance is achieved through the scooping movement of the latch into the receiving notch.

The values are obtained from the CAD model in SolidWorks.

The latch is designed to capture a plate with a thickness of approximately 1.6 mm.

---

### 14.3 How the Misalignment Compensation Works

When the opposing connection plate is displaced slightly along the z-axis, the latch tip follows its guided trajectory.

The scoop-like movement allows the latch to move into the notch and capture the plate.

Instead of requiring the opposing plate to be perfectly positioned, the latch geometry compensates for the small gap.

The latch's tip slope is designed to improve its ability to overcome the z-axis displacement.

The authors note that larger latch geometries could potentially allow greater misalignment tolerance.

However, increasing latch size also affects the overall connector dimensions.

---

### 14.4 Trade-Off Between Compactness and Alignment Tolerance

The mechanism must balance two competing requirements.

A larger latch may provide:

- Greater grasping range.
- Increased tolerance to misalignment.
- Potentially more robust engagement.

However, a larger latch requires more space.

A compact connector may not provide sufficient space for both a large latch and a large receiving notch.

Therefore, the size of the latch and the notch must be carefully chosen according to the desired connector dimensions and docking tolerance.

---

## 15. Actuation and Motor Selection

### 15.1 Actuation Requirements

The authors aim to minimize the required motor torque while maintaining an acceptable connection time.

The mechanical transmission is designed to distribute the motor's torque across multiple latch mechanisms.

The design uses gearing to increase the torque available to the latches.

However, the transmission introduces friction.

The authors identify friction within the actuation system as an important factor affecting performance.

---

### 15.2 Motor Options

The authors describe two low-cost DC motor and gearbox combinations.

| Motor configuration | Gear ratio | Time to retract four latches |
|---|---|---|
| 12 mm flat motor | 75:1 | 15 seconds |
| 15 mm flat motor | 30:1 | 5 seconds |

The two options provide different trade-offs between mechanical dimensions, gear ratio and connection time.

The higher gear ratio configuration provides a slower operation.

The lower gear ratio configuration allows the latches to retract more quickly.

---

### 15.3 Friction in the Transmission

The authors are still working on reducing friction within the actuation system.

The friction arises partly from the arrangement used to distribute torque to multiple latches.

The system includes several worm gears as part of the transmission arrangement.

Reducing this friction could allow:

- Smaller gear ratios.
- Lower motor torque requirements.
- Faster docking and undocking.
- Improved overall efficiency.

The paper identifies friction reduction as an important area for future mechanical improvement.

---

### 15.4 Overall Connector Dimensions

The overall mechanism, including the actuators, is approximately 16 mm in height.

The four-latch version fits within an approximately 80 mm × 80 mm board.

The two-latch version fits within a circular board approximately 65 mm in diameter.

The authors aim to maintain a compact design so that the connection mechanism can be integrated into modular robotic units.

---

## 16. Self-Reconfiguration Planning

Self-Reconfiguration Planning (SRP) determines how a modular robotic system should transition from one configuration to another.

The goal is to identify a sequence of actions that transforms the initial arrangement of modules into the desired final arrangement.

The connector design directly affects this planning process.

---

### 16.1 Three Fundamental Questions

The authors identify three essential questions for self-reconfiguration planning.

#### A. Possibility

Does a valid sequence of actions exist that allows the robot to transition from the initial configuration to the target configuration?

This involves determining whether the required module movements and connections are physically feasible.

#### B. Optimality

If multiple reconfiguration sequences are possible, which sequence is preferable?

The authors give the number of reconfiguration steps as an example of an optimization criterion.

A shorter reconfiguration sequence may reduce the time or energy required to transform the robot.

#### C. Computability

How long does it take to find a suitable reconfiguration sequence?

The computational complexity may increase as the number of modules and possible configurations increases.

A planning algorithm must therefore balance solution quality with computational efficiency.

---

### 16.2 Why Hermaphrodite Connectors Help

In conventional male-female connector arrangements, docking must account for connector compatibility.

Male connectors must be positioned near compatible female connectors.

This introduces additional restrictions into the reconfiguration process.

In a hermaphrodite connector system, identical interfaces can connect to one another.

Therefore, all compatible connection faces can potentially be used for docking.

This increases the number of possible configurations.

---

### 16.3 Effect on the Solution Space

Hermaphrodite connectors increase the number of feasible connection arrangements.

This creates a larger solution space.

A larger solution space can have two important advantages.

#### Increased Possibility

A larger set of available docking arrangements increases the likelihood that a feasible reconfiguration path exists between two configurations.

#### Improved Optimality Potential

A larger solution space may contain shorter or more efficient reconfiguration sequences.

The planner may have more options for arranging and moving modules.

---

### 16.4 Effect on Computational Complexity

A larger solution space also creates a larger search space.

This can make planning more complicated.

If an effective high-level planning strategy is available, the larger solution space may be easier to exploit.

However, if planning relies on random search over possible configurations, the larger search space may increase computation time.

Therefore, hermaphrodite connectors can improve the flexibility of reconfiguration but do not automatically guarantee faster planning.

The effectiveness depends on the planning algorithm.

---

## 17. Active Connection Mechanism in Webots Simulation

The authors introduce simulation features in Webots to evaluate the mechanism and study its behavior in larger modular robotic structures.

Webots is used as a physics-based robotic simulation environment.

The objective is to simulate the behavior of the connector and use the simulation to study the performance of modular robot assemblies.

The simulation allows robotic modules to dynamically connect and disconnect.

---

### 17.1 Dynamic Connection and Disconnection

The Webots framework allows controller programs to access simulated sensors and actuators.

The controller can detect compatible connectors and dynamically establish or remove connections between modules.

The framework supports different connection mechanism principles.

It also allows:

- Symmetric and asymmetric connectors.
- Different numbers of docking orientations.
- User-defined docking tolerances.
- Runtime connection and disconnection.

The authors extend the simulation framework to better represent the physical latch mechanism.

---

### 17.2 Snap Mechanism

The authors introduce a new simulation feature called the snap mechanism.

The snap mechanism allows the simulated connectors to automatically align when they are sufficiently close and when the connection mechanism is activated.

The connection surfaces are pulled together and aligned to the closest compatible docking orientation.

The mechanism uses parameters that define the allowable docking tolerances.

#### distanceTolerance

This parameter defines the allowable distance between the connector surfaces.

It corresponds to the physical z-axis misalignment tolerance discussed in the mechanical design.

The authors relate this parameter to the experimentally derived z-axis tolerance.

#### rotationTolerance

This parameter defines the allowable rotational misalignment.

It corresponds to the angular misalignment tolerance of the physical mechanism.

The authors relate this parameter to the measured angular alignment capability.

#### axisTolerance

This parameter depends on the angular difference between the two connector z-axes.

It defines an additional geometric tolerance for connector compatibility.

When the controller activates the connection mechanism, the simulator automatically aligns the connection surfaces within the specified tolerances.

---

### 17.3 Physical-to-Simulation Parameter Transfer

The authors aim to use experimentally and geometrically measured tolerances from the physical connector to configure the simulation.

This provides a connection between the physical mechanism and the simulated model.

The idea is to use the real connector's alignment capabilities to define the behavior of the simulated docking mechanism.

The authors hope this will provide a more realistic basis for predicting the behavior of larger modular robotic assemblies.

---

### 17.4 Rupture Simulation

The authors also introduce a rupture simulation feature.

This feature allows the simulated connection to break when external forces exceed a specified strength threshold.

The simulator measures the instantaneous forces acting on the connection.

If the force exceeds the user-defined tensile or shear strength, the connection is destroyed.

This allows the researchers to simulate the failure of connectors under external loading.

---

### 17.5 Dropping Experiment

The paper presents a simulation experiment involving two connected robotic modules.

The modules are dropped onto a solid block from different heights.

The weight of module A is considerably greater than that of module B.

The setup is designed to keep module A positioned on the block while the connected structure experiences impact.

Two dropping conditions are evaluated.

#### Higher Drop

The connected modules are dropped from a greater height.

The connection experiences a larger impact force.

The simulated connection breaks when the instantaneous force exceeds the specified connection strength.

#### Lower Drop

The connected modules are dropped from a lower height.

The resulting impact force is smaller.

The connection remains intact in this experiment.

---

### 17.6 What the Rupture Simulation Demonstrates

The simulation allows the researchers to study the mechanical behavior of connected modular structures under external loading.

The connector can remain intact under some conditions and rupture under others.

This provides a way to evaluate the mechanical strength of modular assemblies.

The simulation feature can potentially be used to investigate:

- Connection strength.
- Impact loading.
- Structural robustness.
- Module configurations.
- Failure conditions.

The authors intend to use such simulations to estimate the behavior of larger modular robot assemblies.

---

## 18. Discussion

The proposed mechanism combines the robust latch characteristics of existing designs, such as AMAS and MTRAN III, with a larger grasping range achieved through the scooping movement.

The primary objective is to improve the reliability of docking when the connection surfaces are slightly misaligned.

The mechanism provides:

- Physical locking.
- A force path intended to reduce latch-opening tendencies.
- Increased z-axis grasping capability.
- Tolerance to small angular misalignment.
- A compact mechanical arrangement.
- Hermaphrodite connection interfaces.
- 90-degree docking symmetry.

The additional scooping motion improves the ability of the connector to capture an opposing plate across small gaps.

However, the authors acknowledge that this additional functionality comes at a cost.

The prototype is more mechanically complex and less compact than some existing latch designs.

The allowable misalignment depends on the size of the latch and the receiving notch.

Increasing the grasping range may require larger mechanical structures.

This creates a trade-off between connector compactness and docking robustness.

---

### 18.1 Limitations of the Mechanism

The paper identifies several limitations and areas requiring further investigation.

#### A. Mechanical Complexity

The proposed mechanism is more complex than some existing latch designs.

The additional guided motion requires a more complicated mechanical arrangement.

#### B. Compactness

The increased grasping capability comes at the cost of reduced compactness relative to some existing designs.

The mechanism must balance the size of the latch and notch against the available space.

#### C. Alignment Tolerance

The mechanism compensates for only a limited amount of misalignment.

The reported tolerances are approximately:

- 1 mm z-axis displacement.
- 1.7 degrees angular misalignment.

Larger misalignments may require additional movement from the robotic modules themselves.

#### D. Friction

The transmission system experiences friction.

This friction affects the actuation system and may limit the use of smaller gear ratios.

#### E. Structural Deformation

The load experiments indicate that the supporting walls of the connection boards may eventually bend under loading.

This suggests that the connector's overall structural design, not only the latch, must be considered.

#### F. Detachment Under Loaded Conditions

The authors state that it is not yet known how the mechanism will perform when detaching a larger modular robotic structure whose individual modules are under tensile and shear stress.

Further experiments are required.

---

### 18.2 Future Improvements

The authors suggest that further work could focus on:

- Reducing friction in the actuation system.
- Improving the compactness of the connector.
- Increasing grasping range.
- Evaluating the connector in larger modular robot structures.
- Testing detachment under tensile and shear loading.
- Improving simulation fidelity using physical test data.
- Investigating mechanical compliance and wiggling movements for larger alignment errors.

Mechanical compliance and additional movement from the robotic modules could help compensate for misalignments beyond the range handled directly by the latch.

---

## 19. Conclusion

The paper presents a robust active connection mechanism for modular self-reconfigurable robotic systems based on physical latching.

The mechanism combines a mechanically strong latch with a guided scooping movement.

The scooping motion allows the latch to capture an opposing connection plate despite small positional misalignments.

The mechanism is actuated by a DC motor through a gear and torque-distribution system.

The connector is designed to be compact, hermaphrodite, retractable, symmetrical at 90-degree intervals and capable of maintaining a locked connection without continuous motor power.

The authors experimentally evaluate the connector under tensile, shear and torque loading.

The mechanism successfully withstands the reported static loads of 18 kg and a torque of approximately 7 Nm in the described experimental setup.

The connector is also designed to compensate for approximately 1 mm of z-axis misalignment and 1.7 degrees of angular misalignment.

The authors additionally develop simulation features in Webots to model connector alignment, dynamic connection and disconnection, and rupture under external forces.

The simulation provides a framework for evaluating the behavior of larger modular robotic structures.

Overall, the paper demonstrates that a physically latched connector with a carefully designed guided motion can improve the robustness of docking in modular self-reconfigurable robotics, particularly when small alignment errors and relatively high external forces are expected.

---

# 20. Important Mechanical Concepts to Understand

| Concept | Explanation |
|---|---|
| Active Connection Mechanism (ACM) | A mechanism that actively connects and disconnects robotic modules. |
| Physical latching | Mechanical locking using hooks, latches, pins or similar structures. |
| Hermaphrodite connector | Identical connection interfaces that can connect to one another. |
| 90-degree symmetry | Four possible rotational docking orientations around the relevant axis. |
| Scooping motion | A guided latch movement that captures the opposing connection plate across small gaps. |
| Pin-in-slot guidance | A mechanical arrangement that constrains the movement of a pin and produces a prescribed latch trajectory. |
| Force path | The route through which external forces are transmitted through a mechanical structure. |
| Tensile loading | A force that pulls two connected modules apart. |
| Shear loading | A force acting laterally across a connection. |
| Torque loading | A rotational load applied to the connection. |
| z-axis misalignment | A positional gap or displacement perpendicular to the connection face. |
| Angular misalignment | A rotational deviation between the two connection surfaces. |
| Torque distribution | Transmitting motor torque to multiple latch mechanisms. |
| Self-reconfiguration planning | Determining the sequence of actions required to change the configuration of a modular robot. |
| Rupture simulation | Simulation of connection failure when external forces exceed a specified threshold. |

---

# 21. Key Parameters and Results

| Parameter | Value |
|---|---|
| Cubic robot grid size | 110 mm |
| Four-latch board size | 80 mm × 80 mm |
| Two-latch board diameter | 65 mm |
| Mechanism height | Approximately 16 mm |
| Latch thickness | 3.2 mm |
| Individual material layer thickness | 1.6 mm |
| Weakest latch cross-sectional area | Approximately 7.7 mm² |
| Static tensile load test | 18 kg |
| Static shear load test | 18 kg |
| Torque test | Approximately 7 Nm |
| Torque lever length | 40 mm |
| z-axis misalignment tolerance | 1 mm |
| Angular misalignment tolerance | 1.7 degrees |
| Motor option 1 | 12 mm flat motor, 75:1 gearbox |
| Retraction time, option 1 | 15 seconds for four latches |
| Motor option 2 | 15 mm flat motor, 30:1 gearbox |
| Retraction time, option 2 | 5 seconds for four latches |

---

# 23. Overall Takeaway

The paper is fundamentally about designing a connector that makes modular robotic systems mechanically reliable.

The authors do not simply design a hook that attaches two robot modules.

They focus on how the latch moves, how the opposing plate is captured, how external forces are transmitted through the latch, how much misalignment can be tolerated and how the mechanism can remain locked without continuous power.

The most important mechanical feature is the **scooping motion generated by the guided pin-and-slot arrangement**.

This motion increases the effective grasping range of the latch and allows the connector to engage despite small positional gaps.

The mechanism combines physical locking, mechanical force routing, guided motion, compact actuation and hermaphrodite docking to improve the robustness of modular self-reconfigurable robotic systems.
