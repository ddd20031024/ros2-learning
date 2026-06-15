import launch
import launch_ros
import os
from ament_index_python.packages import get_package_share_directory

def generate_launch_description():
    #获取默认路径
    urdf_tutorial_path = get_package_share_directory('dddbot_description')
    default_model_path = os.path.join(urdf_tutorial_path,'urdf','first_bot.urdf')
    default_rviz_config_path = os.path.join(urdf_tutorial_path,'config','display_robot_model.rviz')
    #为launch声明参数
    action_declare_arg_mode_path = launch.actions.DeclareLaunchArgument(
        name='model',default_value=str(default_model_path),
        description='URDF的绝对路径'
    )
    
    #通过文件路径,获取内容,并转换成参数值对象,以供传入 robot_state_publisher
    substitutions_command_result = launch.substitutions.Command(['xacro ',
        launch.substitutions.LaunchConfiguration('model')])
    robot_description_value = launch_ros.parameter_descriptions.ParameterValue(
        substitutions_command_result,value_type=str
    )
    action_robot_state_publisher = launch_ros.actions.Node(
        package='robot_state_publisher',
        executable='robot_state_publisher',
        parameters=[{'robot_description':robot_description_value}] #传给节点
    )
    action_joint_state_publisher = launch_ros.actions.Node(
        package='joint_state_publisher',
        executable='joint_state_publisher'
        
    )
    action_rviz_node = launch_ros.actions.Node(
        package='rviz2',
        executable='rviz2',
        arguments=['-d',default_rviz_config_path] #在命令行后面加东西
    )
    return launch.LaunchDescription(
        [
            action_declare_arg_mode_path,
            action_robot_state_publisher,
            action_joint_state_publisher,
            action_rviz_node
        ]
    )