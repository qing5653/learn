import launch
import launch_ros
from launch.launch_description_sources import PythonLaunchDescriptionSource
from ament_index_python.packages import get_package_share_directory
import os

def generate_launch_description():
    fastlio_share = get_package_share_directory('fast_lio')
    mapping_launch = os.path.join(fastlio_share, 'launch', 'mapping.launch.py')
    config_file = os.path.join(
        get_package_share_directory('fast_lio2'),  # 根据包名
        'config',
        'mid360.yaml'
    )
    mapping_launch_include = launch.actions.IncludeLaunchDescription(
        PythonLaunchDescriptionSource(mapping_launch),
        launch_arguments={
            'use_sim_time': 'true',            # 打开仿真时间（为了播放 rosbag）
            'config_file': config_file,        # 替换成要用的 LiDAR 配置文件
            'rviz': 'true'                     # 是否启动 RViz
        }.items()
    )

    action_bagname_param = launch.actions.DeclareLaunchArgument(
        'bag_name',
        default_value='07-05-10-37',
    )
    action_delay_display = launch_ros.actions.Node(
        package='fast_lio2',
        executable='start_node',
        output='log',
        parameters=[{'bag_name': launch.substitutions.LaunchConfiguration('bag_name')}],
    )
    launch_description = launch.LaunchDescription([
        mapping_launch_include,
        action_bagname_param,
        action_delay_display
    ])
    return launch_description
