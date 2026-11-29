"""Hardware pins and tuning parameters.

Fill these values in after the team confirms the motor driver, sensor wiring,
and Raspberry Pi Pico 2 pin assignment. Keep shared names stable.
"""

from machine import Pin, PWM

# Motor GPIO/PWM pin assignments (TODO: set after hardware wiring is confirmed).
# DRV8833 pins
STBY = Pin(15, Pin.OUT)

# Motor A
MOTOR_A1 = PWM(Pin(6))
MOTOR_A2 = PWM(Pin(7))

# Motor B
MOTOR_B1 = PWM(Pin(8))
MOTOR_B2 = PWM(Pin(9))


# Sensor pin assignments (TODO: set after hardware wiring is confirmed).
LEFT_SENSOR_PIN = Pin(2, Pin.IN)
FRONT_SENSOR_PIN = Pin(3, Pin.IN)
RIGHT_SENSOR_PIN = Pin(4, Pin.IN)

# Motion tuning parameters (TODO: calibrate on the physical robot).
# PWM frequency
for MOTOR in [MOTOR_A1, MOTOR_A2, MOTOR_B1, MOTOR_B2]:
    MOTOR.freq(1000)

# Motor speed: 70%
DEFAULT_SPEED = int(65535 * 0.70)
CELL_MOVE_TIME = 1000
TURN_90_TIME = 480
TURN_180_TIME = 1200