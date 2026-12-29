// Gazebo world plugin that docks robots on demand.
//
// Gazebo's own DetachableJoint plugin needs every pair fixed in advance and welds each pair at
// start-up. This one creates and removes the welds while the simulation runs, for any two robots.
//
//   /swarm/dock_cmd  (in)   "attach bot1 bot2"  weld bot1's front wheel to bot2's cube
//                           "detach bot1 bot2"  release it
//   /swarm/docks     (out)  the welds that exist now, e.g. "bot1>bot2 bot2>bot3", 10 times a second
//
// It also moves the latch. On the real robot one motor turns a crank, four rods push four sliders,
// and each slider swings a slotted horn around a fixed shaft. The physics engine cannot simulate
// such closed linkages, so MoveLatches() works out every slider and horn from the motor angle.
//
// The physics engine (DART) only accepts welds that form a tree. That holds here because every
// robot has one front wheel and one back face, and a weld that would close a ring is refused.

#include <algorithm>
#include <chrono>
#include <cmath>
#include <map>
#include <mutex>
#include <sstream>
#include <string>
#include <utility>
#include <vector>

#include <gz/msgs/stringmsg.pb.h>
#include <gz/common/Console.hh>
#include <gz/plugin/Register.hh>
#include <gz/sim/EntityComponentManager.hh>
#include <gz/sim/Link.hh>
#include <gz/sim/Model.hh>
#include <gz/sim/System.hh>
#include <gz/sim/components/DetachableJoint.hh>
#include <gz/sim/components/Joint.hh>
#include <gz/sim/components/JointPosition.hh>
#include <gz/sim/components/JointPositionReset.hh>
#include <gz/sim/components/Model.hh>
#include <gz/sim/components/Name.hh>
#include <gz/sim/components/ParentEntity.hh>
#include <gz/transport/Node.hh>

