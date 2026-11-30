
from micromouse.maze_by_Max import Maze


class Simulator:
    DIRECTIONS = ["N", "E", "S", "W"]

    DX = {"N": 0, "E": 1, "S": 0, "W": -1}
    DY = {"N": -1, "E": 0, "S": 1, "W": 0}

    def __init__(self):
        """Initialize the simulator and maze."""

        self.width = 5
        self.height = 5

        # Create Maze object
        self.maze = Maze(self.width, self.height)

        # Initialize all internal passages as open
        for x in range(self.width):
            for y in range(self.height):
                if x < self.width - 1:
                    self.maze.set_wall(x, y, "E", False)

                if y < self.height - 1:
                    self.maze.set_wall(x, y, "S", False)

        # Robot's starting position
        self.robot_x = 0
        self.robot_y = 0

        # Robot's direction: 0 = North, 1 = East,
        # 2 = South, 3 = West
        self._direction = 0

    def turn_left(self):
        self._direction = (self._direction - 1) % 4

    def turn_right(self):
        self._direction = (self._direction + 1) % 4

    def move_forward(self):
        direction = self.DIRECTIONS[self._direction]

        new_x = self.robot_x + self.DX[direction]
        new_y = self.robot_y + self.DY[direction]

        if self._has_wall(self.robot_x, self.robot_y, direction):
            return False

        self.robot_x = new_x
        self.robot_y = new_y

        return True

    def get_position(self):
        return self.robot_x, self.robot_y

    def get_direction(self):
        return self.DIRECTIONS[self._direction]

    def add_wall(self, x, y, direction):
        """Add a wall to the maze."""

        self.maze.set_wall(x, y, direction, True)

    def remove_wall(self, x, y, direction):
        """Remove a wall and mark the passage as open."""

        self.maze.set_wall(x, y, direction, False)

    def clear_walls(self):
        """Remove all internal walls."""

        for x in range(self.width):
            for y in range(self.height):
                if x < self.width - 1:
                    self.maze.set_wall(x, y, "E", False)

                if y < self.height - 1:
                    self.maze.set_wall(x, y, "S", False)

    def _has_wall(self, x, y, direction):
        """Return True if movement in this direction is blocked."""

        new_x = x + self.DX[direction]
        new_y = y + self.DY[direction]

        # Maze boundaries always block movement
        if not self.maze.is_valid_cell(new_x, new_y):
            return True

        # Only explicitly open passages are traversable
        return self.maze.get_wall(x, y, direction) is not False

    def get_sensor_data(self):
        front_direction = self.DIRECTIONS[self._direction]
        right_direction = self.DIRECTIONS[(self._direction + 1) % 4]
        left_direction = self.DIRECTIONS[(self._direction - 1) % 4]

        return {
            "front": self._has_wall(
                self.robot_x, self.robot_y, front_direction
            ),
            "left": self._has_wall(
                self.robot_x, self.robot_y, left_direction
            ),
            "right": self._has_wall(
                self.robot_x, self.robot_y, right_direction
            )
        }

    def get_robot_state(self):
        return {
            "position": self.get_position(),
            "direction": self.DIRECTIONS[self._direction],
            "sensors": self.get_sensor_data()
        }

    def reset_position(self):
        """Reset robot position without changing direction."""
        self.robot_x = 0
        self.robot_y = 0

    def reset_direction(self):
        """Reset robot direction to North."""
        self._direction = 0

    def reset(self):
        """Reset robot position and direction."""
        self.reset_position()
        self.reset_direction()
