from ament_index_python.packages import get_package_share_directory

from launch_ros.actions import Node

from launch.event_handlers import OnProcessExit
from launch.actions import RegisterEventHandler, LogInfo

import signal
from launch.actions import EmitEvent
from launch.events import matches_action, Shutdown
from launch.events.process import SignalProcess

from launch.substitutions import LaunchConfiguration

def generate_launch_description():
    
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
                parameters=[{"topic_name": "true_message"}],
                output="both"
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
            on_exit=[LogInfo(msg="monitor On!"),
                     EmitEvent(event=SignalProcess(
                        signal_number=signal.SIGINT,
                        process_matcher=matches_action(mon)
                         )
                     )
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

    return LaunchConfiguration([event_tkdown, event_lsdown, event_mondown, ls, tk])