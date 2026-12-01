# SnailBot: A Continuously Dockable Modular Self-reconfigurable Robot Using Rocker-bogie Suspension

# Authors: Da Zhao and Tin Lun Lam



#  1. Executive summary
The paper presents SnailBot, a modular robot designed to connect with other identical robots at almost any location and orientation on a three-dimensional spherical surface.

The main problem it addresses is the difficulty of docking modular robots when their connectors must align at specific positions.

Traditional modular robots often use pins, holes, hooks or magnets at fixed docking locations. Small alignment errors caused by manufacturing tolerances, sensor inaccuracies, gravity or external forces can prevent successful docking.

SnailBot addresses this using a 3D continuous magnetic docking mechanism.

It consists primarily of:
- A spherical ferromagnetic shell.
- A six-wheel rocker-bogie chassis.
- Four embedded N52 neodymium magnets.
- A specially designed mechanical transmission.
- A hybrid wheel arrangement.
The combination allows a module to attach to another module, detach, and move across connected modules.








myweb.cuhk.edu.cn


Central takeaway: Instead of requiring modules to connect at predefined docking points, SnailBot makes a large portion of the robot's spherical surface available for docking.

This increases flexibility and reduces the need for precise connector alignment.
# 2. Purpose and objectives of the research
The paper has four main objectives.
Objective	What the researchers want to achieve
Continuous docking	Allow modules to connect without fixed docking locations
Stable connections	Improve structural stability compared with earlier freeform modular robots
Self-reconfiguration	Allow modules to change their positions within an assembled structure
Obstacle traversal	Allow a module to climb over other connected modules

An important motivation is that modular robots can be more adaptable than conventional robots.

Instead of designing a different robot for every task, the same modules can form different configurations.

For example:






















10











- Form a robotic arm to manipulate objects.
- Form a larger structure to cross obstacles.
- Assemble into temporary structures.
- Rearrange themselves depending on the task.
The broader goal is to develop modular robots that can operate in unstructured and changing environments.

# 3. SnailBot architecture and components
The robot is inspired by the anatomy of a land snail.

A snail has a shell and a muscular foot. Similarly, SnailBot has a spherical shell and an internal mobile chassis.








itmedia.co.jp


Component	Function	Importance
Spherical ferromagnetic shell	Provides the docking surface	Enables continuous docking
N52 neodymium magnets	Generate magnetic attraction	Attach modules together
Six-wheel chassis	Provides locomotion	Allows movement
Rocker arm	Lifts the front portion of the chassis	Enables climbing and separation
Bevel-worm transmission	Distributes motor power	Reduces motor count and mechanical complexity
Mecanum wheels	Assist movement and manoeuvring	Help movement on flat and spherical surfaces
Ordinary middle wheels	Provide traction	Assist climbing and movement

The design has two major subsystems:
1. The docking system.
2. The locomotion and transmission system.
These work together. The magnetic connection holds the robot against another module, while the wheels and rocker mechanism allow it to move over that module.
# 4. The most important innovation: 3D continuous docking
This is the main contribution of the paper and the part most relevant to your TETRIS project.
##  4.1 Why conventional docking is a problem
Consider two modules with fixed docking pins and holes.








wasyresearch.com


For the modules to connect:
- The pins must align with the holes.
- The docking faces must approach at the correct orientation.
- The distance between connectors must be appropriate.
Even a small error can prevent successful docking.

SnailBot removes the dependence on these predefined docking locations.
##  4.2 How SnailBot's docking mechanism works








peggyw0.github.io


The mechanism uses two important elements:

1. Ferromagnetic spherical shell

The shell is made of a material that is attracted to magnets. It acts as a continuous receiving surface.

2. Embedded permanent magnets

The magnets are installed inside the mobile chassis. Their attraction to another module's shell creates the connection.

The docking sequence is:
Docking sequence
1. Approach
   
   One module moves towards another module.
2. Magnetic attraction
   
   The embedded magnets attract the ferromagnetic shell.
3. Attachment
   
   The module attaches to the spherical surface without requiring alignment with a particular connector hole or pin.
4. Stable contact
   
   The magnetic force maintains contact between the modules.
5. Movement after docking
   
   The wheels and rocker mechanism allow the attached module to move over the spherical surface.

##  4.3 Magnet arrangement and specifications
The researchers use:
Parameter	Specification
Number of magnets	4
Material	Neodymium
Magnet grade	N52
Shape	Cubical
Dimensions	15 × 15 × 15 mm
Arrangement	Alternating polarity
Rear magnet positioning	0.5 mm closer to shell than front magnet
Rear magnet-to-shell distance	1.75 mm in the reported configuration
Reported normal magnetic force	86.7 N

Why are four magnets used?

A single magnet might produce an unstable attachment. Distributing the magnets helps generate a more controlled magnetic connection.

Why are the rear magnets closer?

When the rocker arm lifts, the robot experiences forces that could cause its rear portion to tilt upwards.

