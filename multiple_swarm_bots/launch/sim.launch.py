"""Start Gazebo and spawn any number of robots.

    ros2 launch swarm_bot sim.launch.py bots:=5

Robots are called bot1, bot2, ... and are placed on a grid: bot1 at (0, 0), the next
ones in front of it along +x, and a new row (to the left, +y) after every `per_row` robots.
"""
import os

import xacro
from ament_index_python.packages import get_package_prefix, get_package_share_directory
from launch import LaunchDescription
from launch.actions import (AppendEnvironmentVariable, DeclareLaunchArgument,
                            IncludeLaunchDescription, OpaqueFunction)
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node

SPAWN_Z = 0.07        # a little above the ground, so the wheels do not start inside it
MIN_SPACING = 0.25    # closer than this and the robots would overlap or touch


def bridge_args(name):
    """Topics of one robot that go between ROS and Gazebo ( ] = to Gazebo, [ = to ROS )."""
    return [
        f'/{name}/drive_cmd@geometry_msgs/msg/Twist]gz.msgs.Twist',
        f'/{name}/front_wheel_target@std_msgs/msg/Float64]gz.msgs.Double',
        f'/{name}/tilt_target@std_msgs/msg/Float64]gz.msgs.Double',
        f'/{name}/latch_target@std_msgs/msg/Float64]gz.msgs.Double',
        f'/{name}/ground_truth@nav_msgs/msg/Odometry[gz.msgs.Odometry',
        f'/{name}/odom@nav_msgs/msg/Odometry[gz.msgs.Odometry',
        f'/{name}/tf@tf2_msgs/msg/TFMessage[gz.msgs.Pose_V',
        f'/{name}/joint_states@sensor_msgs/msg/JointState[gz.msgs.Model',
    ]


def setup(context):
    def arg(name, kind):
        text = LaunchConfiguration(name).perform(context)
        try:
            return kind(text)
        except ValueError:
            raise RuntimeError(f'{name}:={text} is not a valid number') from None

    count, per_row, spacing = arg('bots', int), arg('per_row', int), arg('spacing', float)
    if count < 1 or per_row < 1:
        raise RuntimeError('bots and per_row must be 1 or more')
    if spacing < MIN_SPACING:
        raise RuntimeError(f'spacing must be at least {MIN_SPACING} m')
    gui = LaunchConfiguration('gui').perform(context).lower() in ('true', '1', 'yes')

    pkg = get_package_share_directory('swarm_bot')
    xacro_file = os.path.join(pkg, 'urdf', 'robot.urdf.xacro')
    world = os.path.join(pkg, 'worlds', 'empty.sdf')
    names = [f'bot{i + 1}' for i in range(count)]

    actions = [IncludeLaunchDescription(
        PythonLaunchDescriptionSource(os.path.join(
            get_package_share_directory('ros_gz_sim'), 'launch', 'gz_sim.launch.py')),
        launch_arguments={'gz_args': f'-r {"" if gui else "-s "}{world}',
                          'on_exit_shutdown': 'true'}.items())]

    for i, name in enumerate(names):
        description = xacro.process_file(xacro_file, mappings={'name': name}).toxml()
        actions += [
            Node(package='robot_state_publisher', executable='robot_state_publisher',
                 namespace=name,
                 parameters=[{'robot_description': description,
                              'frame_prefix': f'{name}/',
                              'use_sim_time': True}],
                 remappings=[('/tf', '/tf'), ('tf', '/tf'), ('tf_static', '/tf_static')]),
            Node(package='ros_gz_sim', executable='create', namespace=name,
                 arguments=['-name', name, '-topic', 'robot_description',
                            '-x', str((i % per_row) * spacing),
                            '-y', str((i // per_row) * spacing),
                            '-z', str(SPAWN_Z)],
                 output='screen'),
        ]

    # One bridge for all robots: much lighter than one process per robot.
    actions.append(Node(
        package='ros_gz_bridge', executable='parameter_bridge', name='bridge',
        arguments=['/clock@rosgraph_msgs/msg/Clock[gz.msgs.Clock',
                   '/swarm/dock_cmd@std_msgs/msg/String]gz.msgs.StringMsg',
                   '/swarm/docks@std_msgs/msg/String[gz.msgs.StringMsg']
        + [a for name in names for a in bridge_args(name)],
        remappings=[(f'/{name}/tf', '/tf') for name in names],
        parameters=[{'use_sim_time': True}]))
    actions.append(Node(
        package='swarm_bot', executable='dock_manager.py', output='screen',
        parameters=[{'robots': names}]))
    return actions


def generate_launch_description():
    pkg = get_package_share_directory('swarm_bot')
    return LaunchDescription([
        DeclareLaunchArgument('bots', default_value='2', description='how many robots to spawn'),
        DeclareLaunchArgument('per_row', default_value='5', description='robots per row'),
        DeclareLaunchArgument('spacing', default_value='0.6',
                              description='distance between robots, metres'),
        DeclareLaunchArgument('gui', default_value='true',
                              description='false = run without the Gazebo window'),
        # Lets Gazebo resolve package://swarm_bot/meshes/...
        AppendEnvironmentVariable('GZ_SIM_RESOURCE_PATH', os.path.dirname(pkg)),
        # Lets Gazebo find the SwarmDock plugin
        AppendEnvironmentVariable('GZ_SIM_SYSTEM_PLUGIN_PATH',
                                  os.path.join(get_package_prefix('swarm_bot'), 'lib', 'swarm_bot')),
        OpaqueFunction(function=setup),
    ])
