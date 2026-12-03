
from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    talker = Node(
        package='mypkg',
        executable='talker',
        output='screen'
    )

    listener = Node(
        package='mypkg',
        executable='listener',
        output='screen'
    )

    return LaunchDescription([talker, listener])
