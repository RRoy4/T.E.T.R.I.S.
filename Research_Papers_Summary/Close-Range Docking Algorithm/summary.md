# A Reliable Docking Mechanism and Close-Range Docking Algorithm for Modular Reconfigurable Robots

> **A compact mechanical docking interface combined with infrared-assisted close-range alignment for reliably connecting mobile robotic modules.**

**Authors:** Bin Huang, Boli Zhou, Hongsen Pang, Jian Xu, Hongbin Fang  
**Conference:** 2023 9th International Conference on Mechatronics and Robotics Engineering (ICMRE)  
**Year:** 2023  
**Pages:** 78–83  
**DOI:** 10.1109/ICMRE56789.2023.10106592  
**Paper:** https://ieeexplore.ieee.org/abstract/document/10106592

---

## 1. Introduction

Modular self-reconfigurable robots consist of multiple robotic modules that can physically connect and disconnect to construct different robotic configurations. Through reconfiguration, individual modules can collectively achieve functionalities that are difficult or impossible for a single module to perform.

However, achieving autonomous docking between modules is challenging. Even when two modules are capable of navigating towards one another, successful docking requires accurate relative positioning, alignment of their mechanical interfaces and reliable physical engagement.

This paper addresses the docking problem in chained modular mobile robots through two primary contributions:

1. **Mechanical docking mechanism:** A compact docking interface designed to provide reliable and stable rigid coupling between modules.
2. **Close-range docking algorithm:** An infrared-sensor-based docking method designed to guide self-reconfigurable wheeled robots during the final docking stage.

The proposed approach combines the physical connection mechanism with sensor-assisted close-range docking, addressing both the mechanical and positioning aspects of modular robot connection.

---

## 2. Problem Statement

Docking between independently moving robotic modules requires the approaching module to position itself accurately relative to the receiving module while ensuring that the physical interfaces successfully engage.

The docking process faces several challenges.

### 2.1 Relative Positioning

The approaching module must reach an appropriate position relative to the target module. Small positional errors can prevent the docking interfaces from engaging correctly.

### 2.2 Orientation Alignment

The two interfaces must be oriented appropriately before contact. Angular misalignment can cause the interfaces to collide incorrectly, slide past each other or fail to engage.

### 2.3 Close-Range Sensing

Conventional navigation methods may not provide sufficient precision for the final docking stage. The robot requires sensing that can provide useful information when it is sufficiently close to the target.

### 2.4 Mechanical Engagement

The docking interfaces must physically engage and establish a connection capable of maintaining the relative configuration of the modules.

### 2.5 Rigid Coupling

After engagement, the connection must resist unwanted relative motion. A weak or unstable connection would compromise the mechanical integrity of the assembled robot.

The paper addresses these problems by designing a compact docking mechanism and combining it with an infrared-based close-range docking approach.

---

## 3. Proposed System

The proposed docking system consists of two complementary subsystems.

### 3.1 Mechanical Docking Interface

The mechanical interface is designed to establish a physical connection between two modular mobile robots.

Its primary objective is to provide stable rigid coupling while maintaining a compact mechanical structure.

The mechanical interface serves as the physical connection point between modules, enabling the modules to form a chained robotic configuration.

### 3.2 Infrared-Based Docking System

The close-range docking approach uses infrared sensors to assist the approaching robot in the final docking process.

Infrared sensing provides information that can be used during the close-range approach, allowing the robot to adjust its movement relative to the docking target.

The mechanical and sensing subsystems therefore perform complementary functions:

- The sensing subsystem assists the robot in approaching and aligning with the target.
- The mechanical subsystem establishes the actual physical connection.

Successful docking requires both components to operate appropriately.

---

## 4. Mechanical Docking Mechanism

### 4.1 Purpose of the Mechanism

The docking mechanism is designed for chained modular mobile robots.

Unlike a system that merely brings two robots into contact, a docking mechanism must establish a physical connection that can maintain the relative configuration of the connected modules.

The paper describes its docking mechanism as compact, reliable and capable of providing stable rigid coupling.

### 4.2 Mechanical Requirements

A docking interface for modular robots generally needs to satisfy the following requirements:

#### A. Connection

