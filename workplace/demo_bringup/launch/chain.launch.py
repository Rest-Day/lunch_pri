from ament_index_python.packages import get_package_share_directory
#节点包
from launch_ros.actions import Node
#映射包
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
#进阶任务中的判断包
from launch.conditions import IfCondition, UnlessCondition
#检测节点关闭
from launch.event_handlers import OnProcessExit
from launch.actions import RegisterEventHandler, LogInfo
#节点关闭的下属实现
import signal
from launch.actions import EmitEvent
from launch.events import matches_action, Shutdown
from launch.events.process import SignalProcess
#名称空间
from launch.actions import GroupAction
from launch_ros.actions import PushRosNamespace
#计时器
from launch.actions import TimerAction
#拉起
from launch import LaunchDescription

def generate_launch_description():

    dec_uselog = DeclareLaunchArgument(#用于映射进阶任务中的是/否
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
                parameters=[{"topic_name": "/demo/true_message"}],#在这里改变monitor订阅的话题
                condition=IfCondition(use_logger),#启动条件为true
                output="both"
            )

    demo = GroupAction(#名称空间
        actions=[
            PushRosNamespace("demo"),
            tk,
            ls
        ]
    )

    event_tkdown = RegisterEventHandler(#tk自动结束，结束ls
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

    event_lsdown = RegisterEventHandler(#ls结束
        event_handler=OnProcessExit(
            target_action=ls,
            on_exit=[TimerAction(
                period=3.0,#3秒后唤起mon
                actions=[LogInfo(msg="monitoer on!"),
                         mon,
                         TimerAction(
                             period=15.0,#15秒后关闭
                             actions=[EmitEvent(
                                 event=SignalProcess(
                                     signal_number=signal.SIGINT,
                                     process_matcher=matches_action(mon)
                                 )
                             )]
                         )
                         ],
                         condition=IfCondition(use_logger)#执行条件为true，加这一条是为了防止状态为false
            )
             ]
        )
    )

    event_logf = RegisterEventHandler(#状态为false的保险措施，直接关掉整个进程
        event_handler=OnProcessExit(
            target_action=ls,
            on_exit=[LogInfo(msg="logger false!", condition=UnlessCondition(use_logger)),
                     EmitEvent(event=Shutdown(), condition=UnlessCondition(use_logger))
                    ]
        )
    )

    event_mondown = RegisterEventHandler(#mon自动关闭后在做什么……
            event_handler=OnProcessExit(
                target_action=mon,
                on_exit=[LogInfo(msg="monitor Died!"),
                         EmitEvent(event=Shutdown())]
            )
        )

    return LaunchDescription([dec_uselog, event_tkdown, event_lsdown, event_logf, event_mondown, demo])