#include "rclcpp/rclcpp.hpp"
#include "std_msgs/msg/string.hpp"

class listenSubscriber : public rclcpp::Node
{
    public:
    listenSubscriber () : Node("message_so_good")
    {
        subscription_ = this->create_subscription<std_msgs::msg::String>("true_message", 10, 
        std::bind(&listenSubscriber::message_callback, this, std::placeholders::_1));
    }
    private:
    void message_callback(const std_msgs::msg::String::SharedPtr msg) const
    {
        RCLCPP_INFO(this->get_logger(), "The massage so good, even devil MAY cry: %s", msg->data.c_str());
    }
    rclcpp::Subscription<std_msgs::msg::String>::SharedPtr subscription_;
};