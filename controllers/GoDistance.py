import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
from sensor_msgs.msg import LaserScan
from nav_msgs.msg import Odometry
import time

class RobotController(Node):
    def __init__(self):  #This is the constructor for python
        super().__init__('robot_controller')
        self.x = 0.0
        self.y = 0.0
        self.v = 0.0       
        self.w = 0.0
        self.ranges = 0

        self.x0 = None

        self.kp = 0.5
        self.maxV = 1

        self.pub = self.create_publisher(Twist, '/cmd_vel', 10)
        self.create_subscription(Odometry, '/odom', self.odomStuff, 10)
        self.create_subscription(LaserScan, '/scan', self.lidarStuff,10)

    def odomStuff(self, msg):
        self.x = msg.pose.pose.position.x
        self.y = msg.pose.pose.position.y
        self.v = msg.twist.twist.linear.x
        self.w = msg.twist.twist.angular.z

        if self.x0 == None:
            self.x0 = self.x
        print(self.x)
        self.control()

    def lidarStuff(self, msg):
        self.ranges = msg.ranges

    def control(self):
        self.goDistance(1)

    def goDistance(self, distance):
        e = distance - (self.x - self.x0)
        msg = Twist()
        msg.linear.x = min(self.kp * e, self.maxV)
        msg.angular.z = 0.0
        self.pub.publish(msg)

def main():
    rclpy.init()
    robot = RobotController()
    rclpy.spin(robot)

if __name__ == '__main__':
    main()
    
