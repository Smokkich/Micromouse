import sys
from pathlib import Path

project_root = Path(__file__).resolve().parent.parent
main_folder = project_root / "Main"

sys.path.append(str(main_folder))

from simulator import Simulator

sim = Simulator()

print("Initial position:", sim.get_position())
print("Initial direction:", sim.direction)

# Try moving north (blocked by boundary)
result = sim.move_forward()
print("Move north:", result, sim.get_position())

# Turn right and move east
sim.turn_right()
result = sim.move_forward()
print("Move east:", result, sim.get_position())

# Try moving east again (blocked by wall)
result = sim.move_forward()
print("Move east again:", result, sim.get_position())