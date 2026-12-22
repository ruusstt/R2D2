import rclpy
from rclpy.node import Node
from nav_msgs.msg import Odometry
import random

class odom_noise(Node):
    def __init__(self):
        super().__init__('Odomnoise')

        self.pub = self.create_publisher(Odometry, '/odom_noisy', 10)
        self.sub = self.create_subscription(Odometry,'/odom', self.odomnoise_cb, 10 )


    def odomnoise_cb(self, msg):
        
        X = msg.twist.twist.linear.x
        Z = msg.twist.twist.angular.z

        X += random.gauss(0, 0.04)
        Z += random.gauss(0, 0.03)

        msg.twist.twist.linear.x = X
        msg.twist.twist.angular.z = Z

        self.pub.publish(msg)
        
        
def main():
    rclpy.init()
    node = odom_noise()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()
             
                          








