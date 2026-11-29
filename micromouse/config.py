"""Hardware pins and tuning parameters.

Fill these values in after the team confirms the motor driver, sensor wiring,
and Raspberry Pi Pico 2 pin assignment. Keep shared names stable.
"""

from machine import Pin

# Motor GPIO/PWM pin assignments (TODO: set after hardware wiring is confirmed).
LEFT_MOTOR_PIN = None
RIGHT_MOTOR_PIN = None

# Sensor pin assignments (TODO: set after hardware wiring is confirmed).
LEFT_SENSOR_PIN = Pin(2, Pin.IN)
FRONT_SENSOR_PIN = Pin(3, Pin.IN)
RIGHT_SENSOR_PIN = Pin(4, Pin.IN)

# Motion tuning parameters (TODO: calibrate on the physical robot).
DEFAULT_MOTOR_SPEED = None
CELL_MOVE_TIME = None
TURN_90_TIME = None
TURN_180_TIME = None