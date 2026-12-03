import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from micromouse.maze import Maze, DIRECTIONS


def expect_error(func, *args):
    try:
        func(*args)
    except ValueError:
        return
    raise AssertionError("ValueError expected")


def test_wall_symmetry():
    maze = Maze(4, 4)
    maze.set_wall(0, 0, "E", True)
    assert maze.get_wall(0, 0, "E") is True
    assert maze.get_wall(1, 0, "W") is True
    maze.set_wall(1, 0, "W", False)
    assert maze.get_wall(0, 0, "E") is False
    maze.set_wall(2, 2, "S", True)
    assert maze.get_wall(2, 3, "N") is True
    maze.set_wall(2, 2, "S", None)
    assert maze.get_wall(2, 3, "N") is None


def test_initial_state():
    maze = Maze(3, 2)
    for x in range(3):
        assert maze.get_wall(x, 0, "N") is True
        assert maze.get_wall(x, 1, "S") is True
    for y in range(2):
        assert maze.get_wall(0, y, "W") is True
        assert maze.get_wall(2, y, "E") is True
    assert maze.get_wall(1, 0, "E") is None
    assert maze.get_wall(1, 0, "S") is None
    assert maze.get_neighbors(1, 0) == []


def test_coordinates_orientation():
    # y grows downwards: "N" of (1, 1) is (1, 0), "E" is (2, 1).
    maze = Maze(3, 3)
    maze.set_wall(1, 1, "N", False)
    maze.set_wall(1, 1, "E", False)
    assert maze.get_neighbors(1, 1) == [(1, 0), (2, 1)]
    assert maze.get_wall(1, 0, "S") is False


def test_neighbors_unknown_and_walls():
    maze = Maze(3, 3)
    maze.set_wall(1, 1, "N", False)
    maze.set_wall(1, 1, "E", True)
    assert maze.get_neighbors(1, 1) == [(1, 0)]
    assert maze.get_neighbors(1, 1, unknown_as_open=True) == [
        (1, 0), (1, 2), (0, 1)]


def test_validation():
    maze = Maze(4, 4)
    assert maze.is_valid_cell(0, 0) and maze.is_valid_cell(3, 3)
    assert not maze.is_valid_cell(-1, 0) and not maze.is_valid_cell(0, 4)
    expect_error(maze.get_wall, 4, 0, "N")
    expect_error(maze.get_wall, 0, 0, "X")
    expect_error(maze.set_wall, 0, 0, "N", False)   # border stays closed
    expect_error(maze.set_wall, 0, 0, "E", 1)       # not a bool / None
    expect_error(Maze, 0, 5)
    maze.set_wall(0, 0, "N", True)                  # already a wall: ok


def test_visited():
    maze = Maze(4, 4)
    assert maze.is_visited(2, 1) is False
    maze.mark_visited(2, 1)
    assert maze.is_visited(2, 1) is True
    assert maze.is_visited(1, 2) is False


if __name__ == "__main__":
    for name, func in list(globals().items()):
        if name.startswith("test_"):
            func()
    print("Maze tests passed!")