import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import (AppendEnvironmentVariable, DeclareLaunchArgument,
                            IncludeLaunchDescription)
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import Command, LaunchConfiguration
from launch_ros.actions import Node
from launch_ros.parameter_descriptions import ParameterValue


def generate_launch_description():
    pkg = get_package_share_directory('swarm_bot')
    ros_gz_sim = get_package_share_directory('ros_gz_sim')
    xacro_file = os.path.join(pkg, 'urdf', 'robot.urdf.xacro')
    world = os.path.join(pkg, 'worlds', 'empty.sdf')

    name = LaunchConfiguration('name')
    x = LaunchConfiguration('x')
    y = LaunchConfiguration('y')

    # Lets Gazebo resolve package://swarm_bot/meshes/...
    set_res = AppendEnvironmentVariable('GZ_SIM_RESOURCE_PATH', os.path.dirname(pkg))

    gz = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(os.path.join(ros_gz_sim, 'launch', 'gz_sim.launch.py')),
        launch_arguments={'gz_args': f'-r {world}'}.items())

    robot_description = ParameterValue(
        Command(['xacro ', xacro_file, ' name:=', name]), value_type=str)

    rsp = Node(
        package='robot_state_publisher', executable='robot_state_publisher',
        namespace=name,
        parameters=[{'robot_description': robot_description,
                     'frame_prefix': [name, '/'],
                     'use_sim_time': True}],
        remappings=[('/tf', '/tf'), ('tf', '/tf'), ('tf_static', '/tf_static')])

    spawn = Node(
        package='ros_gz_sim', executable='create', namespace=name,
        arguments=['-name', name, '-topic', 'robot_description',
                   '-x', x, '-y', y, '-z', '0.07'],
        output='screen')

    bridge = Node(
        package='ros_gz_bridge', executable='parameter_bridge',
        namespace=name,
        arguments=[
            '/clock@rosgraph_msgs/msg/Clock[gz.msgs.Clock',
            ['/', name, '/cmd_vel@geometry_msgs/msg/Twist]gz.msgs.Twist'],
            ['/', name, '/front_wheel_cmd@std_msgs/msg/Float64]gz.msgs.Double'],
            ['/', name, '/odom@nav_msgs/msg/Odometry[gz.msgs.Odometry'],
            ['/', name, '/tf@tf2_msgs/msg/TFMessage[gz.msgs.Pose_V'],
            ['/', name, '/joint_states@sensor_msgs/msg/JointState[gz.msgs.Model'],
        ],
        remappings=[(['/', name, '/tf'], '/tf')],
        parameters=[{'use_sim_time': True}],
        output='screen')

    return LaunchDescription([
        DeclareLaunchArgument('name', default_value='bot1'),
        DeclareLaunchArgument('x', default_value='0.0'),
        DeclareLaunchArgument('y', default_value='0.0'),
        set_res, gz, rsp, spawn, bridge,
    ])
