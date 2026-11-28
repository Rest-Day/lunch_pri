#include "rclcpp/rclcpp.hpp"
#include "std_msgs/msg/string.hpp"

#include <fstream>
#include <chrono> 

using namespace std::chrono_literals;

class messageMonitor : public rclcpp::Node
{
    public:
    messageMonitor() : Node("i_c_u")
    {
        file_.open(log_path, std::ios::app);
        topic_name_ = this->declare_parameter<std::string>("topic_name", "true_message");
        moni_sub_ = this->create_subscription<std_msgs::msg::String>(topic_name_, 10, std::bind(&messageMonitor::monitoring, this, std::placeholders::_1));
        clock_ = this->create_wall_timer(15000ms, std::bind(&messageMonitor::stop, this));
    }
    private:
    void stop()
    {
        rclcpp::shutdown();
    }
    void monitoring(const std_msgs::msg::String::SharedPtr msg)
    {
        if(!file_.is_open())
        {
            RCLCPP_ERROR(this->get_logger(), "Path didn't found!");
        }
        else
        {
            file_ << msg->data << "\n";
            file_.flush();
        }
    }
    rclcpp::Subscription<std_msgs::msg::String>::SharedPtr moni_sub_;
    const std::string log_path = "logs/monitor_log.txt";
    std::ofstream file_;
    std::string topic_name_;
    rclcpp::TimerBase::SharedPtr clock_;
};

int main(int argc, char ** argv)
{
    rclcpp::init(argc, argv);

    RCLCPP_INFO(rclcpp::get_logger("monitor"), "[monitor]: Do not go gentle into that good night");

    rclcpp::spin(std::make_shared<messageMonitor>());

    RCLCPP_INFO(rclcpp::get_logger("monitor"), "[monitor]: Rage! Rage against the dying of the light!");

    rclcpp::shutdown(); 
    return 0;
}