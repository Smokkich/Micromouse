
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

        self.font = pygame.font.SysFont(None, 30)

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

        for x in range(self.simulator.width):
            for y in range(self.simulator.height):
                left = x * self.cell_size
                top = y * self.cell_size
                right = left + self.cell_size
                bottom = top + self.cell_size

                if self.simulator.maze.get_wall(x, y, "N") is True:
                    pygame.draw.line(
                        self.screen, wall_color,
                        (left, top), (right, top), wall_width
                    )

                if self.simulator.maze.get_wall(x, y, "E") is True:
                    pygame.draw.line(
                        self.screen, wall_color,
                        (right, top), (right, bottom), wall_width
                    )

                if self.simulator.maze.get_wall(x, y, "S") is True:
                    pygame.draw.line(
                        self.screen, wall_color,
                        (left, bottom), (right, bottom), wall_width
                    )

                if self.simulator.maze.get_wall(x, y, "W") is True:
                    pygame.draw.line(
                        self.screen, wall_color,
                        (left, top), (left, bottom), wall_width
                    )

        # Draw outer border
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

    def draw_goal(self):
        goal_x, goal_y = self.ui.goal

        center_x = (
                    goal_x * self.cell_size
                    + self.cell_size // 2
                )

        center_y = (
                    goal_y * self.cell_size
                    + self.cell_size // 2
                )

        pygame.draw.polygon(
            self.screen,
            (0, 255, 0),
            [(center_x, center_y - 40), (center_x + 45, center_y + 35), (center_x - 45, center_y + 35)] 
        )

        text = self.font.render("GOAL", True, (255, 255, 255))
        text_rect = text.get_rect(center=(center_x, center_y + 15))
        self.screen.blit(text, text_rect)


    def draw_distances(self, distances):
        max_distance = max(
            (
                distance
                for row in distances
                for distance in row
                if distance != -1
            ),
            default=0
        )

        for y in range(len(distances)):
            for x in range(len(distances[y])):
                distance = distances[y][x]

                if distance != -1:
                    center_x = (
                        x * self.cell_size
                        + self.cell_size // 2
                    )
    
                    center_y = (
                        y * self.cell_size
                        + self.cell_size // 2
                    )

                    color = self.get_distance_color(distance, max_distance)
                    text = self.font.render(str(distance), True, color)
                    text_rect = text.get_rect(center=(center_x, center_y))
                    self.screen.blit(text, text_rect)


    def get_distance_color(self, distance, max_distance):
        """Return RGB color based on distance."""

        if max_distance == 0:
            return (0, 255, 0)

        t = distance / max_distance # progress coefficient t = 0 — start (green). t = 0.5 — middle. t = 1 — end (red).

        if t < 0:
            t = 0
        elif t > 1:
            t = 1

        r = 255 * t
        g = 255 * (1 - t)
        b = 0

        return (int(r), int(g), int(b))


    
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

            self.draw_goal()
            

            pygame.display.flip()
            clock.tick(60)

        pygame.quit()

