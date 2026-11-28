from ament_index_python.packages import get_package_share_directory

from launch import LaunchDescription
from launch_ros.actions import Node
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration


import os

def generate_launch_description():

    dec_topic=DeclareLaunchArgument(
        "topic" ,
        default_value="chatter",
        description="talker/listener topic_name"
    )
    dec_node_tk=DeclareLaunchArgument(
        "talker_name",
        default_value="talker",
        description="talker talk_node_name"
    )

    tk = Node(
            package = "demo_nodes_cpp",
            executable = "talker",
            name = LaunchConfiguration("talker_name"),
            remappings=[("true_message", LaunchConfiguration("topic"))],
            output = "both"
        )
    
    ls = Node(
            package = "demo_nodes_cpp",
            executable = "listener",
            name = "ls",
            remappings=[("true_message", LaunchConfiguration("topic"))],
            output = "both"
        )

    mon = Node(
            package="demo_monitor",
            executable="monitor",
            name="monitor",
            parameters=[{"topic_name": LaunchConfiguration("topic")}],
            output="both"
        )

    return LaunchDescription([dec_node_tk, dec_topic, tk, ls, mon])