from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description()
    tk = Node(
        package = "demo_nodes_cpp",
        executable = "talker",
        name = "tk",
        exec_name = "talker",
    )
    return LaunchDescription([tk])

    ls = Node(
        package = "demo_nodes_cpp",
        executable = "listener",
        name = "ls",
        exec_name = "listener",
    )
    return LaunchDescription([ls])

    cmd_tk = ExecuteProcess(
        cmd = ["ros2", "run", "demo_nodes_cpp", "talker"],
        output = "both",
        name = "cmd_tk",
    )

    cmd_ls = ExecuteProcess(
        cmd = ["ros2", "run", "demo_nodes_cpp", "listener"],
        output = "both",
        name = "cmd_ls",
    )
    return LaunchDescription([tk, ls, cmd_tk, cmd_ls])