#include "rclcpp/rclcpp.hpp"
#include "std_msgs/msg/string.hpp"

#include <fstream>

using namespace std::chrono_literals;

class messageMonitor : public rclcpp::Node
{
    public:
    messageMonitor() : Node("i_c_u")
    {
        file_.open(log_path, std::ios::app);//打开日志文件
        topic_name_ = this->declare_parameter<std::string>("topic_name", "true_message");//用于在launch中传入订阅话题
        moni_sub_ = this->create_subscription<std_msgs::msg::String>(topic_name_, 10, std::bind(&messageMonitor::monitoring, this, std::placeholders::_1));//订阅
    }
    private:
    void monitoring(const std_msgs::msg::String::SharedPtr msg)
    {
        if(!file_.is_open())//检测文件是否能正常打开
        {
            RCLCPP_ERROR(this->get_logger(), "Path didn't found!");
        }
        else
        {
            file_ << msg->data << "\n";//写入
            file_.flush();
        }
    }
    rclcpp::Subscription<std_msgs::msg::String>::SharedPtr moni_sub_;
    const std::string log_path = "logs/monitor_log.txt";
    std::ofstream file_;
    std::string topic_name_;
};

int main(int argc, char ** argv)
{
    rclcpp::init(argc, argv);

    RCLCPP_INFO(rclcpp::get_logger("monitor"), "[monitor]: So here we are");//开启日志

    rclcpp::spin(std::make_shared<messageMonitor>());

    RCLCPP_INFO(rclcpp::get_logger("monitor"), "[monitor]: Yo buddy, still alive?");//结束日志

    rclcpp::shutdown(); 
    return 0;
}