"""Wall sensor reading and calibration interface."""


def read_walls():
    """Read three wall sensors.

    Returns:
        A dictionary with exactly these keys:
        {"left": bool, "front": bool, "right": bool}.
    """
    pass


def calibrate_sensors():
    """Calibrate sensor thresholds."""
    pass


def is_wall_detected(sensor_value, threshold):
    """Convert a raw sensor reading into True or False."""
    pass
