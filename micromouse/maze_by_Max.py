"""Maze representation and wall information.

Coordinates use (x, y), with (0, 0) in the top-left corner.
Directions: "N", "E", "S", "W".
Wall states: True = wall, False = open passage, None = unknown.
"""
DIRECTIONS = ("N", "E", "S", "W")
OPPOSITE_DIRECTION = {"N": "S", "E": "W", "S": "N", "W": "E"}
DX = {
    "N": 0,
    "E": 1,
    "S": 0,
    "W": -1
}

DY = {
    "N": -1,
    "E": 0,
    "S": 1,
    "W": 0
}

class Maze:
    def __init__(self, width, height):
        """Create a maze with the given dimensions."""

        self.width = width
        self.height = height

        self.walls = {
            (x, y): {
                direction: None
                for direction in DIRECTIONS
            }
            for x in range(self.width)
            for y in range(self.height)
        }

    def set_wall(self, x, y, direction, exists):
        """Set wall state: True, False or None."""

        if direction not in DIRECTIONS:
            raise ValueError("Invalid wall direction")
        
        if not self.is_valid_cell(x, y):
            raise ValueError("Invalid wall coordinates")

        if exists is not True and exists is not False and exists is not None:
            raise ValueError("Invalid wall state")

        # Add wall to current cell
        self.walls[(x, y)][direction] = exists

        # Find neighboring cell
        nx = x + DX[direction]
        ny = y + DY[direction]

        # Add the same wall to the neighboring cell
        if 0 <= nx < self.width and 0 <= ny < self.height:
            self.walls[(nx, ny)][OPPOSITE_DIRECTION[direction]] = exists

    def get_wall(self, x, y, direction):
        """Return wall state: True, False or None."""

        if direction not in DIRECTIONS:
            raise ValueError("Invalid wall direction")

        if not self.is_valid_cell(x, y):
            raise ValueError("Invalid wall coordinates")

        return self.walls[(x, y)][direction]

    def get_neighbors(self, x, y):
        """Return accessible neighboring cells."""

        if not self.is_valid_cell(x, y):
            raise ValueError("Invalid cell coordinates")

        neighbors = []

        for direction in DIRECTIONS:
            nx = x + DX[direction]
            ny = y + DY[direction]

            if 0 <= nx < self.width and 0 <= ny < self.height:
                if self.get_wall(x, y, direction) is False:
                    neighbors.append((nx, ny))

        return neighbors



    def is_valid_cell(self, x, y):
        """Return True if coordinates are inside the maze."""

        return 0 <= x < self.width and 0 <= y < self.height
