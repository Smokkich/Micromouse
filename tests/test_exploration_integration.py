import unittest

from micromouse.maze_by_Max import Maze
from micromouse.simulator import Simulator

from main import (
    update_known_maze,
    choose_exploration_direction
)


# To run the tests:
# python -m unittest discover -s tests -p "test_exploration_integration.py" -v


DIRECTIONS = ["N", "E", "S", "W"]

OFFSETS = {
    "N": (0, -1),
    "E": (1, 0),
    "S": (0, 1),
    "W": (-1, 0)
}


class TestExplorationIntegration(unittest.TestCase):

    def turn_right(self, simulator, direction):
        simulator.turn_right()

        index = DIRECTIONS.index(direction)
        return DIRECTIONS[(index + 1) % 4]

    def scan_all_directions(
        self, simulator, known_maze, x, y, direction
    ):
        """
        Read all four directions using two opposite orientations.

        The simulator has three sensors:
        left, front and right.
        """

        # Read left, front and right.
        sensor_data = simulator.get_sensor_data()

        update_known_maze(
            known_maze,
            x,
            y,
            direction,
            sensor_data
        )

        # Turn 180 degrees.
        for _ in range(2):
            direction = self.turn_right(simulator, direction)

        # Read the remaining direction.
        sensor_data = simulator.get_sensor_data()

        update_known_maze(
            known_maze,
            x,
            y,
            direction,
            sensor_data
        )

        # Restore the original orientation.
        for _ in range(2):
            direction = self.turn_right(simulator, direction)

        return direction

    def test_complete_maze_exploration(self):

        width = 5
        height = 5

        simulator = Simulator()
        known_maze = Maze(width, height)

        x, y = simulator.get_position()
        direction = "N"

        visited_cells = {(x, y)}

        max_iterations = width * height * 10

        for _ in range(max_iterations):

            # 1. Read sensors and update the known map.
            direction = self.scan_all_directions(
                simulator,
                known_maze,
                x,
                y,
                direction
            )

            # 2. Choose the next exploration direction.
            next_direction = choose_exploration_direction(
                known_maze,
                x,
                y,
                direction,
                visited_cells
            )

            # 3. No more frontier cells: exploration is complete.
            if next_direction is None:
                break

            # 4. Turn toward the selected direction.
            while direction != next_direction:
                direction = self.turn_right(
                    simulator,
                    direction
                )

            # 5. Move forward.
            moved = simulator.move_forward()

            self.assertTrue(
                moved,
                f"Robot attempted to move through a wall "
                f"at ({x}, {y}) toward {direction}"
            )

            # 6. Update robot position.
            x, y = simulator.get_position()

            visited_cells.add((x, y))

        else:
            self.fail("Exploration exceeded maximum iterations")

        # 7. Check that every cell was visited.
        expected_cells = {
            (x, y)
            for y in range(height)
            for x in range(width)
        }

        self.assertEqual(
            visited_cells,
            expected_cells,
            "Robot did not visit every cell"
        )

        # 8. Check that every internal passage is known.
        for y in range(height):
            for x in range(width):

                for direction in DIRECTIONS:
                    dx, dy = OFFSETS[direction]

                    nx = x + dx
                    ny = y + dy

                    known_wall = known_maze.get_wall(
                        x, y, direction
                    )

                    if 0 <= nx < width and 0 <= ny < height:

                        actual_wall = simulator.maze.get_wall(
                            x, y, direction
                        )

                        self.assertIsNotNone(
                            known_wall,
                            f"Unknown passage at ({x}, {y}) "
                            f"toward {direction}"
                        )

                        self.assertEqual(
                            known_wall,
                            actual_wall,
                            f"Incorrect wall information at "
                            f"({x}, {y}) toward {direction}"
                        )

                    else:
                        # Outer boundaries must be detected as walls.
                        self.assertTrue(
                            known_wall,
                            f"Boundary not detected at "
                            f"({x}, {y}) toward {direction}"
                        )


if __name__ == "__main__":
    unittest.main()
