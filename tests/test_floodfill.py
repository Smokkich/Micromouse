import heapq
import os
import random
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from micromouse.maze import Maze, DX, DY, DIRECTIONS
from micromouse.floodfill import calculate_distances, choose_next_direction

DELTAS = {
    direction: (DX[direction], DY[direction])
    for direction in DIRECTIONS
}


def build_maze(width, height, open_passages):
    """Maze where only the listed ((x, y), direction) passages are open.

    Every other inner wall is known and closed.
    """
    maze = Maze(width, height)
    for y in range(height):
        for x in range(width):
            for d in "ES":
                dx, dy = DELTAS[d]
                if maze.is_valid_cell(x + dx, y + dy):
                    maze.set_wall(x, y, d, True)
    for (x, y), d in open_passages:
        maze.set_wall(x, y, d, False)
    return maze


def open_maze(width, height):
    """Fully explored maze without inner walls."""
    maze = Maze(width, height)
    for y in range(height):
        for x in range(width):
            for d in "ES":
                dx, dy = DELTAS[d]
                if maze.is_valid_cell(x + dx, y + dy):
                    maze.set_wall(x, y, d, False)
    return maze


def random_maze(width, height, rng, extra_openings=0):
    """Perfect maze (DFS) plus some extra openings (loops)."""
    maze = build_maze(width, height, [])
    seen = {(0, 0)}
    stack = [(0, 0)]
    while stack:
        x, y = stack[-1]
        options = []
        for d in DIRECTIONS:
            dx, dy = DELTAS[d]
            n = (x + dx, y + dy)
            if maze.is_valid_cell(*n) and n not in seen:
                options.append((d, n))
        if not options:
            stack.pop()
            continue
        d, n = rng.choice(options)
        maze.set_wall(x, y, d, False)
        seen.add(n)
        stack.append(n)
    for _ in range(extra_openings):
        x, y = rng.randrange(width), rng.randrange(height)
        d = rng.choice(DIRECTIONS)
        dx, dy = DELTAS[d]
        if maze.is_valid_cell(x + dx, y + dy):
            maze.set_wall(x, y, d, False)
    return maze


def reference_distances(maze, goals):
    """Independent Dijkstra implementation used as an oracle."""
    best = {}
    heap = [(0, g) for g in goals]
    heapq.heapify(heap)
    while heap:
        d, (x, y) = heapq.heappop(heap)
        if (x, y) in best:
            continue
        best[(x, y)] = d
        for direction in DIRECTIONS:
            if maze.get_wall(x, y, direction) is False:
                dx, dy = DELTAS[direction]
                heapq.heappush(heap, (d + 1, (x + dx, y + dy)))
    return best


def walk(maze, distances, x, y, heading, limit=1000):
    """Follow choose_next_direction until it returns None."""
    steps = 0
    while True:
        nxt = choose_next_direction(maze, distances, x, y, heading)
        if nxt is None:
            return x, y, steps
        assert maze.get_wall(x, y, nxt) is False  # never through a wall
        dx, dy = DELTAS[nxt]
        x, y, heading = x + dx, y + dy, nxt
        steps += 1
        assert steps < limit, "robot is looping"


def test_empty_maze_manhattan():
    maze = open_maze(4, 4)
    d = calculate_distances(maze, goals=[(3, 3)])
    assert d[3][3] == 0
    for y in range(4):
        for x in range(4):
            assert d[y][x] == (3 - x) + (3 - y)


def test_unknown_walls_are_blocked():
    maze = Maze(4, 4)  # nothing explored
    d = calculate_distances(maze, goals=[(3, 3)])
    assert d[3][3] == 0
    assert all(d[y][x] is None for y in range(4) for x in range(4)
               if (x, y) != (3, 3))
    d = calculate_distances(maze, goals=[(3, 3)], unknown_as_open=True)
    assert d[0][0] == 6


def test_known_corridor():
    # S-shaped corridor:  (0,0)-(1,0)-(1,1)-(0,1)
    maze = build_maze(2, 2, [((0, 0), "E"), ((1, 0), "S"), ((1, 1), "W")])
    d = calculate_distances(maze, goals=[(0, 1)])
    assert d == [[3, 2], [0, 1]]
    assert walk(maze, d, 0, 0, "N") == (0, 1, 3)


