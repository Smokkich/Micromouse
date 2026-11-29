"""Application entry point and module integration."""

from micromouse.maze_by_Max import Maze 
from micromouse.floodfill_by_Max import choose_next_direction, calculate_distances
from micromouse.localization_by_Max import (get_relative_direction, update_position)

from micromouse.movement_by_Max import turn_left, turn_right, turn_around, move_forward
from micromouse.sensors import read_walls

WIDTH  = 5         # To adjust a constant for the maze width
HEIGHT = 5         # To adjust a constant for the maze height
GOAL   = [(3, 3)]  # To adjust a constant for the goal cell coordinates

def update_known_maze(maze, x, y, direction, sensor_data):
    """Update the known maze using the robot's three wall sensors.

    Args:
        known_maze: Maze object containing the robot's discovered map.
        x: Robot's horizontal coordinate.
        y: Robot's vertical coordinate.
        direction: Robot's current direction ("N", "E", "S", "W").
        sensor_data: Dictionary with "left", "front", "right" bool values.

    Returns:
        The updated known_maze object.

    Raises:
        ValueError: If sensor data has missing keys or non-boolean values.
    """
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

def turn_toward(next_direction, direction):
    directions = ["N", "E", "S", "W"]

    difference = (
        directions.index(next_direction)
        - directions.index(direction)
    ) % 4

    if difference == 0:
        pass
    elif difference == 1:
        turn_right()
    elif difference == 2:
        turn_around()
    elif difference == 3:
        turn_left()


def main():

    # Actual Imlementation of the robot's behavior in the maze.
    # The robot will explore the maze, update its known maze representation,

    # Initialize the maze object for the robot 
    maze = Maze(WIDTH, HEIGHT)

    # Robot's initial position
    x, y = 0, 0

    # Robot's initial direction
    direction = "N"  

    while True:

        # OBSERVE: robot reads its left, front, and right sensors
        sensor_data = read_walls()

        # UPDATE: robot updates its known maze representation based on sensor readings
        update_known_maze(maze, x, y, direction, sensor_data)

        # GOAL CHECK: if the robot is at the goal, it stops moving! 
        if (x, y) in GOAL:
            break

        # PLAN: robot calculates distances to the goal and chooses the next direction. (floodfill_by_Max.py)
        distances = calculate_distances(maze, GOAL)
        next_direction = choose_next_direction(maze, distances, x, y, direction)

        if next_direction is None:
            # No valid direction to move, robot stops moving!
            break

        turn_toward(next_direction, direction)
        direction = next_direction

        # OBSERVE AGAIN: robot reads its left, front, and right sensors after turning
        sensor_data = read_walls()
        update_known_maze(maze, x, y, direction, sensor_data)

        # SAFETY CHECK: if the front sensor detects a wall, the robot cannot move forward and must stop.
        if sensor_data["front"]:
            continue

        # MOVE: robot moves forward one cell in the maze
        move_forward()

        # UPDATE POSITION: robot updates its position based on the movement and current direction. (localization_by_Max.py)
        x, y, direction = update_position(x, y, direction, "move_forward")
        

if __name__ == "__main__":
    main()
