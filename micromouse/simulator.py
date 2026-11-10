class Simulator:
    def __init__(self):
        # Maze dimansions
        self.width = 5
        self.height = 5

        # Robot's starting position
        self.robot_x = 0
        self.robot_y = 0

        # Robot's direction: 0 = North, 1 = East, 2 = South, 3 = West
        self.direction = 0

        # Walls for each cell
        self.walls = {
            (x, y): set()
            for x in range(self.width)
            for y in range(self.height)
        }

        # Add some walls to the maze
        self.add_wall(1, 0, "E")
        self.add_wall(2, 0, "S")
        self.add_wall(2, 1, "W")

    def turn_left(self):
        self.direction = (self.direction - 1) % 4

    def turn_right(self):
        self.direction = (self.direction + 1) % 4

    def move_forward(self):
        directions = ["N", "E", "S", "W"]

        dx = [0, 1, 0, -1]
        dy = [-1, 0, 1, 0]

        direction = directions[self.direction]

        new_x = self.robot_x + dx[self.direction]
        new_y = self.robot_y + dy[self.direction]

        # Check maze boundaries
        if not (0 <= new_x < self.width and 0 <= new_y < self.height):
            return False

        if direction in self.walls[(self.robot_x, self.robot_y)]:
            return False

        # Move robot
        self.robot_x = new_x
        self.robot_y = new_y

        return True

    def get_position(self):
        return self.robot_x, self.robot_y

    def add_wall(self, x, y, direction):
        directions = ["N", "E", "S", "W"]
        opposite = {
            "N": "S",
            "E": "W",
            "S": "N",
            "W": "E"
        }

        if direction not in directions:
            raise ValueError("Invalid wall direction")

        if not (0 <= x < self.width and 0 <= y < self.height):
            raise ValueError("Invalid wall coordinates")

        # Add wall to current cell
        self.walls[(x, y)].add(direction)

        # Find neighboring cell
        dx = {"N": 0, "E": 1, "S": 0, "W": -1}
        dy = {"N": -1, "E": 0, "S": 1, "W": 0}

        nx = x + dx[direction]
        ny = y + dy[direction]

        # Add the same wall to the neighboring cell
        if 0 <= nx < self.width and 0 <= ny < self.height:
            self.walls[(nx, ny)].add(opposite[direction])

    def remove_wall(self, x, y, direction):
        directions = ["N", "E", "S", "W"]
        opposite = {
            "N": "S",
            "E": "W",
            "S": "N",
            "W": "E"
        }

        if direction not in directions:
            raise ValueError("Invalid wall direction")

        if not (0 <= x < self.width and 0 <= y < self.height):
            raise ValueError("Invalid wall coordinates")

        # Remove wall to current cell
        self.walls[(x, y)].discard(direction)

        # Find neighboring cell
        dx = {"N": 0, "E": 1, "S": 0, "W": -1}
        dy = {"N": -1, "E": 0, "S": 1, "W": 0}

        nx = x + dx[direction]
        ny = y + dy[direction]

        # Remove the same wall to the neighboring cell
        if 0 <= nx < self.width and 0 <= ny < self.height:
            self.walls[(nx, ny)].discard(opposite[direction])


    def _has_wall(self, x, y, direction):
        dx = {"N": 0, "E": 1, "S": 0, "W": -1}
        dy = {"N": -1, "E": 0, "S": 1, "W": 0}

        new_x = x + dx[direction]
        new_y = y + dy[direction]

        # Check maze boundaries
        if not (0 <= new_x < self.width and 0 <= new_y < self.height):
            return True

        # Check internal walls
        return direction in self.walls[(x, y)]

    def get_sensor_data(self):
        directions = ["N", "E", "S", "W"]

        front_direction = directions[self.direction]
        right_direction = directions[(self.direction + 1) % 4]
        left_direction = directions[(self.direction - 1) % 4]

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
            "direction": self.direction,
            "sensors": self.get_sensor_data()
        }

    def reset(self):
        self.robot_x = 0
        self.robot_y = 0
        self.direction = 0      