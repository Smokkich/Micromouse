
import unittest
from micromouse_sim.simulator import Simulator


# To run the tests:
# python -m unittest discover -s tests -p "test_*.py" -v


class TestSimulator(unittest.TestCase):

    def setUp(self):
        # Create a new Simulator instance before each test.
        self.sim = Simulator()

    def test_initial_position(self):
        # Check that the robot starts at coordinates (0, 0).
        self.assertEqual(self.sim.get_position(), (0, 0))

    def test_initial_direction(self):
        # Check that the robot initially faces North.
        self.assertEqual(self.sim.get_direction(), "N")

    def test_turn_right(self):
        # Check that turning right changes the direction from North to East.
        self.sim.turn_right()
        self.assertEqual(self.sim.get_direction(), "E")

    def test_turn_left(self):
        # Check that turning left changes the direction from North to West.
        self.sim.turn_left()
        self.assertEqual(self.sim.get_direction(), "W")

    def test_move_forward(self):
        # Check that the robot moves one cell forward when the path is clear.
        self.sim.turn_right()
        result = self.sim.move_forward()

        self.assertTrue(result)
        self.assertEqual(self.sim.get_position(), (1, 0))

    def test_wall_collision(self):
        self.sim.add_wall(1, 0, "E")

        self.sim.turn_right()
        self.sim.move_forward()
        result = self.sim.move_forward()

        self.assertFalse(result)
        self.assertEqual(self.sim.get_position(), (1, 0))

    def test_boundary_collision(self):
        # Check that the robot cannot move outside the maze boundaries.
        result = self.sim.move_forward()

        self.assertFalse(result)
        self.assertEqual(self.sim.get_position(), (0, 0))

    def test_reset(self):
        # Check that reset() returns the robot to its starting state.
        self.sim.turn_right()
        self.sim.move_forward()
        self.sim.turn_right()
        self.sim.reset()

        self.assertEqual(self.sim.get_position(), (0, 0))
        self.assertEqual(self.sim.get_direction(), "N")

    def test_sensor_data(self):
        # Check that sensor data contains front, left, and right readings.
        sensors = self.sim.get_sensor_data()

        self.assertEqual(
            set(sensors.keys()),
            {"front", "left", "right"}
        )

        for value in sensors.values():
            self.assertIsInstance(value, bool)

    def test_add_wall(self):
        # Check that adding a wall updates both adjacent cells.
        self.sim.add_wall(3, 3, "E")

        self.assertIs(self.sim.maze.get_wall(3, 3, "E"), True)
        self.assertIs(self.sim.maze.get_wall(4, 3, "W"), True)

    def test_remove_wall(self):
        # Check that removing a wall updates both adjacent cells.
        self.sim.add_wall(3, 3, "E")
        self.sim.remove_wall(3, 3, "E")

        self.assertIs(self.sim.maze.get_wall(3, 3, "E"), False)
        self.assertIs(self.sim.maze.get_wall(4, 3, "W"), False)

    def test_add_wall_invalid_coordinates(self):
        # Check that add_wall() raises ValueError for invalid coordinates.
        with self.assertRaises(ValueError):
            self.sim.add_wall(5, 5, "N")

    def test_add_wall_invalid_direction(self):
        # Check that add_wall() raises ValueError for an invalid direction.
        with self.assertRaises(ValueError):
            self.sim.add_wall(2, 2, "X")

    def test_get_robot_state(self):
        # Check that get_robot_state() returns all required information.
        state = self.sim.get_robot_state()

        self.assertIsInstance(state, dict)

        self.assertIn("position", state)
        self.assertIn("direction", state)
        self.assertIn("sensors", state)

        self.assertEqual(state["position"], (0, 0))
        self.assertEqual(state["direction"], "N")

    def test_reset_preserves_walls(self):
        # Check that resetting the robot does not remove existing maze walls.
        self.sim.add_wall(3, 3, "E")

        self.sim.turn_right()
        self.sim.move_forward()
        self.sim.reset()

        self.assertEqual(self.sim.get_position(), (0, 0))
        self.assertEqual(self.sim.get_direction(), "N")

        self.assertIs(self.sim.maze.get_wall(3, 3, "E"), True)
        self.assertIs(self.sim.maze.get_wall(4, 3, "W"), True)

    def test_remove_wall_invalid_coordinates(self):
        # Check that remove_wall() raises ValueError for invalid coordinates.
        with self.assertRaises(ValueError):
            self.sim.remove_wall(5, 5, "N")

    def test_remove_wall_invalid_direction(self):
        # Check that remove_wall() raises ValueError for an invalid direction.
        with self.assertRaises(ValueError):
            self.sim.remove_wall(2, 2, "X")

    def test_get_direction(self):
        # Check that get_direction() returns a string.
        self.assertEqual(self.sim.get_direction(), "N")

    def test_get_direction_after_turn_right(self):
        # Check that turning right changes the direction to East.
        self.sim.turn_right()
        self.assertEqual(self.sim.get_direction(), "E")

    def test_get_direction_after_turn_left(self):
        # Check that turning left changes the direction to West.
        self.sim.turn_left()
        self.assertEqual(self.sim.get_direction(), "W")

    def test_direction_in_robot_state(self):
        # Check that robot state contains the correct direction.
        state = self.sim.get_robot_state()
        self.assertEqual(state["direction"], "N")

    def test_direction_after_four_right_turns(self):
        # Check that four right turns return the robot to North.
        for _ in range(4):
            self.sim.turn_right()

        self.assertEqual(self.sim.get_direction(), "N")

    def test_direction_after_four_left_turns(self):
        # Check that four left turns return the robot to North.
        for _ in range(4):
            self.sim.turn_left()

        self.assertEqual(self.sim.get_direction(), "N")

    def test_robot_state_returns_string_direction(self):
        # Check that the direction in robot state is a string.
        state = self.sim.get_robot_state()

        self.assertIsInstance(state["direction"], str)
        self.assertEqual(state["direction"], "N")


if __name__ == "__main__":
    unittest.main()


