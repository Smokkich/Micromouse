"""Maze representation and wall information.

Coordinates use (x, y), with (0, 0) in the top-left corner.
Directions: "N", "E", "S", "W".
Wall states: True = wall, False = open passage, None = unknown.
"""

DIRECTIONS = ("N", "E", "S", "W")
OPPOSITE_DIRECTION = {"N": "S", "E": "W", "S": "N", "W": "E"}


class Maze:
    def __init__(self, width, height):
        """Create a maze with the given dimensions."""
        pass

    def set_wall(self, x, y, direction, exists):
        """Set wall state: True, False or None."""
        pass

    def get_wall(self, x, y, direction):
        """Return wall state: True, False or None."""
        pass

    def get_neighbors(self, x, y):
        """Return accessible neighboring cells."""
        pass

    def is_valid_cell(self, x, y):
        """Return True if coordinates are inside the maze."""
        pass
