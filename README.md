# Classical vs. learned robot navigation in ROS 2

A simulated TurtleBot3 navigates to a goal while avoiding obstacles. The project will compare two ways of driving it:

1. **Classical:** the Nav2 navigation stack.
2. **Learned:** a small neural network trained to imitate Nav2 from laser scans and the goal position.

**Status:** work in progress. Classical navigation runs in simulation and the first custom node reads the laser. The neural network and the comparison are not done yet.

## Progress

- [x] Simulation running with ROS 2 Jazzy, Gazebo and Nav2
- [x] Robot reaches a goal set in RViz
- [x] `lector_laser` node: distance to the nearest obstacle ahead
- [ ] Script that visits 5 goals
- [ ] Baseline: 30 runs with Nav2 (success rate, time, collisions)
- [ ] Dataset: laser, goal and velocity commands
- [ ] Train the neural network
- [ ] Repeat the 30 runs with the network and compare

## Setup

ROS 2 Jazzy targets Ubuntu 24.04. On other Linux distributions, such as Fedora, it can run inside a Distrobox container:

```bash
distrobox create --name ros2 --image docker.io/osrf/ros:jazzy-desktop-full --home ~/ros2-home
distrobox enter ros2
```

Inside the container, install Nav2 and the simulated robot:

```bash
sudo apt update
sudo apt install -y ros-jazzy-navigation2 ros-jazzy-nav2-bringup \
  ros-jazzy-nav2-simple-commander 'ros-jazzy-nav2-minimal-tb*'
```

Clone and build this workspace:

```bash
git clone https://github.com/henry-sabogal/ros2-nav-red.git ~/ros2_ws
cd ~/ros2_ws
source /opt/ros/jazzy/setup.bash
colcon build --symlink-install
source install/setup.bash
```

## Usage

Start the simulation. Use `headless:=False` to open the Gazebo window:

```bash
ros2 launch nav2_bringup tb3_simulation_launch.py headless:=True
```

In RViz, set the robot's starting position with **2D Pose Estimate**, then send it to a goal with **Nav2 Goal**.

In a second terminal inside the container, run the laser node:

```bash
source ~/ros2_ws/install/setup.bash
ros2 run nav_red lector_laser
```

Example output, in Spanish ("obstacle ahead"), as the robot approaches an obstacle:

```text
[INFO] [lector_laser]: Obstáculo al frente: 1.75 m
[INFO] [lector_laser]: Obstáculo al frente: 1.37 m
[INFO] [lector_laser]: Obstáculo al frente: 0.96 m
[INFO] [lector_laser]: Obstáculo al frente: 0.84 m
```

## Nodes

| Node | Subscribes to | Description |
| --- | --- | --- |
| `lector_laser` | `/scan` | Logs, once per second, the distance to the nearest obstacle within 15° either side of straight ahead |

## Hardware

Developed on a laptop with 8 GB of RAM and integrated Intel UHD Graphics 620, running Fedora 45. The simulation runs at about 0.98 times real time with the Gazebo window open.
