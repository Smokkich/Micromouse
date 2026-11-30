"""Robot position and orientation estimation."""

DIRECTIONS = ["N", "E", "S", "W"]


def update_position(x, y, direction, movement):
    """
    Update robot coordinates and direction after a movement.

    Args:
        x: Current horizontal coordinate.
        y: Current vertical coordinate.
        direction: Current robot direction.
        movement: Executed movement.

    Returns:
        Updated x, y coordinates and direction.
    """
    if direction not in DIRECTIONS:
        raise ValueError("Invalid direction")

    direction_index = DIRECTIONS.index(direction)

    if movement == "turn_left":
        direction_index = (direction_index - 1) % 4

    elif movement == "turn_right":
        direction_index = (direction_index + 1) % 4

    elif movement == "turn_around":
        direction_index = (direction_index + 2) % 4

    elif movement == "move_forward":
        if direction == "N":
            y -= 1
        elif direction == "E":
            x += 1
        elif direction == "S":
            y += 1
        elif direction == "W":
            x -= 1

    else:
        raise ValueError("Invalid movement")

    direction = DIRECTIONS[direction_index]

    return x, y, direction


def get_relative_direction(direction, sensor_position):
    """
    Convert a relative sensor position into an absolute direction.

    Args:
        direction: Current robot direction ("N", "E", "S", "W").
        sensor_position: Sensor position ("left", "front", "right").

    Returns:
        Absolute direction ("N", "E", "S", "W").
    """
    if direction not in DIRECTIONS:
        raise ValueError("Invalid direction")

    offsets = {
        "left": -1,
        "front": 0,
        "right": 1
    }

    if sensor_position not in offsets:
        raise ValueError("Invalid sensor position")

    current_index = DIRECTIONS.index(direction)
    new_index = (current_index + offsets[sensor_position]) % 4

    return DIRECTIONS[new_index]