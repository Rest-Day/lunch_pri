#include "rclcpp/rclcpp.hpp"
#include "std_msgs/msg/string.hpp"
#include <chrono> 

using namespace std::chrono_literals;

class talkPublisher : public rclcpp::Node//用于发布消息的节点
{
    public:
    talkPublisher() : Node("ten_letter_talk")//节点名
    {
        count = 0;
        publisher_ = this->create_publisher<std_msgs::msg::String>("true_message", 10);//初始化发布器，声明话题名
        timer_ = this->create_wall_timer(500ms, std::bind(&talkPublisher::auto_timer, this));//定时发布
    }
    private:
    void auto_timer()//自动发布话题
    {
        auto message = std_msgs::msg::String();//话题类型是msgs的String
        message.data = "This is message no." + std::to_string(count++);//发送的消息，附带当前消息编号
        RCLCPP_INFO(this->get_logger(), "message send");//播报信息
        publisher_->publish(message);//发布
        if(count >= 10)//检测，发十条退休
        {
            RCLCPP_INFO(this->get_logger(), "Mission accomplished");//退休信息
            timer_->cancel();
            rclcpp::shutdown();
        }
    }
    rclcpp::Publisher<std_msgs::msg::String>::SharedPtr publisher_;
    rclcpp::TimerBase::SharedPtr timer_;
    size_t count;
};

int main(int argc, char ** argv)
{
    rclcpp::init(argc, argv);
    rclcpp::spin(std::make_shared<talkPublisher>());
    rclcpp::shutdown;
    return 0;
}
