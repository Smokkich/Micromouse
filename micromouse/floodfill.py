"""Flood Fill: distances to the goal and choice of the next move.

Distances are stored as distances[y][x] (row = y, column = x), the same
layout as the grid in the documentation. Unreachable cells hold None.

Rule for unknown walls (project-wide): an unknown wall (None) is treated
as impassable. A route is built only through walls known to be open.
"""

from maze import DELTAS, DIRECTIONS

# Order of preference on equal distance: straight, right, left, back.
# Fewer turns means a faster robot.
_TURN_PREFERENCE = [0, 1, 3, 2]


def calculate_distances(maze, goals, unknown_as_open=False):
    """Calculate distances (in cells) from one or more goal cells.

    Args:
        maze: Maze object.
        goals: List of goal coordinates, e.g. [(7, 7)].
        unknown_as_open: Optional. If True, unknown walls count as open.
            Default False = the project rule (unknown is a wall). Use True
            only to plan exploration, never for a safe final run.

    Returns:
        2D list distances[y][x]: 0 at goals, number of steps to the nearest
        goal elsewhere, None if the cell cannot be reached.

    Raises:
        ValueError: goals is empty or contains a cell outside the maze.
    """
    if not goals:
        raise ValueError("at least one goal is required")

    distances = [[None] * maze.width for _ in range(maze.height)]
    queue = []
    for gx, gy in goals:
        if not maze.is_valid_cell(gx, gy):
            raise ValueError("goal (%r, %r) is outside the maze" % (gx, gy))
        if distances[gy][gx] is None:
            distances[gy][gx] = 0
            queue.append((gx, gy))

    head = 0
    while head < len(queue):
        x, y = queue[head]
        head += 1
        step = distances[y][x] + 1
        for nx, ny in maze.get_neighbors(x, y, unknown_as_open):
            if distances[ny][nx] is None:
                distances[ny][nx] = step
                queue.append((nx, ny))
    return distances


def choose_next_direction(maze, distances, x, y, direction):
    """Choose the best safe direction for the next move.

    Only sides with a known open wall (False) are considered, so the
    result never goes through a wall or an unknown passage. Among sides
    leading to the lowest distance, the one needing the fewest turns wins.

    Args:
        maze: Maze object.
        distances: Result of calculate_distances().
        x, y: Current cell.
        direction: Current heading, "N", "E", "S" or "W".

    Returns:
        "N", "E", "S" or "W"; None if no safe move exists (current cell
        is a goal, is unreachable, or every way forward is blocked).
    """
    if direction not in DELTAS:
        raise ValueError("invalid direction: %r" % (direction,))
    if not maze.is_valid_cell(x, y):
        raise ValueError("cell (%r, %r) is outside the maze" % (x, y))

    current = distances[y][x]
    if current is None or current == 0:
        return None

    start = DIRECTIONS.index(direction)
    best_direction = None
    best_distance = current  # a move must strictly improve the distance
    for offset in _TURN_PREFERENCE:
        candidate = DIRECTIONS[(start + offset) % 4]
        if maze.get_wall(x, y, candidate) is not False:
            continue
        dx, dy = DELTAS[candidate]
        d = distances[y + dy][x + dx]
        if d is not None and d < best_distance:
            best_distance = d
            best_direction = candidate
    return best_direction