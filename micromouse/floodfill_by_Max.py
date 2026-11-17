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
    queue = deque()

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
    """Choose the best safe direction for the next move.

    Returns:
        "N", "E", "S" or "W"; None if no safe move exists.
    """

    neighbors = maze.get_neighbors(x, y)

    reachable_neighbors = [
        (nx, ny)
        for nx, ny in neighbors
        if distances[ny][nx] != -1
    ]

    if not reachable_neighbors:
        return None

    minimum = min(
        distances[ny][nx]
        for nx, ny in reachable_neighbors
    )

    closest_neighbors = [
        (nx, ny)
        for nx, ny in reachable_neighbors
        if distances[ny][nx] == minimum
    ]

    direction_map = {
        (0, -1): "N",
        (1, 0): "E",
        (0, 1): "S",
        (-1, 0): "W"
    }

    possible_directions = []

    for nx, ny in closest_neighbors:
        dx = nx - x
        dy = ny - y

        next_direction = direction_map[(dx, dy)]
        possible_directions.append(next_direction)

    def turn_cost(next_direction):
        next_index = DIRECTIONS.index(next_direction)


        difference = (next_index - DIRECTIONS.index(direction)) % 4

        return min(difference, 4 - difference)

    best_direction = min(
        possible_directions,
        key=turn_cost
    )

    return best_direction