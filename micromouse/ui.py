import json
from pathlib import Path
import pygame

class UI:
    def __init__(
        self,
        simulator,
        screen,
        cell_size,
        maze_width,
        height,
        maps_area_width,
        map_top,
        panel_top,
        on_maze_changed=None
    ):
        self.simulator = simulator
        self.screen = screen
        self.on_maze_changed = on_maze_changed

        self.cell_size = cell_size
        self.maze_width = maze_width
        self.height = height
        self.maze_height = simulator.height * cell_size

        self.maps_area_width = maps_area_width
        self.map_top = map_top
        self.panel_top = panel_top

        self.goal = (2, 2)
        self.pick_goal_mode = False

        self.edit_mode = False
        self.edge_threshold = 12
        self.confirm_clear_maze = False
        self.manual_mode = True

        # Status message settings.
        self.status_message = ""
        self.status_color = (50, 150, 50)
        self.status_timer = 0
        self.status_duration = 3000

        self.panel_color = (225, 225, 225)

        self.font = pygame.font.SysFont(None, 30)
        self.small_font = pygame.font.SysFont(None, 24)

        # Three columns of buttons below the maps.
        column_x = [15, 255, 495]
        row_y = [
            self.panel_top + 48,
            self.panel_top + 90,
            self.panel_top + 132
        ]

        self.buttons = {
            "reset_position": pygame.Rect(
                column_x[0], row_y[0], 220, 35
            ),
            "reset_direction": pygame.Rect(
                column_x[1], row_y[0], 220, 35
            ),
            "reset_robot": pygame.Rect(
                column_x[2], row_y[0], 220, 35
            ),

            "manual_mode": pygame.Rect(
                column_x[0], row_y[1], 220, 35
            ),
            "edit_maze": pygame.Rect(
                column_x[1], row_y[1], 220, 35
            ),
            "save_maze": pygame.Rect(
                column_x[2], row_y[1], 220, 35
            ),

            "load_maze": pygame.Rect(
                column_x[0], row_y[2], 220, 35
            ),
            "clear_maze": pygame.Rect(
                column_x[1], row_y[2], 220, 35
            ),
            "pick_goal": pygame.Rect(
                column_x[2], row_y[2], 220, 35
            )
        }

        center_x = self.maps_area_width // 2

        self.confirm_buttons = {
            "confirm": pygame.Rect(
                center_x - 110,
                self.panel_top + 125,
                100,
                35
            ),
            "cancel": pygame.Rect(
                center_x + 10,
                self.panel_top + 125,
                100,
                35
            )
        }

        self.maze_file = (
            Path(__file__).resolve().parent.parent / "saved_maze.json"
        )
    
    
    def draw_panel(self):
        """Draw the control panel below both maps."""

        pygame.draw.rect(
            self.screen,
            self.panel_color,
            (
                0,
                self.panel_top,
                self.maps_area_width,
                self.height - self.panel_top
            )
        )

        pygame.draw.line(
            self.screen,
            (150, 150, 150),
            (0, self.panel_top),
            (self.maps_area_width, self.panel_top),
            2
        )

        title = self.font.render(
            "MICROMOUSE CONTROL PANEL",
            True,
            (30, 30, 30)
        )

        self.screen.blit(
            title,
            (15, self.panel_top + 10)
        )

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
            "Switch to Automatic" if self.manual_mode
            else "Switch to Manual"
        )

        self.draw_button(
            self.buttons["edit_maze"],
            "Edit Maze: ON" if self.edit_mode
            else "Edit Maze: OFF"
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

        # Status message.
        if (
            self.status_message
            and pygame.time.get_ticks() < self.status_timer
        ):
            status_surface = self.small_font.render(
                self.status_message,
                True,
                self.status_color
            )

            self.screen.blit(
                status_surface,
                (15, self.panel_top + 185)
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
        """Draw confirmation dialog when clearing the maze."""

        if not self.confirm_clear_maze:
            return

        dialog_rect = pygame.Rect(
            self.maps_area_width // 2 - 180,
            self.panel_top + 25,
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

        message = self.small_font.render(
            "Clear all internal walls?",
            True,
            (30, 30, 30)
        )

        message_rect = message.get_rect(
            center=(
                self.maps_area_width // 2,
                self.panel_top + 85
            )
        )

        self.screen.blit(message, message_rect)

        self.draw_button(
            self.confirm_buttons["confirm"],
            "Confirm"
        )

        self.draw_button(
            self.confirm_buttons["cancel"],
            "Cancel"
        )

    
    def draw_maze_info(self):
        """Display maze and robot information below the buttons."""

        x, y = self.simulator.get_position()
        direction = self.simulator.get_direction()

        info_text = (
            f"Maze: {self.simulator.width} x "
            f"{self.simulator.height}    "
            f"Position: ({x}, {y})    "
            f"Direction: {direction}    "
            f"Edit mode: {'ON' if self.edit_mode else 'OFF'}"
        )

        rendered = self.small_font.render(
            info_text,
            True,
            (30, 30, 30)
        )

        self.screen.blit(
            rendered,
            (15, self.panel_top + 215)
        )



    def handle_button_click(self, position):
        """Handle clicks on control panel buttons."""
        if self.confirm_clear_maze:
            if self.confirm_buttons["confirm"].collidepoint(position):
                self.simulator.clear_walls()

                if self.on_maze_changed is not None:
                    self.on_maze_changed()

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

                if self.on_maze_changed is not None:
                    self.on_maze_changed()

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

        # Only the left map can be edited.
        if not (
            0 <= px < self.maze_width
            and self.map_top <= py < self.map_top + self.maze_height
        ):
            return

        # Convert screen coordinates into maze coordinates.
        local_py = py - self.map_top

        x = px // self.cell_size
        y = local_py // self.cell_size

        local_x = px % self.cell_size
        local_y = local_py % self.cell_size

        candidates = []

        if y > 0:
            candidates.append((local_y, "N"))

        if x < self.simulator.width - 1:
            candidates.append(
                (self.cell_size - local_x, "E")
            )

        if y < self.simulator.height - 1:
            candidates.append(
                (self.cell_size - local_y, "S")
            )

        if x > 0:
            candidates.append((local_x, "W"))

        if not candidates:
            return

        distance, direction = min(candidates)

        if distance > self.edge_threshold:
            return

        if self.simulator.maze.get_wall(
            x, y, direction
        ) is True:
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

                    if (
                        0 <= px < self.maze_width
                        and self.map_top <= py < self.map_top + self.maze_height
                    ):
                        local_py = py - self.map_top

                        self.goal = (
                            px // self.cell_size,
                            local_py // self.cell_size
                        )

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
