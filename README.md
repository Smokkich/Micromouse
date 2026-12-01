# Micromouse Project

A Micromouse project developed in Python for maze exploration and navigation. The project includes two separate implementations:

- **Desktop Simulator** – a virtual Micromouse environment that allows the navigation algorithm to be tested and visualized on a computer.
- **Physical Micromouse** – a program designed to control a real robot using a Raspberry Pi Pico 2 and MicroPython.

The project uses the **Flood Fill algorithm** to calculate paths through the maze and navigate toward the goal.

---

## Project Structure

```text
Micromouse/
│
├── micromouse/                 # Physical robot implementation
│   ├── __init__.py
│   ├── config.py
│   ├── floodfill.py
│   ├── localization.py
│   ├── main.py                 # Main program for Raspberry Pi Pico 2
│   ├── maze.py
│   ├── motors.py
│   ├── movement.py
│   └── sensors.py
│
├── micromouse_sim/             # Desktop simulator implementation
│   ├── floodfill.py
│   ├── localization_by_Max.py
│   ├── maze.py
│   ├── simulator.py
│   ├── ui.py
│   └── visualization.py
│
├── tests/                      # Project tests
│
├── sim_main.py                 # Simulator entry point
├── requirements.txt            # Python dependencies
├── saved_maze.json             # Saved maze data
├── .gitignore
└── README.md
```

**Note:** Files with the `_by_Max` suffix (e.g., `maze_by_Max.py`, `floodfill_by_Max.py`) are temporary implementations created by Pak Maksim. They are intended to be replaced by the corresponding files without the suffix (e.g., `maze.py`, `floodfill.py`), which are maintained by the team members responsible for those modules.

---

## 1. Desktop Simulator

The simulator provides a virtual environment for developing, testing, and visualizing Micromouse navigation.

It is designed to run on a regular computer using standard Python. No physical robot or Raspberry Pi is required.

### Requirements

- Python 3.10 or newer
- pip
- Dependencies listed in `requirements.txt`

### Installation

1. Clone the repository:

```bash
git clone https://github.com/Smokkich/Micromouse.git
```

2. Navigate to the project directory:

```bash
cd Micromouse
```

3. Install the required dependencies:

```bash
pip install -r requirements.txt
```

### Running the Simulator

Run the following command from the project root directory:

```bash
python sim_main.py
```

The simulator can be launched using:
- Visual Studio Code
- PyCharm
- Any other IDE or terminal with a standard Python interpreter

**Important:** Only the desktop simulator is intended to run in regular Python environments such as VS Code or PyCharm. Do not use the simulator entry point to run the physical robot.

---

## 2. Physical Micromouse – Raspberry Pi Pico 2

The physical robot implementation is designed specifically for the **Raspberry Pi Pico 2** and uses **MicroPython**.

Unlike the desktop simulator, this program interacts with physical hardware, including motors and sensors. It relies on MicroPython-specific modules and Raspberry Pi Pico hardware interfaces.

### Requirements

- Raspberry Pi Pico 2
- MicroPython firmware installed on the board
- Thonny IDE (recommended)
- Motors and sensors connected to the pins specified in `micromouse/config.py`
- USB cable for connecting the Pico to a computer

### Running the Robot with Thonny

1. Connect the Raspberry Pi Pico 2 to your computer using USB.
2. Open Thonny.
3. Select the MicroPython interpreter for Raspberry Pi Pico 2.
4. Upload the `micromouse` folder and its Python modules to the Pico.
5. Open `micromouse/main.py` using Thonny.
6. Run the program.

Make sure that the hardware connections and pin assignments in `config.py` match the actual robot wiring.

### Running Directly on the Raspberry Pi Pico 2

The physical robot program can also run directly on the Pico without keeping the computer connected.

For automatic execution after powering on the board, MicroPython expects the startup file to be named `main.py` and placed in the root directory of the Pico filesystem.

If the project entry point remains inside the `micromouse` folder, create a root-level `main.py` that imports and starts the robot program. The exact import should match the package structure.

**Important:** The physical robot's `main.py` must run on the Raspberry Pi Pico 2 using MicroPython. It cannot be executed as a regular Python script in VS Code, PyCharm, or other desktop Python environments.

---

## 3. Navigation Algorithm

The project uses the **Flood Fill algorithm** for maze navigation.

The general navigation process is:

1. Initialize the maze and the robot's starting position.
2. Read sensor data to detect surrounding walls.
3. Update the internal maze representation.
4. Calculate distances from maze cells to the goal using Flood Fill.
5. Select the next cell based on the calculated distances.
6. Determine the required movement direction.
7. Execute the movement using the robot's motors.
8. Repeat the process until the goal is reached.

The simulator provides a virtual environment for testing the navigation logic, while the physical implementation uses real sensor readings and motor control.

---

## 4. Configuration

Before running the physical robot, check the configuration in:

```text
micromouse/config.py
```

This file contains hardware-related settings, including pin assignments and motor configuration.

Make sure that these settings correspond to the actual connections on your Raspberry Pi Pico 2.

---

## 5. Important Notes

- `sim_main.py` is the entry point for the desktop simulator.
- `micromouse/main.py` is the entry point for the physical robot.
- The simulator uses standard Python and can run in VS Code, PyCharm, or a terminal.
- The physical robot program requires MicroPython and Raspberry Pi Pico 2 hardware.
- Do not run the physical robot's `main.py` using a regular desktop Python interpreter.
- The simulator and physical robot have separate implementations and should be configured and executed independently.

---

## 6. Technologies Used

- Python
- MicroPython
- Raspberry Pi Pico 2
- Pygame
- Flood Fill algorithm
- Git and GitHub

---

## 7. Team Members

| Name | Student ID | Department |
|---|---|---|
| NAM VLADISLAV | 2026320086 | Computer Science and Engineering |
| PALVANOV OTABEK KHUSINBOY UGLI | 2026350069 | Division of Smart Security |
| KIM ARTUR DMITRIEVICH | 2026320148 | Computer Science and Engineering |
| PAK MAKSIM ALEKSANDROVICH | 2026320130 | Computer Science and Engineering |

**Institution:** Korea University

---

## 8. Repository

GitHub: https://github.com/Smokkich/Micromouse
