"""Application entry point and module integration."""

from micromouse_sim.maze_by_Max import Maze
from micromouse_sim.floodfill_by_Max import choose_next_direction
from micromouse_sim.localization_by_Max import get_relative_direction

from micromouse_sim.simulator import Simulator
from micromouse_sim.visualization import Visualization


def update_known_maze(known_maze, x, y, direction, sensor_data):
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

        known_maze.set_wall(
            x,
            y,
            absolute_direction,
            sensor_data[sensor_position]
        )

    return known_maze


def main():
    """Start the Micromouse simulator and visualization."""

    # Create the simulator with the real maze.
    simulator = Simulator()

    # Create a separate map for the robot's knowledge.
    known_maze = Maze(
        simulator.width,
        simulator.height
    )

    # Initialize visualization and goal-directed navigation.
    visualization = Visualization(
        simulator,
        known_maze,
        update_known_maze,
        choose_next_direction
    )

    visualization.run()


if __name__ == "__main__":
    main()