The interface must allow two modules to establish a physical connection.

#### B. Alignment Tolerance

The geometry should ideally accommodate small alignment errors during engagement, reducing the precision required from the robot's navigation system.

#### C. Retention

Once the modules engage, the connection must prevent unintended separation.

#### D. Rigidity

The connected modules should maintain a stable relative configuration rather than allowing uncontrolled movement at the connection.

#### E. Compactness

The mechanism should occupy limited space within the robotic module without significantly interfering with locomotion or other onboard components.

The paper explicitly emphasizes compact structure and stable rigid coupling. The remaining properties above describe general engineering requirements for docking interfaces rather than individually verified features of the specific mechanism.

### 4.3 Mechanical Engagement Concept

Conceptually, a docking mechanism can be understood as a sequence of interaction between two mating interfaces.

1. The approaching module moves towards the receiving module.
2. The two interfaces reach the engagement region.
3. Their mating geometries interact.
4. The mechanism establishes a physical connection.
5. The connection maintains the relative configuration of the modules.

The precise geometry, actuator arrangement and locking sequence used by the authors cannot be verified without the full-text mechanical drawings.

---

## 5. Close-Range Docking Algorithm

### 5.1 Why Close-Range Docking is Necessary

Navigation and docking operate at different levels of precision.

During navigation, a robot may only need to reach a region near the target. However, docking requires much more precise positioning because the physical interfaces must interact correctly.

A robot that reaches the vicinity of another module is not necessarily capable of docking successfully.

The close-range docking algorithm is intended to address this final approach problem using infrared sensing.

### 5.2 Infrared Sensor-Based Approach

Infrared sensors are used to assist the docking process when the robots are close to one another.

The sensing information can support relative positioning during the final approach, reducing reliance on broader navigation systems when the docking interfaces are within the close-range sensing region.

The exact infrared sensor placement, number of sensors, sensor model and control equations are not confirmed from the accessible paper abstract.

### 5.3 Conceptual Docking Control Sequence

The overall process can be understood through the following conceptual stages.

#### Stage 1: Approach

The mobile module navigates towards the target module using its locomotion system.

At this stage, the robot attempts to reach the vicinity of the target docking interface.

#### Stage 2: Close-Range Detection

Infrared sensing becomes relevant during the final approach.

The sensor measurements provide information that can be used to guide the robot's movement relative to the target.

#### Stage 3: Alignment

The approaching robot adjusts its movement to improve the relative positioning of its docking interface.

The purpose of this stage is to reduce the positional and orientation errors that could prevent successful engagement.

#### Stage 4: Final Approach

The robot continues moving towards the target while maintaining an appropriate relative alignment.

This stage must be sufficiently controlled to avoid excessive impact or unsuccessful mechanical engagement.

#### Stage 5: Mechanical Engagement

The two interfaces physically interact and establish a connection.

The mechanical interface performs the physical coupling.

#### Stage 6: Coupled Configuration

After successful docking, the two modules form a connected robotic configuration.

The docking mechanism provides the rigid coupling required to maintain the connection.

*This sequence is an engineering interpretation of the overall docking task, not a verified reproduction of the authors' exact algorithmic flow.*

---

## 6. Role of Infrared Sensing in Docking

Infrared sensing is used in the paper's close-range docking approach.

The purpose of close-range sensing is to provide information useful for the final positioning of the robot relative to the docking interface.

### 6.1 Why Infrared Sensors?

Infrared sensors can be useful for short-range robotic applications because they can provide proximity-related information without requiring physical contact.

In a docking application, this can help a robot detect the presence or relative proximity of another module when approaching the docking region.

### 6.2 Potential Benefits

- Enables close-range sensing.
- Can support the final docking approach.
- Provides an alternative to relying exclusively on visual perception during the final engagement stage.
- Can be integrated into relatively compact robotic platforms.

These are general properties and potential benefits of infrared proximity sensing; the paper's exact sensor implementation and measured advantages require full-text verification.

---

## 7. Experimental Validation

The authors conducted experiments using two robotic vehicles to verify the effectiveness of the proposed docking method.

The experiments are important because docking involves both sensing and physical interaction. An algorithm that works theoretically may not necessarily achieve reliable mechanical engagement on a real robotic platform.

