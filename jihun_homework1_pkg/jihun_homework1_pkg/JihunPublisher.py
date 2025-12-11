import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class JihunPublisher(Node):
    def __init__(self):
        super().__init__('JihunPublisher')
        self.publisher_ = self.create_publisher(String, 'JihunTopic', 10)
        self.timer = self.create_timer(1.0, self.timer_callback)
        self.count = 0

    def timer_callback(self):
        text = f"jihun string: {self.count}, int:{self.count}, float:{self.count * 1.1}"
        msg = String()
        msg.data = text
        self.publisher_.publish(msg)
        self.get_logger().info(f"Publishing: {msg.data}")
        self.count += 1

def main(args=None):
    rclpy.init(args=args)
    node = JihunPublisher()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
