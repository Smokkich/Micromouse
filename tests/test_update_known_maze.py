
import unittest

from sim_main import update_known_maze
from micromouse.maze_by_Max import Maze

# To run the tests:
# python -m unittest discover -s tests -p "test_update_known_maze.py" -v


class TestUpdateKnownMaze(unittest.TestCase):

    def setUp(self):
        self.maze = Maze(5, 5)

    def test_update_when_robot_faces_north(self):
        sensor_data = {
            "left": False,
            "front": True,
            "right": False
        }

        update_known_maze(
            self.maze, 2, 2, "N", sensor_data
        )

        self.assertIs(self.maze.get_wall(2, 2, "W"), False)
        self.assertIs(self.maze.get_wall(2, 2, "N"), True)
        self.assertIs(self.maze.get_wall(2, 2, "E"), False)

    def test_update_when_robot_faces_east(self):
        sensor_data = {
            "left": True,
            "front": False,
            "right": True
        }

        update_known_maze(
            self.maze, 2, 2, "E", sensor_data
        )

        self.assertIs(self.maze.get_wall(2, 2, "N"), True)
        self.assertIs(self.maze.get_wall(2, 2, "E"), False)
        self.assertIs(self.maze.get_wall(2, 2, "S"), True)

    def test_neighbor_cell_is_updated(self):
        sensor_data = {
            "left": False,
            "front": True,
            "right": False
        }

        update_known_maze(
            self.maze, 2, 2, "N", sensor_data
        )

        # The east wall of (2, 2) is also
        # the west wall of (3, 2).
        self.assertIs(self.maze.get_wall(3, 2, "W"), False)

    def test_unknown_walls_remain_unknown(self):
        sensor_data = {
            "left": False,
            "front": True,
            "right": False
        }

        update_known_maze(
            self.maze, 2, 2, "N", sensor_data
        )

        self.assertIsNone(self.maze.get_wall(2, 2, "S"))

    def test_missing_sensor_reading(self):
        sensor_data = {
            "left": False,
            "front": True
        }

        with self.assertRaises(ValueError):
            update_known_maze(
                self.maze, 2, 2, "N", sensor_data
            )

    def test_invalid_sensor_value(self):
        sensor_data = {
            "left": False,
            "front": "wall",
            "right": False
        }

        with self.assertRaises(ValueError):
            update_known_maze(
                self.maze, 2, 2, "N", sensor_data
            )

    def test_invalid_direction(self):
        sensor_data = {
            "left": False,
            "front": True,
            "right": False
        }

        with self.assertRaises(ValueError):
            update_known_maze(
                self.maze, 2, 2, "A", sensor_data
            )


if __name__ == "__main__":
    unittest.main()
