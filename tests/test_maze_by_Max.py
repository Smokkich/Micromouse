import unittest
from micromouse.maze_by_Max import Maze

# To run the tests:
#python -m unittest discover -s tests -p "test_maze_by_Max.py" -v


class TestMaze(unittest.TestCase):

    def test_is_valid_cell(self):
        maze = Maze(5, 5)
        self.assertTrue(maze.is_valid_cell(0, 0))
        self.assertTrue(maze.is_valid_cell(0, 0))   # True
        self.assertTrue(maze.is_valid_cell(4, 4))   # True
        self.assertFalse(maze.is_valid_cell(5, 0))   # False
        self.assertFalse(maze.is_valid_cell(-1, 2))  # False

    def test_get_wall_initial_state(self):
        maze = Maze(5, 5)

        self.assertIsNone(maze.get_wall(0, 0, "N"))
        self.assertIsNone(maze.get_wall(2, 3, "E"))
        self.assertIsNone(maze.get_wall(4, 4, "S"))


    def test_get_wall_after_setting(self):
        maze = Maze(5, 5)

        maze.walls[(0, 0)]["E"] = True
        maze.walls[(1, 1)]["N"] = False

        self.assertIs(maze.get_wall(0, 0, "E"), True)
        self.assertIs(maze.get_wall(1, 1, "N"), False)


    def test_get_wall_invalid_cell(self):
        maze = Maze(5, 5)

        with self.assertRaises(ValueError):
            maze.get_wall(-1, 0, "N")

        with self.assertRaises(ValueError):
            maze.get_wall(5, 0, "N")


    def test_get_wall_invalid_direction(self):
        maze = Maze(5, 5)

        with self.assertRaises(ValueError):
            maze.get_wall(0, 0, "X")

    def test_set_wall_invalid_state(self):
        maze = Maze(5, 5)

        for state in (1, 0, "True", "False", "invalid"):
            with self.subTest(state=state):
                with self.assertRaises(ValueError):
                    maze.set_wall(1, 2, "E", state)

    def test_set_wall_updates_neighbor_for_all_states(self):
        maze = Maze(5, 5)

        for state in (True, False, None):
            maze.set_wall(1, 2, "E", state)

            self.assertIs(maze.get_wall(1, 2, "E"), state)
            self.assertIs(maze.get_wall(2, 2, "W"), state)

    def test_set_wall_symmetry_all_directions(self):
        maze = Maze(5, 5)

        cases = [
            (2, 2, "N", 2, 1, "S"),
            (2, 2, "E", 3, 2, "W"),
            (2, 2, "S", 2, 3, "N"),
            (2, 2, "W", 1, 2, "E")
        ]

        for x, y, direction, nx, ny, opposite in cases:
            with self.subTest(direction=direction):
                maze.set_wall(x, y, direction, True)
                self.assertIs(maze.get_wall(nx, ny, opposite), True)


    def test_set_wall_boundary_does_not_update_outside(self):
        maze = Maze(5, 5)

        maze.set_wall(0, 0, "N", True)

        self.assertIs(maze.get_wall(0, 0, "N"), True)

    def test_get_neighbors_all_open(self):
        maze = Maze(3, 3)

        maze.set_wall(1, 1, "N", False)
        maze.set_wall(1, 1, "E", False)
        maze.set_wall(1, 1, "S", False)
        maze.set_wall(1, 1, "W", False)

        result = maze.get_neighbors(1, 1)

        expected = [(1, 0), (2, 1), (1, 2), (0, 1)]

        self.assertEqual(set(result), set(expected))


    def test_get_neighbors_all_unknown(self):
        maze = Maze(3, 3)

        self.assertEqual(maze.get_neighbors(1, 1), [])


    def test_get_neighbors_with_walls(self):
        maze = Maze(3, 3)

        maze.set_wall(1, 1, "N", False)
        maze.set_wall(1, 1, "E", True)
        maze.set_wall(1, 1, "S", False)
        maze.set_wall(1, 1, "W", True)

        result = maze.get_neighbors(1, 1)

        expected = [(1, 0), (1, 2)]

        self.assertEqual(set(result), set(expected))


    def test_get_neighbors_boundary(self):
        maze = Maze(3, 3)

        maze.set_wall(0, 0, "E", False)
        maze.set_wall(0, 0, "S", False)

        result = maze.get_neighbors(0, 0)

        expected = [(1, 0), (0, 1)]

        self.assertEqual(set(result), set(expected))


    def test_get_neighbors_invalid_cell(self):
        maze = Maze(3, 3)

        with self.assertRaises(ValueError):
            maze.get_neighbors(-1, 0)