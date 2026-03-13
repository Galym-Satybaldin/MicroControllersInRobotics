import math

import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
from sensor_msgs.msg import LaserScan


class MazeSolver(Node):

    def __init__(self):
        super().__init__('maze_solver')

        # Publisher для движения робота
        self.cmd_pub = self.create_publisher(Twist, '/cmd_vel', 10)

        # Subscriber для лидара
        self.scan_sub = self.create_subscription(
            LaserScan, '/scan', self.scan_callback, 10
        )

        # Расстояния
        self.front_dist = 10.0
        self.left_dist = 10.0
        self.right_dist = 10.0
        self.front_left_dist = 10.0
        self.front_right_dist = 10.0

        # Таймер управления
        self.timer = self.create_timer(0.1, self.control_loop)


    def get_range(self, msg, angle_deg):
        angle_rad = math.radians(angle_deg)
        index = int((angle_rad - msg.angle_min) / msg.angle_increment)

        index = max(0, min(index, len(msg.ranges) - 1))

        value = msg.ranges[index]

        if math.isinf(value) or math.isnan(value):
            return 10.0

        return value


    def scan_callback(self, msg):

        self.front_dist = min(
            self.get_range(msg, -10),
            self.get_range(msg, 0),
            self.get_range(msg, 10)
        )

        self.front_left_dist = min(
            self.get_range(msg, 20),
            self.get_range(msg, 30),
            self.get_range(msg, 40)
        )

        self.front_right_dist = min(
            self.get_range(msg, -20),
            self.get_range(msg, -30),
            self.get_range(msg, -40)
        )

        self.left_dist = min(
            self.get_range(msg, 80),
            self.get_range(msg, 90),
            self.get_range(msg, 100)
        )

        self.right_dist = min(
            self.get_range(msg, -80),
            self.get_range(msg, -90),
            self.get_range(msg, -100)
        )


    def control_loop(self):

        msg = Twist()

        # Пороги
        front_stop = 0.40
        right_open = 0.60
        target_right = 0.32
        min_right = 0.22
        max_right = 0.42

        if self.front_dist < front_stop or self.front_right_dist < 0.28:
            msg.linear.x = 0.0
            msg.angular.z = 0.8

        elif self.right_dist > right_open:
            msg.linear.x = 0.05
            msg.angular.z = -0.55

        else:
            msg.linear.x = 0.10

            if self.right_dist < min_right:
                msg.angular.z = 0.30

            elif self.right_dist > max_right:
                msg.angular.z = -0.20

            else:
                error = target_right - self.right_dist
                msg.angular.z = 0.8 * error

        self.cmd_pub.publish(msg)


def main(args=None):
    rclpy.init(args=args)

    node = MazeSolver()

    rclpy.spin(node)

    node.destroy_node()
    rclpy.shutdown()


if name == '__main__':
    main()