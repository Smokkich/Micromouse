class Simulator:
    DIRECTIONS = ["N", "E", "S", "W"]

    OPPOSITE = {
        "N": "S",
        "E": "W",
        "S": "N",
        "W": "E"
    }

    DX = {"N": 0, "E": 1, "S": 0, "W": -1}
    DY = {"N": -1, "E": 0, "S": 1, "W": 0}

    def __init__(self):
        # Maze dimansions
        self.width = 5
        self.height = 5

        # Robot's starting position
        self.robot_x = 0
        self.robot_y = 0

        # Robot's direction: 0 = North, 1 = East, 2 = South, 3 = West
        self._direction = 0

        # Walls for each cell
        self.walls = {
            (x, y): set()
            for x in range(self.width)
            for y in range(self.height)
        }

        # Add some walls to the maze
        # self.add_wall(1, 0, "E")
        # self.add_wall(2, 0, "S")
        # self.add_wall(2, 1, "W")

    def turn_left(self):
        self._direction = (self._direction - 1) % 4

    def turn_right(self):
        self._direction = (self._direction + 1) % 4

    def move_forward(self):

        direction = self.DIRECTIONS[self._direction]

        new_x = self.robot_x + self.DX[direction]
        new_y = self.robot_y + self.DY[direction]

        # Check maze boundaries
        if self._has_wall(self.robot_x, self.robot_y, direction):
            return False

        # Move robot
        self.robot_x = new_x
        self.robot_y = new_y

        return True

    def get_position(self):
        return self.robot_x, self.robot_y

    def get_direction(self):
        return self.DIRECTIONS[self._direction]

    def add_wall(self, x, y, direction):

        if direction not in self.DIRECTIONS:
            raise ValueError("Invalid wall direction")

        if not (0 <= x < self.width and 0 <= y < self.height):
            raise ValueError("Invalid wall coordinates")

        # Add wall to current cell
        self.walls[(x, y)].add(direction)

        # Find neighboring cell

        nx = x + self.DX[direction]
        ny = y + self.DY[direction]

        # Add the same wall to the neighboring cell
        if 0 <= nx < self.width and 0 <= ny < self.height:
            self.walls[(nx, ny)].add(self.OPPOSITE[direction])

    def remove_wall(self, x, y, direction):

        if direction not in self.DIRECTIONS:
            raise ValueError("Invalid wall direction")

        if not (0 <= x < self.width and 0 <= y < self.height):
            raise ValueError("Invalid wall coordinates")

        # Remove wall to current cell
        self.walls[(x, y)].discard(direction)

        # Find neighboring cell
        nx = x + self.DX[direction]
        ny = y + self.DY[direction]

        # Remove the same wall to the neighboring cell
        if 0 <= nx < self.width and 0 <= ny < self.height:
            self.walls[(nx, ny)].discard(self.OPPOSITE[direction])

    
    def clear_walls(self):
        """Remove all internal walls from the maze."""

        for cell_walls in self.walls.values():
            cell_walls.clear()


    def _has_wall(self, x, y, direction):

        new_x = x + self.DX[direction]
        new_y = y + self.DY[direction]

        # Check maze boundaries
        if not (0 <= new_x < self.width and 0 <= new_y < self.height):
            return True

        # Check internal walls
        return direction in self.walls[(x, y)]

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
