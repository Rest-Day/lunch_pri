#include "rclcpp/rclcpp.hpp"
#include "std_msgs/msg/string.hpp"

class listenSubscriber : public rclcpp::Node//订阅话题的节点
{
    public:
    listenSubscriber () : Node("message_so_good")//节点名
    {
        subscription_ = this->create_subscription<std_msgs::msg::String>("true_message", 10, 
        std::bind(&listenSubscriber::message_callback, this, std::placeholders::_1));//声明调用的订阅函数和订阅的话题名
    }
    private:
    void message_callback(const std_msgs::msg::String::SharedPtr msg) const//订阅话题
    {
        RCLCPP_INFO(this->get_logger(), "The massage so good, even DEVIL MAY CRY: %s", msg->data.c_str());//打印日志
    }
    rclcpp::Subscription<std_msgs::msg::String>::SharedPtr subscription_;
};

int main(int argc, char ** argv)
{
    rclcpp::init(argc, argv);
    rclcpp::spin(std::make_shared<listenSubscriber>());
    rclcpp::shutdown;
    return 0;
}