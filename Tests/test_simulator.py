import sys
import pygame
from pathlib import Path
from visualization import Visualization

project_root = Path(__file__).resolve().parent.parent
main_folder = project_root / "Main"

sys.path.append(str(main_folder))

from sim import Simulator


sim = Simulator()
visual = Visualization(sim)


# print("Initial position:", sim.get_position())
# print("Initial direction:", sim.direction)
# 
#Try moving north (blocked by boundary)
# result = sim.move_forward()
# print("Move north:", result, sim.get_position())
# 
#Turn right and move east
# sim.turn_right()
# result = sim.move_forward()
# print("Move east:", result, sim.get_position())
# 
#Try moving east again (blocked by wall)
# result = sim.move_forward()
# print("Move east again:", result, sim.get_position())

# print("Wall north:", sim._has_wall(0, 0, "N"))
# print("Wall east:", sim._has_wall(0, 0, "E"))
# print("Wall east from (1, 0):", sim._has_wall(1, 0, "E"))

# print("Sensor data:", sim.get_sensor_data())

# sim.turn_right()
# print("After turning right:", sim.get_sensor_data())

# sim.turn_right()
# print("After turning south:", sim.get_sensor_data())

# print(sim.get_robot_state())



# print("Window width:", visual.width)
# print("Window height:", visual.height)

# visual.screen.fill(visual.background_color)
# visual.draw_grid()

# pygame.display.flip()

# input("Press Enter to close...")

# pygame.quit()

# visual.screen.fill(visual.background_color)

# visual.draw_grid()
# visual.draw_walls()
# visual.draw_robot()
# visual.draw_direction()

# sim.direction = 0 # North
# #sim.direction = 1 # East
# #sim.direction = 2 # South
# #sim.direction = 3 # West

# pygame.display.flip()

# visual.run()


tests = [
    (1, 1, "N"),
    (4, 4, "E"),
    (10, 10, "N"),
    (-1, 0, "E"),
    (0, 0, "X")
]

for x, y, direction in tests:
    try:
        sim.add_wall(x, y, direction)
        print(f"Success: ({x}, {y}, {direction})")
    except ValueError as error:
        print(f"Error: {error}")