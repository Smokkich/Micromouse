
"""High-level movement functions for the Micromouse robot."""

from time import sleep_ms

from config import (
    DEFAULT_SPEED,
    CELL_MOVE_TIME,
    TURN_90_TIME,
    TURN_180_TIME,
)

from motors_by_Max import set_motor_speed, stop_motors


STOP_PAUSE_MS = 150


def run_for(left_speed, right_speed, duration):
    """Run motors for a specified time and then stop."""

    if duration is None:
        raise ValueError(
            "Movement time is not configured in config.py"
        )

    if not isinstance(duration, (int, float)) or duration <= 0:
        raise ValueError("Movement time must be a positive number")

    try:
        set_motor_speed(left_speed, right_speed)
        sleep_ms(int(duration))

    finally:
        stop_motors()
        sleep_ms(STOP_PAUSE_MS)


def move_forward():
    """Move the robot forward by one cell (200 mm)."""

    run_for(
        DEFAULT_SPEED,
        DEFAULT_SPEED,
        CELL_MOVE_TIME
    )


def turn_left():
    """Turn the robot 90 degrees left."""

    run_for(
        -DEFAULT_SPEED,
        DEFAULT_SPEED,
        TURN_90_TIME
    )


def turn_right():
    """Turn the robot 90 degrees right."""

    run_for(
        DEFAULT_SPEED,
        -DEFAULT_SPEED,
        TURN_90_TIME
    )


def turn_around():
    """Turn the robot 180 degrees."""

    run_for(
        -DEFAULT_SPEED,
        DEFAULT_SPEED,
        TURN_180_TIME
    )
