import math
import rclpy

from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data
from sensor_msgs.msg import LaserScan

class LectorLaser(Node):
    def __init__(self):
        super().__init__("lector_laser")
        self.create_subscription(
            LaserScan,
            '/scan',
            self.recibir,
            qos_profile_sensor_data
        )

    def recibir(self, msg):
        frente = []
        for i, r in enumerate(msg.ranges):
            angulo = msg.angle_min + i * msg.angle_increment
            es_frente = math.cos(angulo) > math.cos(math.radians(15))
            if es_frente and msg.range_min <= r <= msg.range_max:
                frente.append(r)

        texto = f'{min(frente):.2f} m' if frente else 'despejado'
        self.get_logger().info(
            f'Obstáculo al frente: {texto}', throttle_duration_sec=1.0
        )


def main():
    rclpy.init()
    nodo = LectorLaser()
    try:
        rclpy.spin(nodo)
    except KeyboardInterrupt:
        pass
    finally:
        nodo.destroy_node()
        rclpy.try_shutdown()


if __name__ == '__main__':
    main()