namespace swarm_bot
{
using namespace gz::sim;

// Latch linkage, from mechanism_designer_v2.m (mm, rad)
constexpr double kCrank = 11.0;                       // crank radius
constexpr double kRod = 22.0;                         // connecting rod length
constexpr double kHornOpen = -60.0 * M_PI / 180;      // horn angle when open
constexpr double kHornLock = 25.0 * M_PI / 180;       // horn angle when locked
constexpr double kSliderStep = 1e-5;                  // m, smallest move worth making
constexpr double kHornStep = 1e-3;                    // rad

/// Slider distance from the wheel centre. Crank angle 0 = locked, 90 deg = open.
double SliderPos(double _crank)
{
  return kCrank * std::cos(_crank) + std::sqrt(kRod * kRod - std::pow(kCrank * std::sin(_crank), 2));
}

/// Joint targets for a latch motor angle (0 = open, 90 deg = locked):
/// slider travel in metres and horn swing in radians, both 0 when open.
std::pair<double, double> LatchPose(double _motor)
{
  const double in = SliderPos(M_PI / 2), out = SliderPos(0);
  const double height = (out - in) / (std::tan(-kHornOpen) + std::tan(kHornLock));
  const double shaft = out - height * std::tan(kHornLock);
  const double slider = SliderPos(M_PI / 2 - std::clamp(_motor, 0.0, M_PI / 2));
  return {(slider - in) / 1000, std::atan2(slider - shaft, height) - kHornOpen};
}

class SwarmDock : public System, public ISystemConfigure, public ISystemPreUpdate,
                  public ISystemPostUpdate
{
  public: void Configure(const Entity &, const std::shared_ptr<const sdf::Element> &,
                         EntityComponentManager &, EventManager &) override
  {
    this->node.Subscribe("/swarm/dock_cmd", &SwarmDock::OnCommand, this);
    this->pub = this->node.Advertise<gz::msgs::StringMsg>("/swarm/docks");
  }

  public: void PreUpdate(const UpdateInfo &_info, EntityComponentManager &_ecm) override
  {
    if (!_info.paused)
      this->MoveLatches(_ecm);

    std::vector<std::string> todo;
    {
      std::lock_guard<std::mutex> lock(this->mutex);
      todo.swap(this->commands);
    }
    for (const auto &command : todo)
    {
      std::string action, carrier, carried;
      std::istringstream(command) >> action >> carrier >> carried;
      if (action == "attach")
        this->Attach(carrier, carried, _ecm);
      else if (action == "detach")
        this->Detach(carrier, carried, _ecm);
      else
        gzwarn << "SwarmDock: unknown command [" << command << "]\n";
    }

    const auto now = std::chrono::steady_clock::now();
    if (!todo.empty() || now - this->lastPublish > std::chrono::milliseconds(100))
    {
      this->lastPublish = now;
      gz::msgs::StringMsg msg;
      for (const auto &[carrier, dock] : this->docks)
        msg.set_data(msg.data() + (msg.data().empty() ? "" : " ") + carrier + ">" + dock.carried);
      this->pub.Publish(msg);
    }
  }

  /// Notes the latch joints of robots that have just been spawned.
  public: void PostUpdate(const UpdateInfo &, const EntityComponentManager &_ecm) override
  {
    _ecm.EachNew<components::Joint, components::Name, components::ParentEntity>(
        [&](const Entity &_joint, const components::Joint *, const components::Name *_name,
            const components::ParentEntity *_model)
        {
          if (_name->Data() == "latch_motor_joint")
            this->latches[_model->Data()].motor = _joint;
          else if (_name->Data().rfind("slider_", 0) == 0)
            this->latches[_model->Data()].sliders.push_back(_joint);
          else if (_name->Data().rfind("horn_", 0) == 0)
            this->latches[_model->Data()].horns.push_back(_joint);
          return true;
        });
  }

  /// The sliders and horns are placed directly, not motorised: a motor for each of these 8 joints
  /// would slow the simulation down a lot. High joint damping keeps them still in between.
  private: void MoveLatches(EntityComponentManager &_ecm)
  {
    const auto follow = [&](Entity _joint, double _target, double _step)
    {
      const auto position = _ecm.Component<components::JointPosition>(_joint);
      if (position && !position->Data().empty() && std::abs(_target - position->Data()[0]) > _step)
        _ecm.SetComponentData<components::JointPositionReset>(_joint, {_target});
    };
    for (const auto &[model, latch] : this->latches)
    {
      const auto motor = _ecm.Component<components::JointPosition>(latch.motor);
      if (!motor || motor->Data().empty())
        continue;
      const auto [travel, swing] = LatchPose(motor->Data()[0]);
      for (const Entity slider : latch.sliders)
        follow(slider, travel, kSliderStep);
      for (const Entity horn : latch.horns)
        follow(horn, swing, kHornStep);
    }
  }

  private: void OnCommand(const gz::msgs::StringMsg &_msg)
  {
    std::lock_guard<std::mutex> lock(this->mutex);
    this->commands.push_back(_msg.data());
  }

  private: static Entity FindLink(const std::string &_robot, const std::string &_link,
                                  EntityComponentManager &_ecm)
  {
    const Entity model = _ecm.EntityByComponents(components::Model(), components::Name(_robot));
    return model == kNullEntity ? kNullEntity : Model(model).LinkByName(_ecm, _link);
  }

  private: void Attach(const std::string &_carrier, const std::string &_carried,
                       EntityComponentManager &_ecm)
  {
    if (this->docks.count(_carrier))
    {
      gzwarn << "SwarmDock: the front of " << _carrier << " is already docked\n";
      return;
    }
    for (const auto &[carrier, dock] : this->docks)
    {
      if (dock.carried == _carried)
      {
        gzwarn << "SwarmDock: the back of " << _carried << " is already docked\n";
        return;
      }
    }
    // Follow the chain in front of the carried robot: it must not lead back to the carrier.
    for (std::string robot = _carried;;)
    {
      if (robot == _carrier)
      {
        gzwarn << "SwarmDock: refusing a closed ring of robots\n";
        return;
      }
      const auto next = this->docks.find(robot);
      if (next == this->docks.end())
        break;
      robot = next->second.carried;
    }

    const Entity wheel = FindLink(_carrier, "front_wheel", _ecm);
    const Entity cube = FindLink(_carried, "base_link", _ecm);
    if (wheel == kNullEntity || cube == kNullEntity)
    {
      gzwarn << "SwarmDock: cannot find " << _carrier << " or " << _carried << "\n";
      return;
    }
    const Entity joint = _ecm.CreateEntity();
    _ecm.CreateComponent(joint, components::DetachableJoint({wheel, cube, "fixed"}));
    this->docks[_carrier] = {_carried, joint};
    gzmsg << "SwarmDock: attached " << _carrier << " to " << _carried << "\n";
  }

  private: void Detach(const std::string &_carrier, const std::string &_carried,
                       EntityComponentManager &_ecm)
  {
    const auto dock = this->docks.find(_carrier);
    if (dock == this->docks.end() || dock->second.carried != _carried)
      return;
    _ecm.RequestRemoveEntity(dock->second.joint);
    this->docks.erase(dock);
    gzmsg << "SwarmDock: released " << _carrier << " from " << _carried << "\n";
  }

  private: struct Latch { Entity motor{kNullEntity}; std::vector<Entity> sliders, horns; };
  /// Latch joints by robot model.
  private: std::map<Entity, Latch> latches;

  private: struct Dock { std::string carried; Entity joint; };
  /// Welds by the robot whose front wheel holds them.
  private: std::map<std::string, Dock> docks;

  private: gz::transport::Node node;
  private: gz::transport::Node::Publisher pub;
  private: std::mutex mutex;
  private: std::vector<std::string> commands;
  private: std::chrono::steady_clock::time_point lastPublish{};
};
}  // namespace swarm_bot

GZ_ADD_PLUGIN(swarm_bot::SwarmDock, gz::sim::System,
              swarm_bot::SwarmDock::ISystemConfigure,
              swarm_bot::SwarmDock::ISystemPreUpdate,
              swarm_bot::SwarmDock::ISystemPostUpdate)
