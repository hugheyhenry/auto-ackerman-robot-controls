import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
from sensor_msgs.msg import LaserScan
from nav_msgs.msg import Odometry
import time
import math

class RobotController(Node):
    def __init__(self):  #This is the constructor for python
        super().__init__('robot_controller')
        self.x = 0.0
        self.y = 0.0
        self.v = 0.0       
        self.w = 0.0
        self.ranges = 0
        self.Right = None

        self.x0 = None

        self.prevError = None
        self.prevTime = None 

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
        self.control()
      
    def lidarStuff(self, msg):
        self.ranges = msg.ranges
        dRanges = self.ranges[300:334]
        valid = [ ]
        for m in dRanges:
            if m == 0.0:
                continue
            else:
                valid.append(m)
        if len(valid) > 0:
            theta = math.radians(30)
            ang = math.atan2(valid[-1] * math.cos(theta) - valid[0], valid[-1] * math.sin(theta))
            newRight = valid[0] * math.cos(ang)
            if self.Right is None:
                self.Right = newRight
            else:
                self.Right =  0.8 * self.Right + 0.2 * newRight
            print(self.Right)
        else:
            self.Right = None

    def control(self):
        self.followWall(5)

    def followWall(self, distance):
        if self.Right is None:
            self.pub.publish(Twist())
            return
        right = self.Right
        if right < 2:
            eAng = 0.6 - right
        else:
            eAng = 0.0
        
        now = time.monotonic()
        dError = 0.0
        if self.prevError is not None:
            dt = now - self.prevTime
            if dt > 0.0:
                dError = (eAng - self.prevError) / dt
        self.prevError = eAng
        self.prevTime = now
        msg = Twist()
        msg.linear.x = 0.3
        msg.angular.z = 0.9 * eAng + 2.3 * dError
        self.pub.publish(msg)

def main():
    rclpy.init()
    robot = RobotController()
    rclpy.spin(robot)

if __name__ == '__main__':
    main()
    
