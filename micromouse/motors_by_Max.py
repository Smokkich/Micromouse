
"""Low-level motor control for Raspberry Pi Pico 2 and DRV8833."""

from config import (
    STBY,
    MOTOR_A1,
    MOTOR_A2,
    MOTOR_B1,
    MOTOR_B2,
)

PWM_MAX = 65535


def validate_speed(speed):
    """Validate motor speed in the range -65535 to 65535."""

    if isinstance(speed, bool) or not isinstance(speed, (int, float)):
        raise TypeError("Motor speed must be a number")

    if not -PWM_MAX <= speed <= PWM_MAX:
        raise ValueError("Motor speed must be between -65535 and 65535")

    return int(speed)


def set_one_motor(input1, input2, speed):
    """Set direction and speed of one motor."""

    speed = validate_speed(speed)
    duty = abs(speed)

    if speed > 0:
        input1.duty_u16(duty)
        input2.duty_u16(0)

    elif speed < 0:
        input1.duty_u16(0)
        input2.duty_u16(duty)

    else:
        input1.duty_u16(0)
        input2.duty_u16(0)


def set_motor_speed(left_speed, right_speed):
    """Control both motors.

    Positive speed: forward
    Negative speed: backward
    Zero: stop
    """

    left_speed = validate_speed(left_speed)
    right_speed = validate_speed(right_speed)

    if left_speed == 0 and right_speed == 0:
        stop_motors()
        return

    STBY.value(1)

    set_one_motor(MOTOR_A1, MOTOR_A2, left_speed)
    set_one_motor(MOTOR_B1, MOTOR_B2, right_speed)


def stop_motors():
    """Stop both motors and disable the motor driver."""

    MOTOR_A1.duty_u16(0)
    MOTOR_A2.duty_u16(0)

    MOTOR_B1.duty_u16(0)
    MOTOR_B2.duty_u16(0)

    STBY.value(0)


def move_motors_forward(speed):
    """Move both motors forward."""

    speed = validate_speed(speed)

    if speed < 0:
        raise ValueError("Speed must be non-negative")

    set_motor_speed(speed, speed)


def move_motors_backward(speed):
    """Move both motors backward."""

    speed = validate_speed(speed)

    if speed < 0:
        raise ValueError("Speed must be non-negative")

    set_motor_speed(-speed, -speed)


# Keep the driver disabled when the module is initialized.
stop_motors()