The researchers therefore make the rear magnetic attraction stronger to maintain contact.

This is a particularly important design lesson: magnet placement must account for the forces generated during movement, not just the force needed to attach two stationary modules.

The paper reports that 86.7 N is approximately equivalent to the weight of eight modules. This is the reported normal magnetic force, not a guaranteed eight-module safe payload or a direct measurement of shear capacity.
##  4.4 Why is this different from EP-Face?
This distinction matters for your docking research.
EP-Face	SnailBot
Flat docking faces	Spherical docking surface
Electro-permanent magnets	Permanent magnets
Magnetic state can be switched	Magnetic attraction is passive
Rotationally symmetric face connection	Continuous attachment over a 3D surface
Designed for docking faces to meet	Allows a module to move over another module's surface

SnailBot does not use an electro-permanent magnet to switch its connection off.

Its separation is achieved through mechanical movement and wheel traction.

This means the docking mechanism and the locomotion mechanism are closely connected.
# 5. Locomotion mechanism: how does SnailBot move?
Docking alone is not sufficient for self-reconfiguration.

Imagine two robots connect. How does one robot move to another location after connecting?

This is where the six-wheel rocker-bogie chassis becomes important.
5.1 Rocker-bogie suspension








livephysics.com


Rocker-bogie suspension is commonly associated with planetary exploration rovers.

It helps a robot travel across uneven surfaces by allowing its wheels to maintain contact with the terrain.

In SnailBot, this mechanism is adapted to help the robot climb over other modules.

The rocker arm lifts the front portion of the robot, allowing the front wheels to contact the spherical shell of another module.

The wheels then provide the friction needed to move upwards.
5.2 Six wheels but only three motors
This is another interesting contribution.

A conventional six-wheel rocker-bogie robot might use several motors for its wheels and steering.

SnailBot uses only three driving motors:
Motor	Function
Side motor 1	Drives wheels on one side
Side motor 2	Drives wheels on the other side
Middle motor	Drives the rocker arm and contributes to front-wheel movement

The authors achieve this using a parallel-type coaxial differential transmission.








injasa.com


5.3 What is the special transmission doing?
The transmission uses:
- Bevel gears.
- Worm gears.
- A coaxial differential arrangement.
The side motors drive the wheel systems.

The middle motor drives the rocker arm but also contributes to the rotation of the front four wheels.

Why is this necessary?

When the rocker lifts, the middle wheels travel over the spherical shell.

If the rocker moves but the wheels do not rotate appropriately, the wheels slide against the shell.

Sliding creates friction and increases the torque required.

The special transmission coordinates the wheel rotation with the rocker movement, converting much of this sliding into rolling.

This:
- Reduces sliding friction.
- Reduces wheel wear.
- Reduces the torque required to lift the rocker.
- Helps the robot climb over other modules.
This is a clever example of using mechanical design to reduce the number of motors and simplify control.
6. Why does SnailBot have different types of wheels?








s-khannayamamoto.github.io


The six-wheel chassis consists of:
- Four outer mecanum wheels.
- Two ordinary middle wheels.
Mecanum wheels








nepal.ubuy.com


Mecanum wheels have small rollers arranged at an angle.

They allow a robot to generate movement in different directions.

SnailBot uses them on the outer four wheels to assist movement on flat surfaces and spherical surfaces.
Ordinary middle wheels
These provide traction and contribute to the climbing mechanism.

The researchers selected this hybrid arrangement to accommodate both flat and spherical surfaces.

This is important because the robot must operate in two different situations:
1. Moving independently on the ground.
2. Moving while attached to another spherical module.
A wheel configuration that works well on a flat floor may not necessarily work when the robot is climbing over another module.

# 7. Four basic actions: what can SnailBot actually do?
The paper identifies four fundamental motion primitives.

These are the building blocks of the entire self-reconfiguration process.
The four motion primitives










1. Connection

One module attaches itself to another module.

Purpose: Enables self-assembly.













2. Separation

A module detaches itself from another module.

Purpose: Allows the configuration to change.













3. Adjacent transition

A module moves from its current position to an adjacent module.

Purpose: Allows movement around an existing structure.













4. Nonadjacent transition

A module moves to a nonadjacent module, potentially passing over intervening modules.

Purpose: Enables more complex three-dimensional rearrangements.



An important distinction:
- Connection and separation enable modules to join and leave a structure.
- Adjacent and nonadjacent transitions enable them to move around an existing structure.
Together, these actions allow the overall robot configuration to change.
# 8. Experimental demonstrations and applications
The researchers demonstrate two particularly interesting applications.
A. Multiple SnailBots forming a robotic arm








newatlas.com


Multiple modules connect to form a robotic arm.

The connection between two modules behaves like a spherical joint with three controllable degrees of freedom, subject to the nonholonomic constraints mentioned in the paper.

The movement of the lower modules allows the overall arm to manipulate and carry an object.

Why is this useful?

