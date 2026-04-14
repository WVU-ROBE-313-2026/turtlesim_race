import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist

class TurtleRacer(Node):
    def __init__(self):
        super().__init__('racer_node')
        
        # TODO: Change 'turtle_X' to your assigned turtle number!
        topic_name = '/turtle_X/cmd_vel'
        
        self.publisher_ = self.create_publisher(Twist, topic_name, 10)
        self.timer = self.create_timer(0.5, self.timer_callback)
        self.get_logger().info(f'Racer ready! Publishing to {topic_name}')

    def timer_callback(self):
        msg = Twist()
        
        # TODO: Modify these values to drive your turtle!
        # linear.x moves forward/backward. angular.z turns left/right.
        msg.linear.x = 1.0   
        msg.angular.z = 0.0  
        
        self.publisher_.publish(msg)

def main(args=None):
    rclpy.init(args=args)
    node = TurtleRacer()
    
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
        
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
    
