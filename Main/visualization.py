"""Maze, robot, and Flood Fill visualization interface."""
import pygame


class Visualization:
    def __init__(self, simulator):
        self.simulator = simulator

        self.cell_size = 100

        self.width = simulator.width * self.cell_size
        self.height = simulator.height * self.cell_size

        # Initialize Pygame
        pygame.init()

        # Create window
        self.screen = pygame.display.set_mode(
            (self.width, self.height)
        )

        pygame.display.set_caption("Micromouse Simulator")

        # Background color
        self.background_color = (240, 240, 240)

        def draw_grid(self):
            """Draw maze walls and cells."""

            for x in range(self.simulator.width + 1):
                pygame.draw.line(
                    self.screen,
                    (180, 180, 180),
                    (x * self.cell_size, 0),
                    (x * self.cell_size, self.height),
                    1
                )

            for y in range(self.simulator.height + 1):
                pygame.draw.line(
                    self.screen,
                    (180, 180, 180),
                    (0, y * self.cell_size),
                    (self.width, y * self.cell_size),
                    1
                )

        def draw_walls(self):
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

            # Draw the outer boundaries of the maze
            pygame.draw.rect(
                self.screen,
                wall_color,
                (0, 0, self.width, self.height),
                wall_width
            )
        def draw_robot(self):
            """Draw robot position and orientation."""

            robot_color = (30, 100, 220)

            center_x = self.simulator.robot_x * self.cell_size + self.cell_size // 2
            center_y = self.simulator.robot_y * self.cell_size + self.cell_size // 2

            pygame.draw.circle(
                self.screen,
                robot_color,
                (center_x, center_y),
                self.cell_size // 4
            )

        def draw_direction(self):
            """Display Flood Fill distance values."""

            center_x = self.simulator.robot_x * self.cell_size + self.cell_size // 2
            center_y = self.simulator.robot_y * self.cell_size + self.cell_size // 2

            directions = {
                0: ((center_x, center_y - 30),
                    (center_x - 10, center_y - 10),
                    (center_x + 10, center_y - 10)),
                1: ((center_x + 30, center_y),
                    (center_x + 10, center_y - 10),
                    (center_x + 10, center_y + 10)),
                2: ((center_x, center_y + 30),
                    (center_x - 10, center_y + 10),
                    (center_x + 10, center_y + 10)),
                3: ((center_x - 30, center_y),
                    (center_x - 10, center_y - 10),
                    (center_x - 10, center_y + 10))
            }

            tip, wing1, wing2 = directions[self.simulator.direction]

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

                # 1. Update events
                for event in pygame.event.get():

                    if event.type == pygame.QUIT:
                        running = False

                    if event.type == pygame.KEYDOWN:

                        if event.key == pygame.K_w:
                            self.simulator.move_forward()
                        elif event.key == pygame.K_a:
                            self.simulator.turn_left()
                        elif event.key == pygame.K_d:
                            self.simulator.turn_right()
                        elif event.key == pygame.K_s:
                            self.simulator.turn_right()
                            self.simulator.turn_right()

                # 2. Clear the screen
                self.screen.fill(self.background_color)

                # 3. Draw objects
                self.draw_grid()
                self.draw_walls()
                self.draw_robot()
                self.draw_direction()

                # 4. Update the screen
                pygame.display.flip()

                # Frame rate cap to 60 FPS
                clock.tick(60)

            pygame.quit()

