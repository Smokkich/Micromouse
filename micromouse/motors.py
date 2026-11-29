"""Low-level motor control interface."""


def set_motor_speed(left_speed, right_speed):
    """Set both motor speeds in range -100..100.

    Positive = forward, negative = backward, zero = stop.
    """
    pass


def stop_motors():
    """Stop both motors."""
    pass


def move_motors_forward(speed):
    """Run both motors forward at the given speed."""
    pass


def move_motors_backward(speed):
    """Run both motors backward at the given speed."""
    pass