def test_multiple_goals():
    maze = open_maze(4, 4)
    goals = [(1, 1), (2, 2), (1, 2), (2, 1)]
    d = calculate_distances(maze, goals)
    for gx, gy in goals:
        assert d[gy][gx] == 0
    assert d[0][0] == 2 and d[3][3] == 2 and d[0][3] == 2


def test_blocked_goal_gives_none_and_no_move():
    maze = build_maze(3, 3, [((0, 0), "E"), ((1, 0), "E")])
    d = calculate_distances(maze, goals=[(2, 2)])
    assert d[0][0] is None and d[2][2] == 0
    assert choose_next_direction(maze, d, 0, 0, "N") is None
    assert choose_next_direction(maze, d, 2, 2, "N") is None  # at goal


def test_never_through_unknown_wall():
    maze = Maze(3, 1)
    maze.set_wall(0, 0, "E", False)  # (1,0)-(2,0) stays unknown
    d = calculate_distances(maze, goals=[(2, 0)], unknown_as_open=True)
    assert d == [[2, 1, 0]]
    assert choose_next_direction(maze, d, 1, 0, "E") is None


def test_tie_break_prefers_straight():
    maze = open_maze(3, 3)
    d = calculate_distances(maze, goals=[(2, 2)])
    assert choose_next_direction(maze, d, 0, 0, "E") == "E"
    assert choose_next_direction(maze, d, 0, 0, "S") == "S"
    # heading N is a wall; right turn (E) preferred over left
    assert choose_next_direction(maze, d, 0, 0, "N") == "E"
    assert choose_next_direction(maze, d, 0, 0, "W") == "S"


def test_invalid_arguments():
    maze = open_maze(2, 2)
    for args in ([], [(2, 0)]):
        try:
            calculate_distances(maze, args)
        except ValueError:
            continue
        raise AssertionError("ValueError expected")
    d = calculate_distances(maze, [(1, 1)])
    try:
        choose_next_direction(maze, d, 0, 0, "X")
    except ValueError:
        return
    raise AssertionError("ValueError expected")


def test_random_mazes_against_oracle():
    rng = random.Random(2026)
    for size, loops in [(2, 0), (4, 0), (6, 3), (9, 10), (16, 0), (16, 25)]:
        for _ in range(20):
            maze = random_maze(size, size + rng.randrange(3), rng, loops)
            goals = [(rng.randrange(maze.width), rng.randrange(maze.height))
                     for _ in range(rng.choice([1, 1, 2, 4]))]
            d = calculate_distances(maze, goals)
            ref = reference_distances(maze, goals)
            for y in range(maze.height):
                for x in range(maze.width):
                    assert d[y][x] == ref.get((x, y))
            # From every cell the walk reaches a goal in exactly d steps.
            for y in range(maze.height):
                for x in range(maze.width):
                    heading = rng.choice(DIRECTIONS)
                    ex, ey, steps = walk(maze, d, x, y, heading)
                    assert (ex, ey) in goals
                    assert steps == d[y][x]


def test_exploration_discovers_goal():
    """Robot starts knowing nothing but its own walls, like the real run."""
    rng = random.Random(7)
    for _ in range(30):
        true_maze = random_maze(8, 8, rng, extra_openings=6)
        goal = [(7, 7)]
        known = Maze(8, 8)
        x, y, heading = 0, 0, "S"
        for _step in range(2000):
            for d in DIRECTIONS:  # sense all 4 sides (simplified)
                known.set_wall(x, y, d, true_maze.get_wall(x, y, d))
            known.mark_visited(x, y)
            if (x, y) == (7, 7):
                break
            dist = calculate_distances(known, goal, unknown_as_open=True)
            nxt = choose_next_direction(known, dist, x, y, heading)
            assert nxt is not None
            dx, dy = DELTAS[nxt]
            x, y, heading = x + dx, y + dy, nxt
        assert (x, y) == (7, 7)
        # Strict rule: once explored, a safe path must exist.
        strict = calculate_distances(known, goal)
        assert strict[0][0] is not None


if __name__ == "__main__":
    for name, func in list(globals().items()):
        if name.startswith("test_"):
            func()
    print("Flood Fill tests passed!")