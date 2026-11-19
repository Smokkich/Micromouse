
import unittest

from micromouse.maze_by_Max import Maze
from micromouse.floodfill_by_Max import (
    calculate_distances,
    choose_next_direction
)


# python -m unittest discover -s tests -p "test_known_maze_floodfill.py" -v

class TestKnownMazeFloodFill(unittest.TestCase):

    def setUp(self):
        self.maze = Maze(3, 3)

    def test_floodfill_uses_known_open_passages(self):
        # Create a known path from (0, 0) to (2, 0).
        self.maze.set_wall(0, 0, "E", False)
        self.maze.set_wall(1, 0, "E", False)

        goals = [(2, 0)]

        distances = calculate_distances(self.maze, goals)

        self.assertEqual(distances[0][0], 2)
        self.assertEqual(distances[0][1], 1)
        self.assertEqual(distances[0][2], 0)

        direction = choose_next_direction(
            self.maze,
            distances,
            0, 0,
            "N"
        )

        self.assertEqual(direction, "E")

    def test_unknown_passages_are_not_used(self):
        goals = [(2, 0)]

        distances = calculate_distances(self.maze, goals)

        self.assertEqual(distances[0][0], -1)

        direction = choose_next_direction(
            self.maze,
            distances,
            0, 0,
            "N"
        )

        self.assertIsNone(direction)


if __name__ == "__main__":
    unittest.main()
