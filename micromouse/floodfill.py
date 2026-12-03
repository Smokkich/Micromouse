"""Flood Fill: distances to the goal and choice of the next move.

Distances are stored as distances[y][x] (row = y, column = x), the same
layout as the grid in the documentation. Unreachable cells hold -1.

Rule for unknown walls (project-wide): an unknown wall (None) is treated
as impassable when building known routes. If the goal is not reachable
through known passages, choose_next_direction selects a promising unknown
passage to inspect.
"""

from collections import deque

DIRECTIONS = ("N", "E", "S", "W")

DX = {
    "N": 0,
    "E": 1,
    "S": 0,
    "W": -1,
}

DY = {
    "N": -1,
    "E": 0,
    "S": 1,
    "W": 0,
}

# Reverse lookup from (dx, dy) step to direction name.
_DIRECTION_MAP = {
    (DX[d], DY[d]): d for d in DIRECTIONS
}

# Tie-breaker preference on equal turn cost: straight (0), right (1), left (3), back (2).
_TURN_PREFERENCE = {0: 0, 1: 1, 3: 2, 2: 3}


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
        goal elsewhere, -1 if the cell cannot be reached.

    Raises:
        ValueError: goals is empty or contains a cell outside the maze.
    """
    if not goals:
        raise ValueError("at least one goal is required")

    distances = [
        [-1 for _ in range(maze.width)]
        for _ in range(maze.height)
    ]
    queue = deque((), maze.width * maze.height)

    for gx, gy in goals:
        if not maze.is_valid_cell(gx, gy):
            raise ValueError("goal (%r, %r) is outside the maze" % (gx, gy))
        if distances[gy][gx] == -1:
            distances[gy][gx] = 0
            queue.append((gx, gy))

    while queue:
        x, y = queue.popleft()
        step = distances[y][x] + 1
        for nx, ny in maze.get_neighbors(x, y, unknown_as_open):
            if distances[ny][nx] == -1:
                distances[ny][nx] = step
                queue.append((nx, ny))

    return distances


def choose_next_direction(maze, distances, x, y, direction):
    """Choose the best direction toward the goal.

    First, use the shortest known open route (walls strictly False).
    If the goal is not reachable through known passages, approach an
    unknown passage (None) that looks most promising. Among directions
    with equal cost, the one needing the fewest turns wins.

    Args:
        maze: Maze object.
        distances: Result of calculate_distances().
        x, y: Current cell.
        direction: Current heading, "N", "E", "S" or "W".

    Returns:
        "N", "E", "S" or "W"; None if no move exists (current cell
        is a goal or every way is blocked).
    """
    if direction not in DIRECTIONS:
        raise ValueError("invalid direction: %r" % (direction,))
    if not maze.is_valid_cell(x, y):
        raise ValueError("cell (%r, %r) is outside the maze" % (x, y))

    current_distance = distances[y][x]
    if current_distance == 0:
        return None

    start_idx = DIRECTIONS.index(direction)

    def turn_priority(next_direction):
        diff = (DIRECTIONS.index(next_direction) - start_idx) % 4
        return (min(diff, 4 - diff), _TURN_PREFERENCE[diff])

    # Find all goal cells in the distance map.
    goals = [
        (gx, gy)
        for gy in range(maze.height)
        for gx in range(maze.width)
        if distances[gy][gx] == 0
    ]

    # Compatibility with manually supplied distance maps without a 0 cell.
    if not goals:
        reachable_neighbors = []
        for nx, ny in maze.get_neighbors(x, y):
            neighbor_dist = distances[ny][nx]
            if neighbor_dist == -1:
                continue
            next_dir = _DIRECTION_MAP[(nx - x, ny - y)]
            reachable_neighbors.append((neighbor_dist, turn_priority(next_dir), next_dir))

        if not reachable_neighbors:
            return None
        return min(reachable_neighbors)[2]

    # --------------------------------------------------
    # 1. Try to follow the shortest known open route.
    # --------------------------------------------------
    reachable_neighbors = []
    for nx, ny in maze.get_neighbors(x, y):
        neighbor_dist = distances[ny][nx]
        if neighbor_dist == -1:
            continue
        if current_distance != -1 and neighbor_dist >= current_distance:
            continue

        next_dir = _DIRECTION_MAP[(nx - x, ny - y)]
        reachable_neighbors.append((neighbor_dist, turn_priority(next_dir), next_dir))

    if reachable_neighbors:
        return min(reachable_neighbors)[2]

    # --------------------------------------------------
    # 2. Goal is not reachable through known passages.
    #    Search for the most promising unknown passage.
    # --------------------------------------------------
    queue = deque([(x, y)], maze.width * maze.height)
    visited = {(x, y)}
    first_directions = {}
    path_distances = {(x, y): 0}

    while queue:
        cx, cy = queue.popleft()
        for nx, ny in maze.get_neighbors(cx, cy):
            next_cell = (nx, ny)
            if next_cell in visited:
                continue

            visited.add(next_cell)
            path_distances[next_cell] = path_distances[(cx, cy)] + 1

            if (cx, cy) == (x, y):
                first_directions[next_cell] = _DIRECTION_MAP[(nx - x, ny - y)]
            else:
                first_directions[next_cell] = first_directions[(cx, cy)]

            queue.append(next_cell)

    frontier_candidates = []
    for cx, cy in visited:
        for candidate in DIRECTIONS:
            nx = cx + DX[candidate]
            ny = cy + DY[candidate]

            if not maze.is_valid_cell(nx, ny):
                continue

            # Only unknown passages can be exploration candidates.
            if maze.get_wall(cx, cy, candidate) is not None:
                continue

            remaining_distance = min(
                abs(nx - gx) + abs(ny - gy)
                for gx, gy in goals
            )
            estimated_cost = path_distances[(cx, cy)] + 1 + remaining_distance

            if (cx, cy) == (x, y):
                first_dir = candidate
            else:
                first_dir = first_directions[(cx, cy)]

            frontier_candidates.append((
                estimated_cost,
                path_distances[(cx, cy)],
                turn_priority(first_dir),
                turn_priority(candidate),
                first_dir,
            ))

    # Prefer approaching an unknown passage via known open cells first.
    candidates_beyond_current = [
        c for c in frontier_candidates if c[1] > 0
    ]
    if candidates_beyond_current:
        frontier_candidates = candidates_beyond_current

    if not frontier_candidates:
        return None

    return min(frontier_candidates)[4]