"""Application entry point and module integration."""

from maze import Maze
from floodfill import calculate_distances, choose_next_direction
from sensors import read_walls
from localization import update_position, get_relative_direction
from movement import move_forward, turn_left, turn_right, turn_around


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
    maze = Maze(16, 16)
    x, y = 0, 0
    direction = "N"

    # TODO: agree on goal coordinates and movement completion/error handling.
    # TODO: implement the integration loop after the module contracts are finalized.
    pass


if __name__ == "__main__":
    main()
