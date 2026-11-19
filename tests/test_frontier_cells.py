import unittest

from micromouse.maze_by_Max import Maze
from main import find_frontier_cells

# To run the tests:
# python -m unittest discover -s tests -p "test_frontier_cells.py" -v


class TestFrontierCells(unittest.TestCase):

    def test_all_passages_unknown(self):
        maze = Maze(3, 3)

        result = find_frontier_cells(maze, 1, 1)

        self.assertEqual(result, [(1, 1)])

    def test_no_unknown_passages(self):
        maze = Maze(2, 2)

        # Mark all internal passages as open.
        for y in range(2):
            for x in range(2):
                for direction in ["N", "E", "S", "W"]:
                    dx = {"N": 0, "E": 1, "S": 0, "W": -1}[direction]
                    dy = {"N": -1, "E": 0, "S": 1, "W": 0}[direction]

                    nx, ny = x + dx, y + dy

                    if maze.is_valid_cell(nx, ny):
                        maze.set_wall(x, y, direction, False)

        result = find_frontier_cells(maze, 0, 0)

        self.assertEqual(result, [])

    def test_unreachable_cells_are_not_frontiers(self):
        maze = Maze(3, 3)

        # Block all passages from the starting cell.
        for direction in ["N", "E", "S", "W"]:
            dx = {"N": 0, "E": 1, "S": 0, "W": -1}[direction]
            dy = {"N": -1, "E": 0, "S": 1, "W": 0}[direction]

            nx, ny = dx, dy

            if maze.is_valid_cell(nx, ny):
                maze.set_wall(0, 0, direction, True)

        result = find_frontier_cells(maze, 0, 0)

        self.assertEqual(result, [])


if __name__ == "__main__":
    unittest.main()