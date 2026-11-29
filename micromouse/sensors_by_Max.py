"""Wall sensor reading and calibration interface."""

import config

def read_walls():
    """Read three wall sensors.

    Returns:
        A dictionary with exactly these keys:
        {"left": bool, "front": bool, "right": bool}.
    """
    left_value = config.LEFT_SENSOR_PIN.value()
    front_value = config.FRONT_SENSOR_PIN.value()
    right_value = config.RIGHT_SENSOR_PIN.value()

    return {
        "left": is_wall_detected(left_value),
        "front": is_wall_detected(front_value),
        "right": is_wall_detected(right_value)
    }


def is_wall_detected(sensor_value):
    """Convert a digital sensor reading into a wall detection result.

    Args:
        sensor_value: Digital GPIO reading (0 or 1).
        threshold: Unused for digital sensors; kept for interface compatibility.

    Returns:
        True if a wall is detected, otherwise False.
    """
    return sensor_value == 0
