# Micromouse

**Python Micromouse Maze-Solving Robot Project**

## Project Description

This project aims to develop an autonomous Micromouse robot capable of exploring a maze, detecting walls, mapping its environment, and finding the shortest path to the goal.

The project initially uses a Python-based simulator to develop and test maze-solving algorithms before implementing them on physical hardware.

## Main Features

- Maze exploration
- Wall detection
- Maze mapping
- Flood Fill pathfinding algorithm
- Autonomous robot movement
- 2D maze simulation
- Virtual sensors
- Real-time robot visualization

## Technologies

- Python
- Pygame (pygame-ce)
- Git
- GitHub

## Project Structure

```text
Micromouse/
│
├── micromouse/
│   ├── __init__.py
│   ├── simulator.py
│   ├── visualization.py
│   ├── maze.py
│   ├── movement.py
│   ├── sensors.py
│   └── other modules...
│
├── tests/
│   ├── test_simulator.py
│   └── other tests...
│
├── main.py
├── requirements.txt
└── README.md
```

### Main Modules

- `main.py` — Application entry point and integration.
- `simulator.py` — Maze simulation environment, robot state, movement, and virtual sensors.
- `visualization.py` — Pygame-based maze and robot visualization.
- `maze.py` — Maze representation and wall storage.
- `floodfill.py` — Flood Fill pathfinding algorithm.
- `motors.py` — Motor control.
- `movement.py` — Robot movement.
- `sensors.py` — Wall detection.
- `localization.py` — Robot position and orientation.
- `config.py` — Hardware configuration.
- `tests/` — Automated tests.

## Installation

Make sure Python is installed.

Install the required dependencies:

```bash
python -m pip install -r requirements.txt
```

## Running the Simulator

Run the following command from the project root directory:

```bash
python main.py
```

### Keyboard Controls

| Key | Action |
|---|---|
| W | Move forward |
| A | Turn left |
| D | Turn right |
| S | Turn 180 degrees |

## Using the Simulator for Algorithm Testing

Create a simulator instance:

```python
from micromouse.simulator import Simulator

simulator = Simulator()
```

### Main Simulator API

| Method | Description |
|---|---|
| `get_position()` | Returns the robot's current `(x, y)` position. |
| `get_direction()` | Returns the current direction: `"N"`, `"E"`, `"S"`, or `"W"`. |
| `get_sensor_data()` | Returns wall information for the left, front, and right directions. |
| `get_robot_state()` | Returns the robot's current state. |
| `move_forward()` | Attempts to move the robot forward. Returns `True` if successful, otherwise `False`. |
| `turn_left()` | Turns the robot left. |
| `turn_right()` | Turns the robot right. |
| `reset()` | Resets the robot's position and direction. |

Sensor readings use the following format:

```python
{
    "left": False,
    "front": True,
    "right": False
}
```

`True` means a wall is detected, while `False` means no wall is detected.

The simulator prevents the robot from moving through walls or outside the maze boundaries.

## Running Tests

Run all unit tests from the project root directory:

```bash
python -m unittest discover -s tests -p "test_*.py" -v
```

## Team Ownership

| Participant | Files | Responsibility |
|---|---|---|
| 1 | `maze.py`, `floodfill.py` | Maze representation and pathfinding |
| 2 | `motors.py`, `movement.py`, `config.py` | Motor control, movement, hardware settings |
| 3 | `sensors.py`, `localization.py` | Sensors and position/orientation |
| 4 | `main.py`, `simulator.py`, `visualization.py` | Integration and simulation |

## Shared Conventions

- Coordinates use `(x, y)`.
- `(0, 0)` is the top-left cell.
- The x-coordinate increases to the right; the y-coordinate increases downward.
- Directions are represented by strings: `"N"`, `"E"`, `"S"`, `"W"`.
- Wall state in the maze map: `True` = wall, `False` = open, `None` = unknown.
- Unknown walls/passages must not be treated as open.
- Sensor readings use the keys `left`, `front`, and `right`, with boolean values.
- Public function names, argument order, and return contracts must not be changed without team agreement.
- Importing a module must not start the robot or run the main loop.

## Development Status

### Completed

- Initial project structure.
- Core simulator implementation.
- Robot movement and rotation.
- Maze boundary and internal wall handling.
- Virtual sensor functionality.
- Pygame maze visualization.
- Keyboard controls.
- Simulator and visualization integration.
- Simulator unit tests (24 tests passing).

### In Progress

- Integration with other team modules.
- Maze exploration and pathfinding.
- Hardware implementation and testing.

## Team

Four-member development team.