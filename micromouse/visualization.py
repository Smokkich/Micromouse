
"""Maze and robot visualization interface."""

import pygame
from micromouse.ui import UI


class Visualization:
    def __init__(self, simulator):
        self.simulator = simulator

        self.cell_size = 100
        self.panel_width = 250

        self.maze_width = simulator.width * self.cell_size
        self.maze_height = simulator.height * self.cell_size

        # Keep enough vertical space for all UI controls.
        self.window_height = max(self.maze_height, 760)

        self.window_width = self.maze_width + self.panel_width

        pygame.init()

        self.screen = pygame.display.set_mode(
            (self.window_width, self.window_height)
        )

        pygame.display.set_caption("Micromouse Simulator")

        self.background_color = (240, 240, 240)

        # Initialize UI
        self.ui = UI(
            simulator,
            self.screen,
            self.cell_size,
            self.maze_width,
            self.window_height
        )

        # Load the previously saved maze on startup.
        try:
            self.ui.load_maze()
            self.ui.set_status("Previous maze loaded!", (40, 150, 60))

        except FileNotFoundError:
            self.ui.set_status("No saved maze found.", (100, 100, 100))

        except (OSError, ValueError) as error:
            self.ui.set_status(f"Load error: {error}", (200, 50, 50))
    

    def draw_grid(self):
        """Draw maze grid."""

        for x in range(self.simulator.width + 1):
            pygame.draw.line(
                self.screen,
                (180, 180, 180),
                (x * self.cell_size, 0),
                (x * self.cell_size, self.maze_height),
                1
            )

        for y in range(self.simulator.height + 1):
            pygame.draw.line(
                self.screen,
                (180, 180, 180),
                (0, y * self.cell_size),
                (self.maze_width, y * self.cell_size),
                1
            )

    def draw_walls(self):
        """Draw maze walls."""

        wall_color = (30, 30, 30)
        wall_width = 5

        for (x, y), walls in self.simulator.walls.items():
            left = x * self.cell_size
            top = y * self.cell_size
            right = left + self.cell_size
            bottom = top + self.cell_size

            if "N" in walls:
                pygame.draw.line(
                    self.screen, wall_color,
                    (left, top), (right, top), wall_width
                )

            if "E" in walls:
                pygame.draw.line(
                    self.screen, wall_color,
                    (right, top), (right, bottom), wall_width
                )

            if "S" in walls:
                pygame.draw.line(
                    self.screen, wall_color,
                    (left, bottom), (right, bottom), wall_width
                )

            if "W" in walls:
                pygame.draw.line(
                    self.screen, wall_color,
                    (left, top), (left, bottom), wall_width
                )

        pygame.draw.rect(
            self.screen,
            wall_color,
            (0, 0, self.maze_width, self.maze_height),
            wall_width
        )

    def draw_robot(self):
        """Draw robot position."""

        robot_color = (30, 100, 220)

        center_x = (
            self.simulator.robot_x * self.cell_size
            + self.cell_size // 2
        )
        center_y = (
            self.simulator.robot_y * self.cell_size
            + self.cell_size // 2
        )

        pygame.draw.circle(
            self.screen,
            robot_color,
            (center_x, center_y),
            self.cell_size // 4
        )

    def draw_direction(self):
        """Draw robot direction."""

        center_x = (
            self.simulator.robot_x * self.cell_size
            + self.cell_size // 2
        )
        center_y = (
            self.simulator.robot_y * self.cell_size
            + self.cell_size // 2
        )

        directions = {
            "N": (
                (center_x, center_y - 30),
                (center_x - 10, center_y - 10),
                (center_x + 10, center_y - 10)
            ),
            "E": (
                (center_x + 30, center_y),
                (center_x + 10, center_y - 10),
                (center_x + 10, center_y + 10)
            ),
            "S": (
                (center_x, center_y + 30),
                (center_x - 10, center_y + 10),
                (center_x + 10, center_y + 10)
            ),
            "W": (
                (center_x - 30, center_y),
                (center_x - 10, center_y - 10),
                (center_x - 10, center_y + 10)
            )
        }

        direction = self.simulator.get_direction()
        tip, wing1, wing2 = directions[direction]

        pygame.draw.line(
            self.screen,
            (255, 255, 255),
            (center_x, center_y),
            tip,
            5
        )

        pygame.draw.polygon(
            self.screen,
            (255, 255, 255),
            [tip, wing1, wing2]
        )

    
    def run(self):
        clock = pygame.time.Clock()
        running = True

        while running:

            for event in pygame.event.get():

                if event.type == pygame.QUIT:
                    running = False

                # Handle UI events
                self.ui.handle_event(event)

                # Handle robot movement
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

            # Draw everything
            self.screen.fill(self.background_color)

            self.draw_grid()
            self.draw_walls()
            self.draw_robot()
            self.draw_direction()

            self.ui.draw_panel()

            pygame.display.flip()
            clock.tick(60)

        pygame.quit()

