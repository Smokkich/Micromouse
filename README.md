# Micromouse — Autonomous Maze Navigation Robot

A Python/MicroPython Micromouse project for exploring a grid-based maze and navigating toward a goal cell using wall sensors, a maze map, and the Flood Fill path-planning algorithm.

> **Project status:** The supplied source files provide the maze, path-planning, localization, sensor, motor-control, movement, and main-loop modules. Physical navigation accuracy depends on hardware wiring and motor/sensor calibration. Do not interpret the project as fully validated until the hardware tests described below have been run.

## Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Hardware](#hardware)
- [Software and Dependencies](#software-and-dependencies)
- [Repository Structure](#repository-structure)
- [Configuration](#configuration)
- [Running on Raspberry Pi Pico 2](#running-on-raspberry-pi-pico-2)
- [Testing](#testing)
- [How the Navigation Algorithm Works](#how-the-navigation-algorithm-works)
- [Known Limitations and Future Improvements](#known-limitations-and-future-improvements)
- [Team Members](#team-members)

## Overview

Micromouse is an autonomous robot that explores a maze, detects walls, builds an internal representation of the maze, and selects movements toward a target cell.

The robot starts at coordinate `(0, 0)` facing north. The current configuration uses a `5 × 5` maze and sets `(3, 3)` as the goal. These values are configurable in `main.py`.

The software is designed as a collection of modules with separate responsibilities. The main program coordinates the modules, while maze mapping, path planning, localization, sensor reading, and motor control are implemented independently.

## Features

- Grid-based maze representation.
- Three wall sensors: left, front, and right.
- Explicit wall states:
  - `True` — a wall is present.
  - `False` — a passage is confirmed open.
  - `None` — the wall state is unknown.
- Flood Fill / breadth-first search (BFS) distance calculation.
- Direction selection using the currently known maze.
- Exploration logic for choosing a promising unknown passage when no known route is available.
- Relative-to-absolute direction conversion.
- Differential motor control through PWM.
- Time-based forward movement and 90° / 180° turns.
- A main navigation loop that observes, updates the map, plans, turns, checks the front sensor again, and moves.

## Hardware

The supplied hardware-oriented code targets a **Raspberry Pi Pico 2** running MicroPython.

The project source references:

- Raspberry Pi Pico 2 microcontroller.
- DRV8833 dual H-bridge motor driver.
- Two DC motors.
- Three digital wall-detection sensors.
- GPIO and PWM interfaces provided by MicroPython.

Check `config.py` before connecting or powering the hardware. Confirm that the pin assignments match the actual wiring. Verify motor polarity and the sensors' active-low / active-high behavior before running the complete navigation program.

## Software and Dependencies

### On the Raspberry Pi Pico 2

Install a compatible MicroPython firmware on the board.

The robot firmware uses MicroPython modules such as:

- `machine`
- `time`
- `collections`

These are part of the MicroPython environment; they are **not installed with pip**.

The root `requirements.txt` is intended for desktop-side Python tools only. It is not used to install packages on the Pico.

### On a desktop computer

The supplied hardware firmware is not directly executable in standard desktop Python because it imports MicroPython's `machine` module and uses physical GPIO/PWM.

The provided source bundle does not include the desktop simulator or visualization modules. If a Pygame-based simulator is added to this repository, install its dependency with:

```bash
python -m pip install -r requirements.txt
```

If the repository does not contain a Pygame-based simulator, no third-party desktop package is required by the supplied firmware modules.

## Repository Structure

The following describes the modules included in the supplied Raspberry Pi source bundle. If the GitHub repository contains additional folders or files, update this tree to match the committed repository.

```text
Micromouse/
├── main.py
├── config.py
├── maze_by_Max.py
├── floodfill_by_Max.py
├── localization_by_Max.py
├── sensors.py
├── motors_by_Max.py
├── movement_by_Max.py
├── test_motors.py
├── test_sensors.py
├── README.md
└── requirements.txt
```

### Module Responsibilities

| File | Responsibility |
|---|---|
| `main.py` | Main navigation loop and integration of all modules |
| `config.py` | GPIO pin assignments, PWM frequency, motor speeds, and movement timing |
| `maze_by_Max.py` | Maze representation and wall-state management |
| `floodfill_by_Max.py` | BFS distance calculation and next-direction selection |
| `localization_by_Max.py` | Robot position, orientation, and relative direction updates |
| `sensors.py` | Reading the left, front, and right wall sensors |
| `motors_by_Max.py` | Low-level motor direction and PWM control |
| `movement_by_Max.py` | High-level forward movement and turning functions |
| `test_motors.py` | Interactive motor checks / calibration |
| `test_sensors.py` | Continuous sensor-reading test |

## Configuration

Before running the robot, review the following settings:

- `WIDTH` and `HEIGHT` in `main.py` — maze dimensions.
- `GOAL` in `main.py` — target cell coordinate(s).
- GPIO pin assignments in `config.py`.
- PWM frequency and default motor speed in `config.py`.
- Forward movement and turning durations in `config.py`.

Coordinates use `(x, y)`, with `(0, 0)` in the top-left corner. The x-coordinate increases to the right, and the y-coordinate increases downward.

Directions are represented by `"N"`, `"E"`, `"S"`, and `"W"`.

## Running on Raspberry Pi Pico 2

1. Install MicroPython firmware compatible with the Raspberry Pi Pico 2.
2. Connect the Pico 2 to the computer.
3. Open the board using a MicroPython-compatible editor or serial tool (for example, Thonny).
4. Copy all required project `.py` files to the board, keeping the module files together.
5. Check the GPIO assignments and motor timing values in `config.py`.
6. Run `test_sensors.py` and confirm that the three sensors report the expected values.
7. Run `test_motors.py` with the robot safely lifted or wheels otherwise prevented from driving the robot away. Confirm each motor's direction.
8. Place the robot at the configured start position, facing north, and run `main.py`.

**Safety:** Keep the robot's wheels clear of the floor during initial motor tests. Stop power immediately if a motor behaves unexpectedly, a driver overheats, or the robot moves in an unsafe direction.

## Testing

Run the hardware tests individually before running `main.py`.

### Sensor test

Run:

```text
test_sensors.py
```

Check that the left, front, and right readings change correctly when a wall is placed in front of each sensor. Confirm the digital signal convention expected by `sensors.py`.

### Motor test

Run:

```text
test_motors.py
```

Use the available test options to check forward, backward, and turning motor actions. Confirm motor polarity and adjust timing / speed values in `config.py`.

### Algorithm and integration checks

The maze and path-planning modules should also be checked independently. At minimum, verify:

- A wall update is mirrored to the neighboring cell.
- A known wall is never selected as a traversable passage.
- An unknown wall is not treated as an open passage.
- The goal cell has distance `0` after Flood Fill distance calculation.
- Direction conversion is correct for all four orientations.
- The estimated position changes only after a completed forward movement.
- The robot does not move forward when the front sensor reports a wall.

Record actual test outcomes before describing the robot as successfully tested. No measured maze-completion time or navigation-accuracy result is claimed by this README.

## How the Navigation Algorithm Works

The main program follows an observe–update–plan–move cycle:

1. Read the three wall sensors.
2. Convert relative sensor positions (`left`, `front`, `right`) into absolute directions.
3. Update the internal maze map.
4. Check whether the robot has reached the goal.
5. Calculate distance values from the goal using Flood Fill / BFS.
6. Select the next safe direction.
7. Turn toward the selected direction.
8. Read the sensors again after turning and update the map.
9. Check the front sensor. If a wall is detected, do not move forward in that iteration.
10. Move forward one cell and update the estimated position.

The planner uses confirmed open passages for known-route planning. Unknown passages remain distinct from confirmed open passages and are considered by the exploration logic.

## Known Limitations and Future Improvements

- Movement and turning are time-based; wheel encoders would improve repeatability.
- Motor timing must be calibrated on the actual robot and surface.
- Sensor behavior and GPIO wiring must be verified on the assembled hardware.
- A complete end-to-end test record and performance measurements should be added.
- Automated unit tests should cover maze consistency, path planning, and localization.
- A desktop simulator and visualization module could make algorithm testing easier without using the physical robot.

## Team Members

| Student ID | Name | Responsibility |
|---|---|---|
| 2026320086 | NAM VLADISLAV | Maze representation and pathfinding |
| 2026350069 | PALVANOV OTABEK KHUSINBOY UGLI | Motor control and movement |
| 2026320148 | KIM ARTUR DMITRIEVICH | Sensors and localization |
| 2026320130 | PAK MAKSIM ALEKSANDROVICH | Main program and module integration |

---

Developed as a group final project at **Korea University**.
