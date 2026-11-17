"""Application entry point and module integration."""

from micromouse.maze_by_Max import Maze
from micromouse.floodfill_by_Max import calculate_distances, choose_next_direction
from micromouse.sensors import read_walls
from micromouse.localization import update_position, get_relative_direction
from micromouse.movement import move_forward, turn_left, turn_right, turn_around
from micromouse.simulator import Simulator
from micromouse.visualization import Visualization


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
