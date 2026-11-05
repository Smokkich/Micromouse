# Прописать команду для установки необходимых библиотек

python -m pip install -r requirements.txt

# В случае использования сторонней библиотеки, добавить ее в requirements.txt

# python Tests\Название_файла.py для запуска теста

# Micromouse — Team Starter Project

This folder contains the Python module skeletons based on
**Micromouse_Team_Coding_Documentation_RU.docx**.

## Team ownership

| Participant | Files | Responsibility |
|---|---|---|
| 1 | `maze.py`, `floodfill.py` | Maze representation and pathfinding |
| 2 | `motors.py`, `movement.py`, `config.py` | Motor control, movement, hardware settings |
| 3 | `sensors.py`, `localization.py` | Sensors and position/orientation |
| 4 | `main.py`, `simulator.py`, `visualization.py` | Integration and simulation |

## Shared conventions

- Coordinates are always `(x, y)`. `(0, 0)` is the top-left cell; x increases right, y increases down.
- Directions are `"N"`, `"E"`, `"S"`, `"W"`.
- Wall state: `True` = wall, `False` = open, `None` = unknown.
- Unknown walls/passages must not be treated as open.
- Sensor readings use exactly `{"left": bool, "front": bool, "right": bool}`.
- Public function names, argument order, and return contracts must not be changed without team agreement.
- Importing a module must not start the robot or run the main loop.

## Important before implementation

The source documentation leaves several details for the team to agree on:
1. Exact return value and failure behavior of `movement.py` functions.
2. The `movement` argument format and return structure of `update_position()`.
3. How `Maze.get_neighbors()` represents each neighbor.
4. The goal cell(s), tie-breaking behavior, and distance representation in Flood Fill.
5. How sensor readings update the maze and how unknown passages are handled.
6. Hardware pin numbers and calibration values in `config.py`.

Keep the signatures in the starter files unchanged until these points are agreed.

## Run starter tests

Install pytest if needed, then run from this directory:

```bash
python -m pytest
```

The tests are interface examples and will not pass until the corresponding functions are implemented.

## Notes

All function bodies are intentionally left as `pass`. The `config.py` values are placeholders
because the hardware wiring and calibration values are not specified in the source document.

# Micromouse

**Python Micromouse Maze-Solving Robot Project**

## Project Description

This project aims to develop an autonomous Micromouse robot capable of exploring a maze, detecting walls, mapping its environment, and finding the shortest path to the goal.

The project will initially use a Python-based simulator to develop and test the maze-solving algorithms before implementing them on physical hardware.

## Main Features

- Maze exploration
- Wall detection
- Maze mapping
- Flood Fill pathfinding algorithm
- Autonomous robot movement
- 2D maze simulation

## Technologies

- Python
- Pygame
- Git
- GitHub

## Project Structure

- `main.py` — Main program and state machine
- `maze.py` — Maze representation and wall storage
- `floodfill.py` — Pathfinding algorithm
- `motors.py` — Motor control
- `movement.py` — Robot movement
- `sensors.py` — Wall detection
- `config.py` — Configuration
- `simulator.py` — Simulation environment
- `visualization.py` — Maze visualization
- `tests/` — Unit tests

## Team

Four-member development team.

## Development Status

Initial project setup.
