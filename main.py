"""Application entry point and module integration."""

from micromouse.maze import Maze
from micromouse.floodfill import calculate_distances, choose_next_direction
from micromouse.sensors import read_walls
from micromouse.localization import update_position, get_relative_direction
from micromouse.movement import move_forward, turn_left, turn_right, turn_around
from micromouse.simulator import Simulator
from micromouse.visualization import Visualization
from micromouse.localization_by_Max import get_relative_direction
from collections import deque
from micromouse.maze_by_Max import Maze
from micromouse.floodfill_by_Max import (
    calculate_distances,
    choose_next_direction
)



def update_known_maze(known_maze, x, y, direction, sensor_data):
    """Update the robot's known maze using its three wall sensors.

    Args:
        known_maze: Maze object containing the robot's discovered map.
        x: Robot's current horizontal coordinate.
        y: Robot's current vertical coordinate.
        direction: Robot's current direction ("N", "E", "S", "W").
        sensor_data: Dictionary with "left", "front", "right" bool values.
                     True means a wall was detected; False means no wall.

    Returns:
        The updated known_maze object.

    Raises:
        ValueError: If sensor data has missing keys or non-boolean values.
    """
    required_sensors = ("left", "front", "right")

    # Check that all required sensor readings are present.
    for sensor in required_sensors:
        if sensor not in sensor_data:
            raise ValueError(f"Missing sensor reading: {sensor}")

        if not isinstance(sensor_data[sensor], bool):
            raise ValueError(
                f"Sensor reading '{sensor}' must be a boolean"
            )

    # Convert each relative sensor position into an absolute direction.
    for sensor_position in required_sensors:
        absolute_direction = get_relative_direction(
            direction,
            sensor_position
        )

        # Update the robot's map.
        known_maze.set_wall(
            x,
            y,
            absolute_direction,
            sensor_data[sensor_position]
        )

    return known_maze


def find_frontier_cells(
    known_maze, start_x, start_y, visited_cells=None
):
    """
    Find reachable unvisited cells and cells with unknown passages.

    visited_cells contains coordinates the robot has already visited.
    """

    directions = {
        "N": (0, -1),
        "E": (1, 0),
        "S": (0, 1),
        "W": (-1, 0)
    }

    if not known_maze.is_valid_cell(start_x, start_y):
        raise ValueError("Starting position is outside the maze")

    # Find all cells reachable through known open passages.
    queue = deque([(start_x, start_y)])
    reachable = {(start_x, start_y)}

    while queue:
        x, y = queue.popleft()

        for nx, ny in known_maze.get_neighbors(x, y):
            if (nx, ny) not in reachable:
                reachable.add((nx, ny))
                queue.append((nx, ny))

    frontier_cells = []

    for x, y in reachable:

        # An unvisited reachable cell is also a frontier.
        if (
            visited_cells is not None
            and (x, y) not in visited_cells
        ):
            frontier_cells.append((x, y))
            continue

        # Check for unknown passages.
        for direction, (dx, dy) in directions.items():
            nx = x + dx
            ny = y + dy

            if not known_maze.is_valid_cell(nx, ny):
                continue

            if known_maze.get_wall(x, y, direction) is None:
                frontier_cells.append((x, y))
                break

    return sorted(frontier_cells)

def choose_exploration_direction(
    known_maze, x, y, direction, visited_cells=None
):
    """
    Choose a safe direction toward the nearest exploration frontier.

    If the robot is on a cell with unknown passages,
    choose one of them.

    Otherwise, use Flood Fill to reach the nearest frontier.
    """

    directions = ["N", "E", "S", "W"]

    if direction not in directions:
        raise ValueError("Invalid robot direction")

    if not known_maze.is_valid_cell(x, y):
        raise ValueError("Robot position is outside the maze")

    frontier_cells = find_frontier_cells(
        known_maze,
        x,
        y,
        visited_cells
    )

    if not frontier_cells:
        return None

    # Case 1: The robot is on a cell with unknown passages.
    if (x, y) in frontier_cells:

        offsets = {
            "N": (0, -1),
            "E": (1, 0),
            "S": (0, 1),
            "W": (-1, 0)
        }

        unknown_directions = []

        for candidate in directions:
            dx, dy = offsets[candidate]

            nx = x + dx
            ny = y + dy

            if not known_maze.is_valid_cell(nx, ny):
                continue

            if known_maze.get_wall(x, y, candidate) is None:
                unknown_directions.append(candidate)

        if not unknown_directions:
            return None

        current_index = directions.index(direction)

        def turn_cost(candidate):
            candidate_index = directions.index(candidate)
            difference = abs(candidate_index - current_index)

            return min(difference, 4 - difference)

        return min(unknown_directions, key=turn_cost)

    # Case 2: Use Flood Fill to reach the nearest frontier.
    distances = calculate_distances(
        known_maze,
        frontier_cells
    )

    return choose_next_direction(
        known_maze,
        distances,
        x,
        y,
        direction
    )



def main():
    """Run the Micromouse control loop.

    Integration TODO:
    1. Read sensor data.
    2. Convert left/front/right readings to absolute directions.
    3. Update the maze wall map.
    4. Calculate Flood Fill distances.
    5. Select a safe next direction.
    6. Turn and move; update position only after movement is confirmed.
    """

    # Create the simulator instance
    simulator = Simulator()

    # Create the visualization connected to the simulator
    visualization = Visualization(simulator)

    # Start the simulation
    visualization.run()
    
    maze = Maze(5, 5)
    x, y = 0, 0
    direction = "N"

    # TODO: agree on goal coordinates and movement completion/error handling.
    # TODO: implement the integration loop after the module contracts are finalized.
    pass


if __name__ == "__main__":
    main()
