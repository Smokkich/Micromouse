import unittest

from micromouse.maze_by_Max import Maze
from micromouse.floodfill_by_Max import (
    calculate_distances,
    choose_next_direction
)

# To run the tests:
# python -m unittest discover -s tests -p "test_floodfill_by_Max.py" -v



class TestCalculateDistances(unittest.TestCase):

    def test_goal_distance_is_zero(self):
        """Goal cell should have distance 0."""
        maze = Maze(3, 3)

        distances = calculate_distances(maze, [(1, 1)])

        self.assertEqual(distances[1][1], 0)

    def test_fully_open_maze(self):
        """Check distances in a fully open 3x3 maze."""
        maze = Maze(3, 3)

        # Open all horizontal passages
        for y in range(maze.height):
            for x in range(maze.width - 1):
                maze.set_wall(x, y, "E", False)

        # Open all vertical passages
        for y in range(maze.height - 1):
            for x in range(maze.width):
                maze.set_wall(x, y, "S", False)

        distances = calculate_distances(maze, [(1, 1)])

        self.assertEqual(distances[1][1], 0)
        self.assertEqual(distances[1][0], 1)
        self.assertEqual(distances[1][2], 1)
        self.assertEqual(distances[0][1], 1)
        self.assertEqual(distances[2][1], 1)
        self.assertEqual(distances[0][0], 2)
        self.assertEqual(distances[0][2], 2)
        self.assertEqual(distances[2][0], 2)
        self.assertEqual(distances[2][2], 2)

    def test_unknown_passages_are_not_accessible(self):
        """Unknown passages should not be treated as open."""
        maze = Maze(3, 3)

        distances = calculate_distances(maze, [(1, 1)])

        self.assertEqual(distances[1][1], 0)

        for y in range(maze.height):
            for x in range(maze.width):
                if (x, y) != (1, 1):
                    self.assertEqual(distances[y][x], -1)

    def test_multiple_goals(self):
        """Distances should be calculated to the nearest goal."""
        maze = Maze(5, 1)

        # Open all passages
        for x in range(maze.width - 1):
            maze.set_wall(x, 0, "E", False)

        distances = calculate_distances(maze, [(0, 0), (4, 0)])

        self.assertEqual(distances[0][0], 0)
        self.assertEqual(distances[0][4], 0)
        self.assertEqual(distances[0][1], 1)
        self.assertEqual(distances[0][3], 1)
        self.assertEqual(distances[0][2], 2)

    def test_wall_and_detour(self):
        """BFS should find a detour around a wall."""
        maze = Maze(3, 2)

        # Open all passages
        for y in range(maze.height):
            for x in range(maze.width - 1):
                maze.set_wall(x, y, "E", False)

        for y in range(maze.height - 1):
            for x in range(maze.width):
                maze.set_wall(x, y, "S", False)

        # Add a wall between (0, 0) and (1, 0)
        maze.set_wall(0, 0, "E", True)

        distances = calculate_distances(maze, [(1, 0)])

        # Direct passage is blocked
        self.assertEqual(maze.get_wall(0, 0, "E"), True)

        # BFS must go around the wall:
        # (0, 0) -> (0, 1) -> (1, 1) -> (1, 0)
        self.assertEqual(distances[0][1], 0)
        self.assertEqual(distances[1][0], 2)
        self.assertEqual(distances[1][1], 1)
        self.assertEqual(distances[0][0], 3)



class TestChooseNextDirection(unittest.TestCase):

    def test_choose_neighbor_with_smallest_distance(self):
        maze = Maze(3, 3)

        maze.set_wall(1, 1, "N", False)
        maze.set_wall(1, 1, "E", False)
        maze.set_wall(1, 1, "S", False)

        distances = [
            [5, 2, 5],
            [5, 4, 1],
            [5, 3, 5]
        ]

        result = choose_next_direction(
            maze, distances, 1, 1, "N"
        )

        self.assertEqual(result, "E")

    def test_ignore_unreachable_neighbors(self):
        maze = Maze(3, 3)

        maze.set_wall(1, 1, "N", False)
        maze.set_wall(1, 1, "E", False)

        distances = [
            [5, -1, 5],
            [5, 4, 2],
            [5, 5, 5]
        ]

        result = choose_next_direction(
            maze, distances, 1, 1, "N"
        )

        self.assertEqual(result, "E")

    def test_choose_direction_with_fewest_turns(self):
        maze = Maze(3, 3)

        maze.set_wall(1, 1, "N", False)
        maze.set_wall(1, 1, "E", False)

        distances = [
            [5, 2, 5],
            [5, 4, 2],
            [5, 5, 5]
        ]

        result = choose_next_direction(
            maze, distances, 1, 1, "E"
        )

        self.assertEqual(result, "E")

    def test_tie_breaker_prefers_smaller_turn(self):
        maze = Maze(3, 3)

        maze.set_wall(1, 1, "N", False)
        maze.set_wall(1, 1, "E", False)

        distances = [
            [5, 2, 5],
            [5, 4, 2],
            [5, 5, 5]
        ]

        result = choose_next_direction(
            maze, distances, 1, 1, "N"
        )

        self.assertEqual(result, "N")

    def test_no_safe_neighbors(self):
        maze = Maze(3, 3)

        distances = [
            [5, 5, 5],
            [5, 4, 5],
            [5, 5, 5]
        ]

        result = choose_next_direction(
            maze, distances, 1, 1, "N"
        )

        self.assertIsNone(result)

    def test_all_neighbors_unreachable(self):
        maze = Maze(3, 3)

        maze.set_wall(1, 1, "N", False)
        maze.set_wall(1, 1, "E", False)

        distances = [
            [5, -1, 5],
            [5, 4, -1],
            [5, 5, 5]
        ]

        result = choose_next_direction(
            maze, distances, 1, 1, "N"
        )

        self.assertIsNone(result)


if __name__ == "__main__":
    unittest.main()
