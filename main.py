"""Application entry point and module integration."""

from micromouse.maze_by_Max import Maze 
from micromouse.floodfill_by_Max import choose_next_direction, calculate_distances
from micromouse.localization_by_Max import (get_relative_direction, update_position)

from micromouse.movement_by_Max import turn_left, turn_right, turn_around, move_forward
from micromouse.sensors import read_walls

WIDTH = 5
HEIGHT = 5
GOAL = [(3, 3)]


def update_known_maze(maze, x, y, direction, sensor_data):
    """Update the known maze using the robot's three wall sensors."""

    required_sensors = ("left", "front", "right")

    # Validate sensor readings.
    for sensor in required_sensors:
        if sensor not in sensor_data:
            raise ValueError(f"Missing sensor reading: {sensor}")

        if not isinstance(sensor_data[sensor], bool):
            raise ValueError(
                f"Sensor reading '{sensor}' must be a boolean"
            )

    # Convert relative sensor positions into absolute directions.
    for sensor_position in required_sensors:
        absolute_direction = get_relative_direction(
            direction,
            sensor_position
        )

        maze.set_wall(
            x,
            y,
            absolute_direction,
            sensor_data[sensor_position]
        )

    return maze


def turn_toward(next_direction, direction):
    directions = ["N", "E", "S", "W"]

    difference = (
        directions.index(next_direction)
        - directions.index(direction)
    ) % 4

    if difference == 1:
        turn_right()
    elif difference == 2:
        turn_around()
    elif difference == 3:
        turn_left()


def main():

    # Initialize the maze.
    maze = Maze(WIDTH, HEIGHT)

    # Robot's initial position and direction.
    x, y = 0, 0
    direction = "N"

    while True:

        # OBSERVE
        sensor_data = read_walls()

        # UPDATE
        update_known_maze(
            maze, x, y, direction, sensor_data
        )

        # GOAL CHECK
        if (x, y) in GOAL:
            print("Goal reached! Program completed successfully.")
            break

        # PLAN
        distances = calculate_distances(maze, GOAL)

        next_direction = choose_next_direction(
            maze, distances, x, y, direction
        )

        if next_direction is None:
            print("Exploration stopped: no valid direction available.")
            break

        # TURN
        turn_toward(next_direction, direction)
        direction = next_direction

        # OBSERVE AGAIN
        sensor_data = read_walls()

        update_known_maze(
            maze, x, y, direction, sensor_data
        )

        # SAFETY CHECK
        if sensor_data["front"]:
            continue

        # MOVE
        move_forward()

        # UPDATE POSITION
        x, y, direction = update_position(
            x, y, direction, "move_forward"
        )


if __name__ == "__main__":
    main()
