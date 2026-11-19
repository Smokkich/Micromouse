
import unittest

from micromouse.localization_by_Max import (
    get_relative_direction,
    update_position
)


# To run the tests:
# python -m unittest discover -s tests -p "test_localization_by_Max.py" -v

class TestGetRelativeDirection(unittest.TestCase):

    def test_north(self):
        self.assertEqual(get_relative_direction("N", "left"), "W")
        self.assertEqual(get_relative_direction("N", "front"), "N")
        self.assertEqual(get_relative_direction("N", "right"), "E")

    def test_east(self):
        self.assertEqual(get_relative_direction("E", "left"), "N")
        self.assertEqual(get_relative_direction("E", "front"), "E")
        self.assertEqual(get_relative_direction("E", "right"), "S")

    def test_south(self):
        self.assertEqual(get_relative_direction("S", "left"), "E")
        self.assertEqual(get_relative_direction("S", "front"), "S")
        self.assertEqual(get_relative_direction("S", "right"), "W")

    def test_west(self):
        self.assertEqual(get_relative_direction("W", "left"), "S")
        self.assertEqual(get_relative_direction("W", "front"), "W")
        self.assertEqual(get_relative_direction("W", "right"), "N")

    def test_invalid_direction(self):
        with self.assertRaises(ValueError):
            get_relative_direction("A", "front")

    def test_invalid_sensor_position(self):
        with self.assertRaises(ValueError):
            get_relative_direction("N", "back")


class TestUpdatePosition(unittest.TestCase):

    def test_move_north(self):
        self.assertEqual(
            update_position(2, 2, "N", "move_forward"),
            (2, 1, "N")
        )

    def test_move_east(self):
        self.assertEqual(
            update_position(2, 2, "E", "move_forward"),
            (3, 2, "E")
        )

    def test_move_south(self):
        self.assertEqual(
            update_position(2, 2, "S", "move_forward"),
            (2, 3, "S")
        )

    def test_move_west(self):
        self.assertEqual(
            update_position(2, 2, "W", "move_forward"),
            (1, 2, "W")
        )

    def test_turn_left(self):
        self.assertEqual(
            update_position(2, 2, "N", "turn_left"),
            (2, 2, "W")
        )

    def test_turn_right(self):
        self.assertEqual(
            update_position(2, 2, "N", "turn_right"),
            (2, 2, "E")
        )

    def test_turn_around(self):
        self.assertEqual(
            update_position(2, 2, "N", "turn_around"),
            (2, 2, "S")
        )

    def test_multiple_turns(self):
        self.assertEqual(
            update_position(2, 2, "W", "turn_right"),
            (2, 2, "N")
        )

    def test_invalid_direction(self):
        with self.assertRaises(ValueError):
            update_position(2, 2, "A", "move_forward")

    def test_invalid_movement(self):
        with self.assertRaises(ValueError):
            update_position(2, 2, "N", "jump")


if __name__ == "__main__":
    unittest.main()
