"""Wall sensor reading and calibration interface."""

from config import (
    LEFT_SENSOR_PIN,
    FRONT_SENSOR_PIN,
    RIGHT_SENSOR_PIN
    )

def is_wall_detected(sensor_value):
    """Convert a digital sensor reading into a wall detection result.

    Args:
        sensor_value: Digital GPIO reading (0 indicates a wall is detected, and 1 indicates no wall is detected).

    Returns:
        True if a wall is detected, otherwise False.
    """
    return sensor_value == 0


def read_walls():
    """Read three wall sensors.

    Returns:
        A dictionary with exactly these keys:
        {"left": bool, "front": bool, "right": bool}.
    """

    left_value = LEFT_SENSOR_PIN.value()
    front_value = FRONT_SENSOR_PIN.value()
    right_value = RIGHT_SENSOR_PIN.value()

    return {
        "left": is_wall_detected(left_value),
        "front": is_wall_detected(front_value),
        "right": is_wall_detected(right_value)
    }