The experimental validation addresses the practical implementation of the proposed close-range docking method and the docking mechanism.

### What is Confirmed

- Experiments were conducted using two vehicles.
- The paper reports experimental verification of the effectiveness of its docking method.
- The mechanism was designed for chained modular mobile robots.
- Stable rigid coupling is a stated objective and capability of the docking mechanism.

### What Requires the Full Paper

- Exact docking success rate.
- Number of repeated docking trials.
- Maximum permissible positional error.
- Maximum permissible angular error.
- Docking speed.
- Docking time.
- Infrared sensor configuration.
- Exact controller implementation.
- Detailed experimental setup and measured results.

---

## 8. Key Contributions

### 8.1 Compact Mechanical Docking Mechanism

The authors develop a compact docking mechanism intended for chained modular mobile robots.

### 8.2 Stable Rigid Coupling

The mechanical interface is designed to establish a stable rigid connection between modules.

### 8.3 Infrared-Based Close-Range Docking

An infrared-sensor-based docking method is proposed for self-reconfigurable wheeled robots.

### 8.4 Experimental Verification

The proposed approach is experimentally evaluated using two robotic vehicles.

### 8.5 Integrated Docking Approach

The paper addresses both mechanical connection and close-range alignment, two essential components of successful modular robotic docking.

---

## 9. Limitations and Considerations

The accessible abstract does not provide enough information to quantitatively evaluate the docking mechanism or algorithm.

Several aspects would require further investigation:

- Mechanical locking geometry and its tolerance to misalignment.
- Docking performance under disturbances.
- Sensor noise and sensitivity to environmental conditions.
- Docking performance under different approach angles.
- Mechanical strength of the coupling.
- Repeatability over multiple docking cycles.
- Performance with different module configurations.
- Scalability to larger assemblies.
- Whether the docking mechanism supports both connection and active disconnection.

These are areas for evaluation, not necessarily limitations demonstrated by the authors.

---

## 10. Relevance to T.E.T.R.I.S.

This paper is relevant to T.E.T.R.I.S. because it addresses both the physical connection between modules and the close-range positioning required for successful docking.

The mechanical interface is useful as a reference for thinking about compact docking interfaces capable of rigidly coupling two robotic entities.

The infrared-based docking approach is relevant from a control perspective because it separates the close-range positioning problem from the mechanical engagement problem.

### 10.1 Mechanical Design Inspiration

The paper can be used as a reference when evaluating the requirements of a compact docking interface.

For T.E.T.R.I.S., the interface needs to:

- Allow two entities to connect.
- Establish a sufficiently stable connection.
- Maintain the connected configuration.
- Accommodate practical alignment errors.
- Avoid unnecessary complexity in the mechanical assembly.

The paper's stated emphasis on compactness and rigid coupling makes it relevant to this design process.

### 10.2 Docking Control Inspiration

The infrared-based approach demonstrates the importance of dedicated close-range sensing during the final docking stage.

T.E.T.R.I.S. could similarly separate its docking process into:

1. Coarse navigation towards the target.
2. Target detection at close range.
3. Relative alignment.
4. Controlled final approach.
5. Mechanical engagement.
6. Verification of successful coupling.

This separation would help distinguish navigation failures from mechanical engagement failures.

### 10.3 Mechanical and Control Integration

One of the most important lessons from this paper is that docking is not exclusively a mechanical design problem.

A well-designed interface may still fail to engage if the robot approaches incorrectly, while accurate positioning alone does not guarantee that the mechanical interface can establish a stable connection.

Therefore, mechanical design and docking control should be developed together.

---

## 11. Final Takeaway

The paper presents a compact mechanical docking mechanism for chained modular mobile robots and an infrared-based close-range docking method for guiding robotic modules during docking.

Its main contribution is addressing the physical connection and close-range alignment aspects of modular robotic docking together.

For T.E.T.R.I.S., the paper is primarily useful as a reference for understanding the requirements of a rigid docking interface and the role of dedicated sensing during the final docking approach.

**The key concept is to combine a dependable physical connection with a close-range alignment strategy so that modules can approach, engage and establish a stable coupled configuration.**
