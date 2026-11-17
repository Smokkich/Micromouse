import json
from pathlib import Path
import pygame

class UI:
    def __init__(self, simulator, screen, cell_size, maze_width, height):
        self.simulator = simulator
        self.screen = screen

        self.cell_size = cell_size
        self.maze_width = maze_width
        self.height = height
        self.maze_height = simulator.height * cell_size

        self.goal = (2, 2)
        self.pick_goal_mode = False

        self.panel_width = 250
        self.edit_mode = False
        self.edge_threshold = 12
        self.confirm_clear_maze = False
        self.manual_mode = True

        # Status message settings
        self.status_message = ""
        self.status_color = (50, 150, 50)
        self.status_timer = 0
        self.status_duration = 3000

        self.panel_color = (225, 225, 225)

        self.font = pygame.font.SysFont(None, 30)
        self.small_font = pygame.font.SysFont(None, 24)

        # Control panel buttons
        panel_x = self.maze_width + 15

        self.buttons = {
            "reset_position": pygame.Rect(panel_x, 115, 220, 35),
            "reset_direction": pygame.Rect(panel_x, 155, 220, 35),
            "reset_robot": pygame.Rect(panel_x, 195, 220, 35),
            "manual_mode": pygame.Rect(panel_x, 295, 220, 35),
            "edit_maze": pygame.Rect(panel_x, 385, 220, 35),
            "save_maze": pygame.Rect(panel_x, 425, 220, 35),
            "load_maze": pygame.Rect(panel_x, 465, 220, 35),
            "clear_maze": pygame.Rect(panel_x, 505, 220, 35),
            "pick_goal": pygame.Rect(panel_x - 240, 505, 220, 35)
        }

        self.confirm_buttons = {
            "confirm": pygame.Rect(
                self.maze_width // 2 - 110, 280, 100, 35
            ),
            "cancel": pygame.Rect(
                self.maze_width // 2 + 10, 280, 100, 35
            ),
        }

        self.maze_file = (
            Path(__file__).resolve().parent.parent / "saved_maze.json"
        )       
    
    
    def draw_panel(self):
        """Draw the control panel."""

        panel_x = self.maze_width

        pygame.draw.rect(
            self.screen,
            self.panel_color,
            (panel_x, 0, self.panel_width, self.height)
        )

        pygame.draw.line(
            self.screen,
            (150, 150, 150),
            (panel_x, 0),
            (panel_x, self.height),
            2
        )

        title = self.font.render(
            "Micromouse Control",
            True,
            (30, 30, 30)
        )

        self.screen.blit(title, (panel_x + 15, 20))

        section = self.small_font.render(
            "ROBOT CONTROL",
            True,
            (50, 50, 50)
        )

        self.screen.blit(section, (panel_x + 15, 85))

        self.draw_button(
            self.buttons["reset_position"],
            "Reset Position"
        )

        self.draw_button(
            self.buttons["reset_direction"],
            "Reset Direction"
        )

        self.draw_button(
            self.buttons["reset_robot"],
            "Reset Robot"
        )

        self.draw_button(
            self.buttons["manual_mode"],
            "Switch to Automatic" if self.manual_mode else "Switch to Manual"
        )

        # Maze editor buttons
        
        self.draw_button(
            self.buttons["edit_maze"],
            "Edit Maze: ON" if self.edit_mode else "Edit Maze: OFF"
        )

        self.draw_button(
            self.buttons["save_maze"],
            "Save Maze"
        )

        self.draw_button(
            self.buttons["load_maze"],
            "Load Maze"
        )

        self.draw_button(
            self.buttons["clear_maze"], 
            "Clear Maze"
        )

        self.draw_button(
            self.buttons["pick_goal"], 
            "Pick Goal"
        )

        for text, y in [
            ("CONTROL MODE", 260),
            ("MAZE EDITOR", 350),
        ]:
            rendered = self.font.render(
                text,
                True,
                (50, 50, 50)
            )

            self.screen.blit(
                rendered,
                (panel_x + 15, y)
            )

        # Draw status message
        if self.status_message and pygame.time.get_ticks() < self.status_timer:

            status_surface = self.small_font.render(
                self.status_message,
                True,
                self.status_color
            )

            self.screen.blit(
                status_surface,
                (15, self.maze_height + 50)
            )

        self.draw_maze_info()
        self.draw_clear_confirmation()

    
    def draw_button(self, rect, text):
        """Draw a control panel button."""

        pygame.draw.rect(
            self.screen,
            (200, 200, 200),
            rect,
            border_radius=6
        )

        pygame.draw.rect(
            self.screen,
            (100, 100, 100),
            rect,
            width=1,
            border_radius=6
        )

        text_surface = self.small_font.render(
            text,
            True,
            (30, 30, 30)
        )

        text_rect = text_surface.get_rect(
            center=rect.center
        )

        self.screen.blit(text_surface, text_rect)

    def draw_clear_confirmation(self):
        if not self.confirm_clear_maze:
            return

        # Draw confirmation dialog background
        dialog_rect = pygame.Rect(
            self.maze_width // 2 - 180,
            200,
            360,
            150
        )

        pygame.draw.rect(
            self.screen,
            (225, 225, 225),
            dialog_rect,
            border_radius=8
        )

        pygame.draw.rect(
            self.screen,
            (70, 70, 70),
            dialog_rect,
            width=2,
            border_radius=8
        )

        # Draw confirmation message
        message = "Clear all internal walls?"

        text = self.small_font.render(
            message,
            True,
            (30, 30, 30)
        )

        text_rect = text.get_rect(
            center=(self.maze_width // 2, 235)
        )

        self.screen.blit(text, text_rect)

        # Draw confirmation buttons
        self.draw_button(
            self.confirm_buttons["confirm"],
            "Confirm"
        )

        self.draw_button(
            self.confirm_buttons["cancel"],
            "Cancel"
        )

    
    def draw_maze_info(self):
        """Display maze and robot information."""

        panel_x = self.maze_width + 15

        # Maze information
        maze_title = self.small_font.render(
            "MAZE INFORMATION",
            True,
            (50, 50, 50)
        )
        self.screen.blit(maze_title, (panel_x, 560))

        maze_size = self.small_font.render(
            f"Size: {self.simulator.width} x {self.simulator.height}",
            True,
            (30, 30, 30)
        )
        self.screen.blit(maze_size, (panel_x, 590))

        # Robot information
        robot_title = self.small_font.render(
            "ROBOT STATUS",
            True,
            (50, 50, 50)
        )
        self.screen.blit(robot_title, (panel_x, 630))

        x, y = self.simulator.get_position()
        direction = self.simulator.get_direction()

        position_text = self.small_font.render(
            f"Position: ({x}, {y})",
            True,
            (30, 30, 30)
        )

        direction_text = self.small_font.render(
            f"Direction: {direction}",
            True,
            (30, 30, 30)
        )

        edit_text = self.small_font.render(
            f"Edit mode: {'ON' if self.edit_mode else 'OFF'}",
            True,
            (30, 30, 30)
        )

        self.screen.blit(position_text, (panel_x, 660))
        self.screen.blit(direction_text, (panel_x, 690))
        self.screen.blit(edit_text, (panel_x, 720))



    def handle_button_click(self, position):
        """Handle clicks on control panel buttons."""
        if self.confirm_clear_maze:
            if self.confirm_buttons["confirm"].collidepoint(position):
                self.simulator.clear_walls()
                self.confirm_clear_maze = False
                self.set_status("Maze cleared successfully!")

            elif self.confirm_buttons["cancel"].collidepoint(position):
                self.confirm_clear_maze = False
                self.set_status("Maze clearing cancelled.", (150, 150, 150))

            return

        if self.buttons["reset_position"].collidepoint(position):
            self.simulator.reset_position()

        elif self.buttons["reset_direction"].collidepoint(position):
            self.simulator.reset_direction()

        elif self.buttons["reset_robot"].collidepoint(position):
            self.simulator.reset()

        elif self.buttons["manual_mode"].collidepoint(position):
            self.manual_mode = not self.manual_mode

            if self.manual_mode:
                self.set_status("Manual Mode enabled.")
            else:
                self.set_status("Automatic Mode enabled.")

        elif self.buttons["edit_maze"].collidepoint(position):
            self.edit_mode = not self.edit_mode

        elif self.buttons["save_maze"].collidepoint(position):
            try:
                self.save_maze()
                self.set_status("Maze saved successfully!", (40, 150, 60))

            except OSError as error:
                self.set_status(f"Save error: {error}", (200, 50, 50))

        elif self.buttons["load_maze"].collidepoint(position):
            try:
                self.load_maze()
                self.set_status("Maze loaded successfully!", (40, 150, 60))

            except (OSError, ValueError) as error:
                self.set_status(f"Load error: {error}", (200, 50, 50))

        elif self.buttons["clear_maze"].collidepoint(position):
            self.confirm_clear_maze = True

        elif self.buttons["pick_goal"].collidepoint(position):
            self.pick_goal_mode = True
            self.set_status("Pick the goal by clicking on the labirinth cell")

    
    def edit_wall_at(self, position):
        """Add or remove a wall near a cell boundary."""

        px, py = position

        # Ignore clicks outside the maze.
        if not (0 <= px < self.maze_width and
                0 <= py < self.height):
            return

        x = px // self.cell_size
        y = py // self.cell_size

        local_x = px % self.cell_size
        local_y = py % self.cell_size

        # Find the closest editable edge.
        candidates = []

        if y > 0:
            candidates.append((local_y, "N"))

        if x < self.simulator.width - 1:
            candidates.append((self.cell_size - local_x, "E"))

        if y < self.simulator.height - 1:
            candidates.append((self.cell_size - local_y, "S"))

        if x > 0:
            candidates.append((local_x, "W"))

        if not candidates:
            return

        distance, direction = min(candidates)

        # Ignore clicks too far from a wall.
        if distance > self.edge_threshold:
            return

        # Toggle the wall.
        if self.simulator.maze.get_wall(x, y, direction) is True:
            self.simulator.remove_wall(x, y, direction)
        else:
            self.simulator.add_wall(x, y, direction)

    
    
    def handle_event(self, event):
        """Handle UI mouse events."""

        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:

                # Check confirmation buttons first.
                if self.confirm_clear_maze:
                    confirmation_clicked = any(
                        rect.collidepoint(event.pos)
                        for rect in self.confirm_buttons.values()
                    )

                    if confirmation_clicked:
                        self.handle_button_click(event.pos)

                    return

                # Check regular buttons.
                button_clicked = any(
                    rect.collidepoint(event.pos)
                    for rect in self.buttons.values()
                )

                if button_clicked:
                    self.handle_button_click(event.pos)

                elif self.pick_goal_mode:
                    px, py = event.pos
                    if 0 <= px < self.maze_width and 0 <= py < self.maze_height:
                        self.goal = (px // self.cell_size, py // self.cell_size)
                        self.pick_goal_mode = False

                elif self.edit_mode:
                    self.edit_wall_at(event.pos)



    
    def save_maze(self):
        """Save the current maze configuration to a JSON file."""

        walls = []

        for x in range(self.simulator.width):
            for y in range(self.simulator.height):
                for direction in ("E", "S"):

                    if self.simulator.maze.get_wall(
                        x, y, direction
                    ) is True:

                        nx = x + self.simulator.DX[direction]
                        ny = y + self.simulator.DY[direction]

                        if (
                            0 <= nx < self.simulator.width
                            and 0 <= ny < self.simulator.height
                        ):
                            walls.append({
                                "x": x,
                                "y": y,
                                "direction": direction
                            })

        data = {
            "width": self.simulator.width,
            "height": self.simulator.height,
            "walls": walls
        }

        with self.maze_file.open("w", encoding="utf-8") as file:
            json.dump(data, file, indent=4)



    def load_maze(self):
        """Load a maze configuration from a JSON file."""

        if not self.maze_file.exists():
            raise FileNotFoundError("saved_maze.json was not found.")

        try:
            with self.maze_file.open("r", encoding="utf-8") as file:
                data = json.load(file)
        except json.JSONDecodeError as error:
            raise ValueError("The JSON file is corrupted.") from error

        # Validate the main structure.
        if not isinstance(data, dict):
            raise ValueError("Invalid maze data format.")

        if (
            type(data.get("width")) is not int
            or type(data.get("height")) is not int
            or data["width"] != self.simulator.width
            or data["height"] != self.simulator.height
        ):
            raise ValueError("Maze dimensions do not match the simulator.")

        if not isinstance(data.get("walls"), list):
            raise ValueError("The walls field must be a list.")

        # Validate all walls before changing the current maze.
        validated_walls = []

        for wall in data["walls"]:
            if not isinstance(wall, dict):
                raise ValueError("Invalid wall entry.")

            x = wall.get("x")
            y = wall.get("y")
            direction = wall.get("direction")

            if type(x) is not int or type(y) is not int:
                raise ValueError("Wall coordinates must be integers.")

            if not (0 <= x < self.simulator.width):
                raise ValueError("Wall x-coordinate is out of bounds.")

            if not (0 <= y < self.simulator.height):
                raise ValueError("Wall y-coordinate is out of bounds.")

            if direction not in ("E", "S"):
                raise ValueError("Wall direction must be E or S.")

            nx = x + self.simulator.DX[direction]
            ny = y + self.simulator.DY[direction]

            if not (
                0 <= nx < self.simulator.width
                and 0 <= ny < self.simulator.height
            ):
                raise ValueError("Outer boundary walls cannot be loaded.")

            validated_walls.append((x, y, direction))

        # Clear the current maze.
        self.simulator.clear_walls()

        # Restore the saved walls.
        for x, y, direction in validated_walls:
            self.simulator.add_wall(x, y, direction)

    def set_status(self, message, color=(50, 150, 50)):
        """Set a temporary status message."""

        self.status_message = message
        self.status_color = color
        self.status_timer = pygame.time.get_ticks() + self.status_duration
