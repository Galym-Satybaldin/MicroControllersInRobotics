Maze Solver Node

This ROS 2 Python node controls a mobile robot to navigate a maze using LiDAR data and a simple right-wall-following algorithm.
  
The node subscribes to the /scan topic to receive LaserScan data and publishes velocity commands to /cmd_vel using Twist messages. It continuously measures obstacle distances in five directions: front, front-left, front-right, left, and right.
  
Based on these distances, the robot follows three main behaviors:
  
  Turn left if an obstacle is too close in front
  
  Turn right if there is open space on the right
  
  Otherwise, follow the right wall while maintaining a target distance
  
  The controller uses threshold-based decisions combined with a small proportional correction to keep the robot aligned with the right wall more smoothly.

Features

  ROS 2 node implemented with rclpy
  
  LiDAR-based obstacle detection
  
  Right-hand maze solving strategy
  
  Real-time velocity control with /cmd_vel
  
  Simple wall-following behavior
