import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class JihunSubscriber(Node):
    def __init__(self):
        super().__init__('JihunSubscriber')
        self.subscription = self.create_subscription(
            String,
            'JihunTopic',
            self.sub_callback,
            10)

    def sub_callback(self, msg):
        self.get_logger().info(f"I heard: {msg.data}")

def main(args=None):
    rclpy.init(args=args)
    node = JihunSubscriber()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
