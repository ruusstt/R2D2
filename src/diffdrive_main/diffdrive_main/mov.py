import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist



class move(Node):
    def __init__(self):
        super().__init__('path')
        self.timer = self.create_timer(0.1, self.custom_path )
        self.pub = self.create_publisher(Twist, '/cmd_vel', 10)

    def custom_path(self):
        msg = Twist()
        msg.linear.x = 0.20
        msg.angular.z = 0.50

        self.pub.publish(msg)

def main():
    rclpy.init()
    node = move()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()    
        
