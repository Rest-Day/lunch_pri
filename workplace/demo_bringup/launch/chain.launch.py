from ament_index_python.packages import get_package_share_directory

from launch_ros.actions import Node

from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration

from launch.conditions import IfCondition, UnlessCondition

from launch.event_handlers import OnProcessExit
from launch.actions import RegisterEventHandler, LogInfo

import signal
from launch.actions import EmitEvent
from launch.events import matches_action, Shutdown
from launch.events.process import SignalProcess

from launch.actions import GroupAction
from launch_ros.actions import PushRosNamespace

from launch.actions import TimerAction

from launch import LaunchDescription

def generate_launch_description():

    dec_uselog = DeclareLaunchArgument(
        "use_logger",
        default_value="true",
        description="falSe=monitor off"
    )

    use_logger = LaunchConfiguration("use_logger")
    
    tk = Node(
                package = "demo_nodes_cpp",
                executable = "talker",
                name = "ten_letter_talk",
                output = "both"
            )
        
    ls = Node(
                package = "demo_nodes_cpp",
                executable = "listener",
                name = "message_so_good",
                output = "both"
            )
    
    mon = Node(
                package="demo_monitor",
                executable="monitor",
                name="monitor",
                parameters=[{"topic_name": "/demo/true_message"}],
                condition=IfCondition(use_logger),
                output="both"
            )

    demo = GroupAction(
        actions=[
            PushRosNamespace("demo"),
            tk,
            ls
        ]
    )

    event_tkdown = RegisterEventHandler(
        event_handler=OnProcessExit(
            target_action=tk,
            on_exit=[LogInfo(msg="talker Died!"),
                     EmitEvent(event=SignalProcess(
                        signal_number=signal.SIGINT,
                        process_matcher=matches_action(ls)
                         )
                     )
             ]
        )
    )

    event_lsdown = RegisterEventHandler(
        event_handler=OnProcessExit(
            target_action=ls,
            on_exit=[TimerAction(
                period=3.0,
                actions=[LogInfo(msg="monitoer on!"),
                         mon,
                         TimerAction(
                             period=15.0,
                             actions=[EmitEvent(
                                 event=SignalProcess(
                                     signal_number=signal.SIGINT,
                                     process_matcher=matches_action(mon)
                                 )
                             )]
                         )
                         ],
                         condition=IfCondition(use_logger)
            )
             ]
        )
    )

    event_logf = RegisterEventHandler(
        event_handler=OnProcessExit(
            target_action=ls,
            on_exit=[LogInfo(msg="logger false!", condition=UnlessCondition(use_logger)),
                     EmitEvent(event=Shutdown(), condition=UnlessCondition(use_logger))
                    ]
        )
    )

    event_mondown = RegisterEventHandler(
            event_handler=OnProcessExit(
                target_action=mon,
                on_exit=[LogInfo(msg="monitor Died!"),
                         EmitEvent(event=Shutdown())]
            )
        )

    return LaunchDescription([dec_uselog, event_tkdown, event_lsdown, event_logf, event_mondown, demo])