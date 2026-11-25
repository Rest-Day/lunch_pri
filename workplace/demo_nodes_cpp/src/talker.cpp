#include "rclcpp/rclcpp.hpp"
#include "std_msgs/msg/string.hpp"
#include <chrono> 

using namespace std::chrono_literals;

class talkPublisher : public rclcpp::Node
{
    public:
    talkPublisher() : Node("ten_letter_talk")
    {
        count = 0;
        publisher_ = this->create_publisher<std_msgs::msg::String>("true_message", 10);
        timer_ = this->create_wall_timer(500ms, std::bind(&talkPublisher::auto_timer, this));
    }
    private:
    void auto_timer()
    {
        auto message = std_msgs::msg::String();
        message.data = "This is message no." + std::to_string(count++);
        RCLCPP_INFO(this->get_logger(), "message send");
        publisher_->publish(message);
    }
    rclcpp::Publisher<std_msgs::msg::String>::SharedPtr publisher_;
    rclcpp::TimerBase::SharedPtr timer_;
    size_t count;
};
