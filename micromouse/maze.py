"""Maze storage: walls, visited cells and neighbor queries.

Conventions (see team documentation, section 3):
    * Coordinates are (x, y); (0, 0) is the top-left corner,
      x grows to the right, y grows downwards.
    * Directions are "N", "E", "S", "W". North means y - 1.
    * Wall state: True = wall, False = open, None = unknown.

Only the standard library is used, so the module also works in MicroPython.
"""

NORTH = "N"
EAST = "E"
SOUTH = "S"
WEST = "W"

DIRECTIONS = ["N", "E", "S", "W"]

# Coordinate shift when moving one cell in a direction.
DELTAS = {
    "N": (0, -1),
    "E": (1, 0),
    "S": (0, 1),
    "W": (-1, 0),
}

OPPOSITE = {"N": "S", "E": "W", "S": "N", "W": "E"}


class Maze:
    """Grid maze with consistent walls between neighboring cells.

    The outer border is always walled. Every inner wall starts as None
    (unknown). Setting a wall on one side of a cell also sets it on the
    facing side of the neighbor, so the two cells never disagree.
    """

    def __init__(self, width, height):
        """Create a maze with the given dimensions.

        Args:
            width: Number of columns (x), at least 1.
            height: Number of rows (y), at least 1.
        """
        if width < 1 or height < 1:
            raise ValueError("maze size must be at least 1x1")
        self.width = width
        self.height = height
        # _walls[y][x][direction_index] -> True / False / None
        self._walls = [
            [[None, None, None, None] for _ in range(width)]
            for _ in range(height)
        ]
        self._visited = [[False] * width for _ in range(height)]
        self._close_border()

    def _close_border(self):
        """Mark the outer border of the maze as walls."""
        for x in range(self.width):
            self._walls[0][x][0] = True                   # north edge
            self._walls[self.height - 1][x][2] = True     # south edge
        for y in range(self.height):
            self._walls[y][self.width - 1][1] = True      # east edge
            self._walls[y][0][3] = True                   # west edge

    @staticmethod
    def _check_direction(direction):
        """Raise ValueError if direction is not "N", "E", "S" or "W"."""
        if direction not in DELTAS:
            raise ValueError("invalid direction: %r" % (direction,))

    def _check_cell(self, x, y):
        """Raise ValueError if (x, y) is outside the maze."""
        if not self.is_valid_cell(x, y):
            raise ValueError("cell (%r, %r) is outside the maze" % (x, y))

    def is_valid_cell(self, x, y):
        """Return True if coordinates are inside the maze."""
        return 0 <= x < self.width and 0 <= y < self.height

    def set_wall(self, x, y, direction, exists):
        """Set wall state on one side of a cell (and on the neighbor's side).

        Args:
            x, y: Cell coordinates.
            direction: Side of the cell: "N", "E", "S" or "W".
            exists: True (wall), False (open) or None (unknown).

        Raises:
            ValueError: Invalid cell, direction or state, or an attempt
                to open / forget a wall on the outer border.
        """
        self._check_cell(x, y)
        self._check_direction(direction)
        if exists is not True and exists is not False and exists is not None:
            raise ValueError("wall state must be True, False or None")

        dx, dy = DELTAS[direction]
        nx, ny = x + dx, y + dy
        if not self.is_valid_cell(nx, ny):
            if exists is not True:
                raise ValueError("outer border walls cannot be removed")
            return  # border is already a wall

        index = DIRECTIONS.index(direction)
        opposite_index = DIRECTIONS.index(OPPOSITE[direction])
        self._walls[y][x][index] = exists
        self._walls[ny][nx][opposite_index] = exists

    def get_wall(self, x, y, direction):
        """Return wall state on one side of a cell: True, False or None.

        Raises:
            ValueError: Invalid cell or direction.
        """
        self._check_cell(x, y)
        self._check_direction(direction)
        return self._walls[y][x][DIRECTIONS.index(direction)]

    def get_neighbors(self, x, y, unknown_as_open=False):
        """Return accessible neighboring cells as a list of (x, y).

        A neighbor is accessible only if the wall between the cells is
        known to be open (False). Unknown walls (None) are NOT passable
        unless unknown_as_open=True (used only for exploration planning).
        The order follows DIRECTIONS: N, E, S, W.
        """
        self._check_cell(x, y)
        result = []
        for direction in DIRECTIONS:
            wall = self._walls[y][x][DIRECTIONS.index(direction)]
            if wall is False or (wall is None and unknown_as_open):
                dx, dy = DELTAS[direction]
                result.append((x + dx, y + dy))
        return result

    def mark_visited(self, x, y):
        """Remember that the robot has been in cell (x, y)."""
        self._check_cell(x, y)
        self._visited[y][x] = True

    def is_visited(self, x, y):
        """Return True if cell (x, y) was marked as visited."""
        self._check_cell(x, y)
        return self._visited[y][x]