Instead of constructing a fixed-length robotic arm, we can assemble a manipulator from multiple smaller units.

The configuration can potentially be changed depending on the task.
B. Multiple SnailBots climbing an obstacle








electronics360.globalspec.com


The paper demonstrates three modules working together to cross an obstacle taller than a single module.

The modules stack on one another to create a temporary ladder.

Subsequent modules can climb using the previously assembled structure.

Why is this useful?

It demonstrates cooperative mobility: multiple small robots can achieve something that one robot cannot achieve independently.
# 9. What did the paper successfully achieve?
Research objective	Demonstrated outcome
3D continuous docking	Demonstrated
Docking without predefined alignment locations	Demonstrated
Stable magnetic attachment	Demonstrated
Connection and separation	Demonstrated
Adjacent transition	Demonstrated
Nonadjacent transition	Demonstrated
Robotic arm formation	Demonstrated
Cooperative obstacle climbing	Demonstrated
Fully autonomous self-reconfiguration	Not demonstrated

An important limitation: the paper states that all experiments were remotely controlled.

The researchers identify perception systems and self-reconfiguration algorithms as future work.

So SnailBot demonstrates the mechanical and locomotion feasibility of the concept, rather than a complete autonomous modular robot system.
ICRA22_0763_FI.pdf

# 10. Applying SnailBot to the TETRIS project
This is where we need to distinguish between understanding the research and deciding what to implement.

Your TETRIS project has a different mechanical architecture. You have:
- N20 geared motors with encoders.
- MG996R servos for rotating docking faces.
- DS3115 servo for tilting a connected module.
- ESP32 controller.
- MPU6050 IMU.
- Magnetic docking components.
- Guide pins and contact switches.
- PETG structural parts and potentially TPU components.
SnailBot is therefore a reference architecture, not a design that should be copied directly.
10.1 What can we borrow from SnailBot?
Features worth adapting










1. Continuous magnetic docking

Investigate whether your docking faces can use rotationally symmetric magnetic arrangements to reduce the need for precise angular alignment.
High priority













2. Magnet distribution and force analysis

Study how magnet position, spacing and orientation affect attachment strength and stability.
High priority













3. Controlled mechanical movement

Investigate how your existing servos can control docking-face rotation, tilting and potentially mechanical locking.
Further investigation













4. Contact verification

Use contact switches and IMU information to determine whether modules have connected correctly.
High priority



10.2 What should we NOT directly copy?
SnailBot feature	Recommendation for TETRIS
Complete spherical shell	Not necessary unless you redesign the chassis
Internal mobile rocker chassis	Not necessary for your current design
Special bevel-worm transmission	Probably excessive complexity
Six-wheel hybrid arrangement	Retain your existing mobile platform
Embedded magnet configuration	Study and adapt
Continuous spherical docking surface	Investigate as an alternative docking architecture

The biggest question is whether you need:

Option A: A module that connects at any rotational angle around a docking face.

Option B: A module that can connect from arbitrary directions in 3D, like SnailBot.

These are substantially different design requirements.

SnailBot achieves the second through its spherical architecture. A conventional flat docking plate with circularly arranged magnets does not automatically achieve the same capability.
11. Engineering considerations before implementation
These are the aspects I would pay particular attention to while developing your mechanism.
Consideration	Why it matters	What you should investigate
Magnetic holding force	Prevents modules from separating	Pull-off force at actual operating gap
Shear resistance	Prevents modules sliding across each other	Lateral load tests
Rotational stability	Prevents unwanted twisting	Torque resistance
Magnet positioning	Changes the force distribution	Different arrangements and spacing
Air gap	Magnetic attraction falls with increasing separation	Shell thickness, protective covers and tolerances
Weight	Affects motor requirements and mobility	Total mass of each module
Centre of gravity	Affects tipping and stability	Component placement
Mechanical tolerances	Affect assembly and docking	CAD tolerances and print accuracy
Servo torque	Determines whether the mechanism can move under load	Torque calculations and testing
Power consumption	Affects operating time	Battery and motor current measurements
Repeated docking	Magnets and mechanical components experience repeated loads	Cycle testing

Particularly important: magnetic force is not the same as holding capacity
The reported 86.7 N in SnailBot is a normal magnetic force.

It does not mean the connection can automatically withstand 86.7 N in every direction.

For your project, you must test:
1. Pulling the modules directly apart.
2. Sliding one module sideways.
3. Applying a twisting moment.
4. Applying a load that causes the docking faces to tilt.
A connection can have excellent pull-off strength but still slide or rotate relatively easily.
Structural material considerations
For your existing material choices:
Component	Suggested material
Docking face	PETG
Structural brackets	PETG
Magnet holders	PETG
Cushioning pads	TPU 95A
Guide pins	Metal
Pivot shafts	Metal
Bearings	625ZZ, if appropriate for the shaft and loading

TPU can cushion impacts, but avoid putting thick, compressible TPU between magnetic faces if that increases the gap too much.
