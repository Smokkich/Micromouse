
import unittest
from micromouse.maze_by_Max import Maze
from micromouse.floodfill_by_Max import calculate_distances, choose_next_direction

# To run the tests:
# python -m unittest discover -s tests -p "test_floodfill_integration.py" -v


class TestFloodFillIntegration(unittest.TestCase):
    def make_open_maze(self, width, height):
        maze = Maze(width, height)
        for y in range(height):
            for x in range(width - 1):
                maze.set_wall(x, y, "E", False)
        for y in range(height - 1):
            for x in range(width):
                maze.set_wall(x, y, "S", False)
        return maze

    def test_5x5_distances_to_center(self):
        maze = self.make_open_maze(5, 5)
        distances = calculate_distances(maze, [(2, 2)])
        expected = [
            [4, 3, 2, 3, 4],
            [3, 2, 1, 2, 3],
            [2, 1, 0, 1, 2],
            [3, 2, 1, 2, 3],
            [4, 3, 2, 3, 4],
        ]
        self.assertEqual(distances, expected)

    def test_robot_at_corner_selects_open_route_to_center(self):
        maze = self.make_open_maze(5, 5)
        distances = calculate_distances(maze, [(2, 2)])
        direction = choose_next_direction(maze, distances, 0, 0, "N")
        self.assertIn(direction, {"E", "S"})
        self.assertEqual(distances[0][0] - distances[0][1], 1)  # east neighbor
        self.assertEqual(distances[1][0] + 1, distances[0][0])  # south neighbor

    def test_robot_prefers_forward_when_it_is_a_shortest_route(self):
        maze = self.make_open_maze(5, 5)
        distances = calculate_distances(maze, [(2, 2)])
        direction = choose_next_direction(maze, distances, 0, 2, "E")
        self.assertEqual(direction, "E")

    def test_direction_does_not_cross_a_wall(self):
        maze = self.make_open_maze(3, 3)
        maze.set_wall(1, 1, "E", True)
        distances = calculate_distances(maze, [(2, 1)])
        direction = choose_next_direction(maze, distances, 1, 1, "N")
        self.assertNotEqual(direction, "E")


if __name__ == "__main__":
    unittest.main()
