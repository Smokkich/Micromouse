"""Wall sensor reading and calibration interface."""

from machine import Pin
from time import sleep

LEFT_SENSOR = Pin(2, Pin.IN)
FRONT_SENSOR = Pin(3, Pin.IN)
RIGHT_SENSOR = Pin(4, Pin.IN)

def is_wall_detected(sensor_value):
    # Return a boolean indicating whether a wall is detected based on the sensor value.
    # Sensor value: 0 indicates a wall is detected, and 1 indicates no wall is detected.
    
    return sensor_value == 0


def read_walls():
    """Read three wall sensors.

    Returns:
        A dictionary with exactly these keys:
        {"left": bool, "front": bool, "right": bool}.
    """

    left_value = LEFT_SENSOR.value()
    front_value = FRONT_SENSOR.value()
    right_value = RIGHT_SENSOR.value()

    return {
        "left": is_wall_detected(left_value),
        "front": is_wall_detected(front_value),
        "right": is_wall_detected(right_value)
    }


    
