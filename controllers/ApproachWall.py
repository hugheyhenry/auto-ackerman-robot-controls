import rclpy
from geometry_msgs.msg import Twist
from sensor_msgs.msg import LaserScan
import time

def lidarStuff(msg):
    print(msg.ranges[1])
    stopIf(msg.ranges[1])

def stopIf(num):
    #e = 0
    if num == 0:
        return
    if num > 2:
        return
    else:
        kp = 2
       # kd = 0.01
        #eprev = e
        e = num - 1
        #edot = (e - eprev) / 0.1
        msg.linear.x = e  * kp  # + edot * kd  
        msg.angular.z = 0.0
        pub.publish(msg)
        

rclpy.init()
node = rclpy.create_node('control')
pub = node.create_publisher(Twist, '/cmd_vel', 10)
sub = node.create_subscription(LaserScan, '/scan', lidarStuff, 10)

msg = Twist()
msg.linear.x = 1.0
msg.angular.z = 0.0
pub.publish(msg)

rclpy.spin(node)
