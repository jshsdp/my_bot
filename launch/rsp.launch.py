import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch.substitutions import Command
from launch_ros.actions import Node
from launch_ros.parameter_descriptions import ParameterValue
import xacro


def generate_launch_description():
    use_sim_time = LaunchConfiguration('use_sim_time')
     # Check if we are using ros2_control
    use_ros2_control = LaunchConfiguration('use_ros2_control')

    pkg_path = get_package_share_directory('my_bot')
    xacro_file = os.path.join(pkg_path, 'description', 'robot.urdf.xacro')
    sim_mode = LaunchConfiguration('sim_mode')

    robot_description_config = Command([
    'xacro ', xacro_file,
    ' use_ros2_control:=', use_ros2_control,
    ' sim_mode:=', sim_mode
    ])
    node_robot_state_publisher = Node(
        package='robot_state_publisher',
        executable='robot_state_publisher',
        output='screen',
        parameters=[{
            'robot_description': ParameterValue(robot_description_config, value_type=str),
            'use_sim_time': use_sim_time
        }]
    )

    # Publishes /joint_states so robot_state_publisher can publish TF for continuous joints
    # node_joint_state_publisher_gui = Node(
    #     package='joint_state_publisher_gui',
    #     executable='joint_state_publisher_gui',
    #     output='screen',
    #     parameters=[{'use_sim_time': use_sim_time}]
    # )

    return LaunchDescription([
        DeclareLaunchArgument(
            'use_sim_time',
            default_value='false',
            description='Use sim time if true'
        ),
        DeclareLaunchArgument(
            'use_ros2_control',
            default_value='true',
            description='Use ros2_control if true'
        ),
        DeclareLaunchArgument(
        'sim_mode',
        default_value='false',
        description='Use sim mode if true'
        ),
        #node_joint_state_publisher_gui,
        node_robot_state_publisher
    ])
