"""Maze and robot visualization interface."""

import pygame
from micromouse.ui import UI


class Visualization:
    def __init__(
        self,
        simulator,
        known_maze,
        update_known_maze_callback=None,
        choose_exploration_direction_callback=None
    ):
        self.simulator = simulator
        self.known_maze = known_maze

        self.update_known_maze_callback = update_known_maze_callback
        self.choose_exploration_direction_callback = (
            choose_exploration_direction_callback
        )

        # Cells already visited by the robot.
        self.visited_cells = {
            self.simulator.get_position()
        }

        # Indicates whether autonomous exploration is complete.
        self.autonomous_finished = False

        self.cell_size = 70
        self.map_gap = 30
        self.map_top = 35

        self.maze_width = simulator.width * self.cell_size
        self.maze_height = simulator.height * self.cell_size

        self.maps_area_width = (
            self.maze_width * 2 + self.map_gap
        )

        self.panel_top = self.map_top + self.maze_height + 20
        self.panel_height = 250

        self.window_width = self.maps_area_width
        self.window_height = self.panel_top + self.panel_height

        pygame.init()

        self.screen = pygame.display.set_mode(
            (self.window_width, self.window_height)
        )

        pygame.display.set_caption("Micromouse Simulator")

        self.background_color = (240, 240, 240)
        self.font = pygame.font.SysFont(None, 28)
        self.small_font = pygame.font.SysFont(None, 22)

        self.ui = UI(
            simulator,
            self.screen,
            self.cell_size,
            self.maze_width,
            self.window_height,
            self.maps_area_width,
            self.map_top,
            self.panel_top
        )

        try:
            self.ui.load_maze()
            self.ui.set_status(
                "Previous maze loaded!",
                (40, 150, 60)
            )

        except FileNotFoundError:
            self.ui.set_status(
                "No saved maze found.",
                (100, 100, 100)
            )

        except (OSError, ValueError) as error:
            self.ui.set_status(
                f"Load error: {error}",
                (200, 50, 50)
            )


    def update_robot_knowledge(self):
        """
        Update the known maze using the robot's sensors
        and record the current visited cell.
        """

        if self.update_known_maze_callback is None:
            return

        x, y = self.simulator.get_position()
        direction = self.simulator.get_direction()

        sensor_data = self.simulator.get_sensor_data()

        self.update_known_maze_callback(
            self.known_maze,
            x,
            y,
            direction,
            sensor_data
        )

        self.visited_cells.add((x, y))


    def autonomous_step(self):
        """
        Perform one safe autonomous exploration step.

        The robot uses only known_maze to choose its direction.
        Sensors update the map before the robot moves.
        """

        if (
            self.update_known_maze_callback is None
            or self.choose_exploration_direction_callback is None
        ):
            self.ui.set_status(
                "Autonomous callbacks are not configured.",
                (200, 50, 50)
            )
            return False

        # Get the current robot state.
        x, y = self.simulator.get_position()
        current_direction = self.simulator.get_direction()

        # Select the next direction using only the known maze.
        target_direction = (
            self.choose_exploration_direction_callback(
                self.known_maze,
                x,
                y,
                current_direction,
                self.visited_cells
            )
        )

        # No frontier means exploration is complete.
        if target_direction is None:
            self.autonomous_finished = True

            self.ui.set_status(
                "Exploration completed!",
                (40, 150, 60)
            )
            return False

        directions = ["N", "E", "S", "W"]

        if target_direction not in directions:
            self.ui.set_status(
                "Invalid exploration direction.",
                (200, 50, 50)
            )
            return False

        # Calculate the target cell.
        offsets = {
            "N": (0, -1),
            "E": (1, 0),
            "S": (0, 1),
            "W": (-1, 0)
        }

        dx, dy = offsets[target_direction]

        next_x = x + dx
        next_y = y + dy

        # Never move outside the maze.
        if not self.known_maze.is_valid_cell(next_x, next_y):
            self.ui.set_status(
                "Target cell is outside the maze.",
                (200, 50, 50)
            )
            return False

        # Reject a direction already known to contain a wall.
        if self.known_maze.get_wall(
            x, y, target_direction
        ) is True:
            self.ui.set_status(
                "Movement blocked by a known wall.",
                (200, 50, 50)
            )
            return False

        # Calculate the required rotation.
        current_index = directions.index(current_direction)
        target_index = directions.index(target_direction)

        difference = (target_index - current_index) % 4

        # Turn toward the target direction.
        if difference == 1:
            self.simulator.turn_right()

        elif difference == 2:
            self.simulator.turn_right()
            self.simulator.turn_right()

        elif difference == 3:
            self.simulator.turn_left()

        # Scan the surroundings after turning.
        self.update_robot_knowledge()

        # Move only if the sensor confirmed an open passage.
        if self.known_maze.get_wall(
            x, y, target_direction
        ) is not False:
            self.ui.set_status(
                "Wall detected. Movement cancelled.",
                (200, 50, 50)
            )
            return False

        # Perform one forward movement.
        moved = self.simulator.move_forward()

        if not moved:
            self.ui.set_status(
                "Unexpected obstacle. Movement cancelled.",
                (200, 50, 50)
            )
            return False

        # Update the map and visited cells after moving.
        self.update_robot_knowledge()

        self.ui.set_status(
            f"Moved to ({next_x}, {next_y})",
            (40, 150, 60)
        )

        return True
    

    def draw_grid(self, origin_x):
        """Draw the grid for one maze."""

        for x in range(self.simulator.width + 1):
            px = origin_x + x * self.cell_size

            pygame.draw.line(
                self.screen,
                (180, 180, 180),
                (px, self.map_top),
                (px, self.map_top + self.maze_height),
                1
            )

        for y in range(self.simulator.height + 1):
            py = self.map_top + y * self.cell_size

            pygame.draw.line(
                self.screen,
                (180, 180, 180),
                (origin_x, py),
                (origin_x + self.maze_width, py),
                1
            )

    def draw_dashed_line(self, start, end, color, width=2):
        """Draw a dashed line for an unknown wall."""

        x1, y1 = start
        x2, y2 = end

        dash_length = 7
        gap_length = 5

        if y1 == y2:
            current = min(x1, x2)
            maximum = max(x1, x2)

            while current < maximum:
                finish = min(current + dash_length, maximum)

                pygame.draw.line(
                    self.screen,
                    color,
                    (current, y1),
                    (finish, y2),
                    width
                )

                current += dash_length + gap_length

        else:
            current = min(y1, y2)
            maximum = max(y1, y2)

            while current < maximum:
                finish = min(current + dash_length, maximum)

                pygame.draw.line(
                    self.screen,
                    color,
                    (x1, current),
                    (x2, finish),
                    width
                )

                current += dash_length + gap_length

    def draw_walls(self, maze, origin_x):
        """Draw known walls and unknown edges of a maze."""

        wall_color = (30, 30, 30)
        unknown_color = (150, 150, 150)
        wall_width = 4

        for x in range(self.simulator.width):
            for y in range(self.simulator.height):

                left = origin_x + x * self.cell_size
                top = self.map_top + y * self.cell_size
                right = left + self.cell_size
                bottom = top + self.cell_size

                edges = [
                    ("N", (left, top), (right, top)),
                    ("E", (right, top), (right, bottom))
                ]

                # Draw the bottom outer boundary.
                if y == self.simulator.height - 1:
                    edges.append(
                        ("S", (left, bottom), (right, bottom))
                    )

                # Draw the left outer boundary.
                if x == 0:
                    edges.append(
                        ("W", (left, top), (left, bottom))
                    )

                for direction, start, end in edges:
                    wall = maze.get_wall(x, y, direction)

                    if wall is True:
                        pygame.draw.line(
                            self.screen,
                            wall_color,
                            start,
                            end,
                            wall_width
                        )

                    elif wall is None:
                        self.draw_dashed_line(
                            start,
                            end,
                            unknown_color
                        )

        # Outer border.
        pygame.draw.rect(
            self.screen,
            wall_color,
            (
                origin_x,
                self.map_top,
                self.maze_width,
                self.maze_height
            ),
            wall_width
        )

    def draw_robot(self, origin_x):
        """Draw robot position on one map."""

        center_x = (
            origin_x
            + self.simulator.robot_x * self.cell_size
            + self.cell_size // 2
        )

        center_y = (
            self.map_top
            + self.simulator.robot_y * self.cell_size
            + self.cell_size // 2
        )

        pygame.draw.circle(
            self.screen,
            (30, 100, 220),
            (center_x, center_y),
            self.cell_size // 4
        )

        self.draw_direction(center_x, center_y)

    def draw_direction(self, center_x, center_y):
        """Draw the robot's current orientation."""

        offset = 20

        directions = {
            "N": (0, -offset),
            "E": (offset, 0),
            "S": (0, offset),
            "W": (-offset, 0)
        }

        dx, dy = directions[self.simulator.get_direction()]

        tip = (center_x + dx, center_y + dy)

        pygame.draw.line(
            self.screen,
            (255, 255, 255),
            (center_x, center_y),
            tip,
            4
        )

        pygame.draw.circle(
            self.screen,
            (255, 255, 255),
            tip,
            4
        )

    def draw_goal(self, origin_x):
        """Draw the goal on one map."""

        goal_x, goal_y = self.ui.goal

        center_x = (
            origin_x
            + goal_x * self.cell_size
            + self.cell_size // 2
        )

        center_y = (
            self.map_top
            + goal_y * self.cell_size
            + self.cell_size // 2
        )

        pygame.draw.circle(
            self.screen,
            (0, 180, 0),
            (center_x, center_y),
            12
        )

        text = self.small_font.render(
            "G",
            True,
            (255, 255, 255)
        )

        text_rect = text.get_rect(
            center=(center_x, center_y)
        )

        self.screen.blit(text, text_rect)

    def draw_map(self, maze, origin_x, title):
        """Draw one complete maze with its title."""

        title_surface = self.font.render(
            title,
            True,
            (30, 30, 30)
        )

        self.screen.blit(
            title_surface,
            (origin_x, 7)
        )

        self.draw_grid(origin_x)
        self.draw_walls(maze, origin_x)
        self.draw_goal(origin_x)
        self.draw_robot(origin_x)

    
    def run(self):
        """Run the visualization event loop."""

        clock = pygame.time.Clock()
        running = True

        # Delay between autonomous movements (milliseconds).
        autonomous_step_interval = 300
        last_autonomous_step = 0

        # Track mode changes.
        previous_manual_mode = self.ui.manual_mode

        # Scan the starting cell.
        self.update_robot_knowledge()

        while running:

            for event in pygame.event.get():

                if event.type == pygame.QUIT:
                    running = False

                self.ui.handle_event(event)

                # Detect switching between manual and automatic modes.
                if self.ui.manual_mode != previous_manual_mode:

                    previous_manual_mode = self.ui.manual_mode

                    # Prepare autonomous exploration when enabled.
                    if not self.ui.manual_mode:
                        self.autonomous_finished = False
                        last_autonomous_step = 0

                # Manual robot control.
                if (
                    event.type == pygame.KEYDOWN
                    and self.ui.manual_mode
                    and not self.ui.edit_mode
                ):

                    if event.key == pygame.K_w:
                        self.simulator.move_forward()

                    elif event.key == pygame.K_a:
                        self.simulator.turn_left()

                    elif event.key == pygame.K_d:
                        self.simulator.turn_right()

                    elif event.key == pygame.K_s:
                        self.simulator.turn_right()
                        self.simulator.turn_right()

                    else:
                        continue

                    # Update the known maze after movement or rotation.
                    self.update_robot_knowledge()

            # Continuous autonomous exploration.
            if (
                not self.ui.manual_mode
                and not self.ui.edit_mode
                and not self.autonomous_finished
            ):

                current_time = pygame.time.get_ticks()

                if (
                    current_time - last_autonomous_step
                    >= autonomous_step_interval
                ):

                    self.autonomous_step()

                    last_autonomous_step = current_time

            self.screen.fill(self.background_color)

            # Left map: the real maze.
            self.draw_map(
                self.simulator.maze,
                0,
                "REAL MAZE"
            )

            # Right map: the robot's known maze.
            self.draw_map(
                self.known_maze,
                self.maze_width + self.map_gap,
                "KNOWN MAZE"
            )

            # Controls below both maps.
            self.ui.draw_panel()

            pygame.display.flip()
            clock.tick(60)

        pygame.quit()
