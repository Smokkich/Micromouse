"""High-level movement interface.

Other modules should call these functions rather than controlling PWM directly.
"""


def move_forward():
    """Move the robot forward by one cell."""
    pass


def turn_left():
    """Turn the robot 90 degrees left."""
    pass


def turn_right():
    """Turn the robot 90 degrees right."""
    pass


def turn_around():
    """Turn the robot 180 degrees."""
    pass
