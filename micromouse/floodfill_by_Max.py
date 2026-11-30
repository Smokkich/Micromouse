from collections import deque

"""Flood Fill distance calculation and safe direction selection."""

DIRECTIONS = ["N", "E", "S", "W"]


def calculate_distances(maze, goals):
    """Calculate distances from one or more goal cells.

    Args:
        maze: Maze object.
        goals: List of goal coordinates, e.g. [(7, 7)].

    Returns:
        2D list of distance values.
    """

    # 1. Create a 2D distance table
    distances = [
        [-1 for x in range(maze.width)]
        for y in range(maze.height)
    ]

    # 2. Create a queue
    queue = deque((), maze.width * maze.height)

    # 3. Initialize goal cells
    for x, y in goals:
        queue.append((x, y))
        distances[y][x] = 0

    # 4. BFS algorithm
    while queue:
        x, y = queue.popleft()

        for nx, ny in maze.get_neighbors(x, y):
            if distances[ny][nx] == -1:
                distances[ny][nx] = distances[y][x] + 1
                queue.append((nx, ny))

    # 5. Return distances
    return distances



def choose_next_direction(maze, distances, x, y, direction):
    """Choose the next direction toward the goal.

    First, use the shortest known open route.
    If the goal is not reachable through known passages,
    approach an unknown passage that looks promising.

    Unknown passages are never treated as open.
    The returned unknown direction must be checked by sensors
    before the robot moves.
    """

    if direction not in DIRECTIONS:
        raise ValueError("Invalid robot direction")

    if not maze.is_valid_cell(x, y):
        raise ValueError("Robot position is outside the maze")

    if distances[y][x] == 0:
        return None

    direction_map = {
        (0, -1): "N",
        (1, 0): "E",
        (0, 1): "S",
        (-1, 0): "W"
    }

    offsets = {
        "N": (0, -1),
        "E": (1, 0),
        "S": (0, 1),
        "W": (-1, 0)
    }

    def turn_cost(next_direction):
        difference = (
            DIRECTIONS.index(next_direction)
            - DIRECTIONS.index(direction)
        ) % 4

        return min(difference, 4 - difference)

    # Find all goal cells in the distance map.
    goals = [
        (goal_x, goal_y)
        for goal_y in range(maze.height)
        for goal_x in range(maze.width)
        if distances[goal_y][goal_x] == 0
    ]

    if not goals:
        # Compatibility with manually supplied distance maps
        # that do not contain a goal cell (distance == 0).
        reachable_neighbors = []

        for nx, ny in maze.get_neighbors(x, y):
            neighbor_distance = distances[ny][nx]

            if neighbor_distance == -1:
                continue

            dx = nx - x
            dy = ny - y
            next_direction = direction_map[(dx, dy)]

            reachable_neighbors.append(
                (neighbor_distance, next_direction)
            )

        if not reachable_neighbors:
            return None

        minimum_distance = min(
            distance
            for distance, _ in reachable_neighbors
        )

        best_directions = [
            next_direction
            for distance, next_direction in reachable_neighbors
            if distance == minimum_distance
        ]

        return min(best_directions, key=turn_cost)

    # --------------------------------------------------
    # 1. Try to follow the shortest known open route.
    # --------------------------------------------------

    current_distance = distances[y][x]

    reachable_neighbors = []

    for nx, ny in maze.get_neighbors(x, y):
        neighbor_distance = distances[ny][nx]

        if neighbor_distance == -1:
            continue

        # The next cell must bring us closer to the goal.
        if (
            current_distance != -1
            and neighbor_distance >= current_distance
        ):
            continue

        dx = nx - x
        dy = ny - y

        next_direction = direction_map[(dx, dy)]

        reachable_neighbors.append(
            (neighbor_distance, next_direction)
        )

    if reachable_neighbors:
        minimum_distance = min(
            distance
            for distance, _ in reachable_neighbors
        )

        best_directions = [
            next_direction
            for distance, next_direction in reachable_neighbors
            if distance == minimum_distance
        ]

        return min(best_directions, key=turn_cost)

    # --------------------------------------------------
    # 2. The goal is not reachable through known passages.
    #    Search for the most promising unknown passage.
    # --------------------------------------------------

    queue = deque([(x, y)], maze.width * maze.height)

    visited = {(x, y)}

    # Store the first direction from the robot's position
    # to every reachable cell.
    first_directions = {}

    path_distances = {(x, y): 0}

    while queue:
        current_x, current_y = queue.popleft()

        for nx, ny in maze.get_neighbors(current_x, current_y):
            next_cell = (nx, ny)

            if next_cell in visited:
                continue

            visited.add(next_cell)

            path_distances[next_cell] = (
                path_distances[(current_x, current_y)] + 1
            )

            if (current_x, current_y) == (x, y):
                first_directions[next_cell] = direction_map[
                    (nx - x, ny - y)
                ]
            else:
                first_directions[next_cell] = (
                    first_directions[(current_x, current_y)]
                )

            queue.append(next_cell)

    frontier_candidates = []

    for cell_x, cell_y in visited:

        for candidate in DIRECTIONS:
            dx, dy = offsets[candidate]

            next_x = cell_x + dx
            next_y = cell_y + dy

            if not maze.is_valid_cell(next_x, next_y):
                continue

            # Only unknown passages can be exploration candidates.
            if maze.get_wall(cell_x, cell_y, candidate) is not None:
                continue

            # Estimate how promising this passage is.
            remaining_distance = min(
                abs(next_x - goal_x) + abs(next_y - goal_y)
                for goal_x, goal_y in goals
            )

            estimated_cost = (
                path_distances[(cell_x, cell_y)]
                + 1
                + remaining_distance
            )

            if (cell_x, cell_y) == (x, y):
                first_direction = candidate
            else:
                first_direction = first_directions[
                    (cell_x, cell_y)
                ]

            frontier_candidates.append((
                estimated_cost,
                path_distances[(cell_x, cell_y)],
                turn_cost(first_direction),
                turn_cost(candidate),
                first_direction
            ))

    # If another reachable cell has an unknown passage,
    # prefer approaching it through known open passages
    # instead of checking an unknown passage immediately.
    candidates_beyond_current = [
        candidate
        for candidate in frontier_candidates
        if candidate[1] > 0
    ]

    if candidates_beyond_current:
        frontier_candidates = candidates_beyond_current

    if not frontier_candidates:
        return None

    best_candidate = min(frontier_candidates)
    return best_candidate[4]
