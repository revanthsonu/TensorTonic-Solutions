def move(grid: list[str], position: list[int], action: int) -> dict:
    """
    Returns the next position as [row, column] and whether the move was blocked.
    """
    deltas = [(-1, 0), (0, 1), (1, 0), (0, -1)]  # up, right, down, left
    row, col = position
    dr, dc = deltas[action]
    new_row, new_col = row + dr, col + dc

    in_bounds = 0 <= new_row < len(grid) and 0 <= new_col < len(grid[0])
    if not in_bounds or grid[new_row][new_col] == '#':
        return {"position": [row, col], "blocked": True}
    return {"position": [new_row, new_col], "blocked": False}
