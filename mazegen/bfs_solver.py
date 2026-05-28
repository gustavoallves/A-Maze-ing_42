from .Cell import Cell
from collections import deque
from typing import Any


def get_neighbor(grid: list[list[Cell]],
                 cell: Cell, cx: int, cy: int,
                 width: int, height: int
                 ) -> tuple[str, int, int] | None:
    direction_dict: dict[str, tuple[int, int]] = {"N": (0, -1), "S": (0, 1),
                                                  "E": (1, 0), "W": (-1, 0)}
    for label, (dx, dy) in direction_dict.items():
        if cell.has_wall(label):
            continue
        nx, ny = cx + dx, cy + dy
        if not (nx >= 0 and nx < width):
            continue
        if not (ny >= 0 and ny < height):
            continue
        if not grid[ny][nx].visited:
            return (label, nx, ny)
    return None


def backtrack(tracking: dict[Cell, tuple[Cell, str] | None],
              actual: Cell) -> list[tuple[Cell, str]]:
    path: deque[tuple[Cell, str]] = deque()
    instruction: tuple[Cell, str] | None = tracking[actual]
    while instruction:
        previus, label = instruction
        path.appendleft((actual, label))
        actual = previus
        instruction = tracking[actual]
    return list(path)


def solve_maze(grid: list[list[Cell]], config: dict[str, Any]
               ) -> list[tuple[Cell, str]]:
    for y_list in grid:
        for cell in y_list:
            cell.visited = False
    entry_x, entry_y = config["ENTRY"]
    exit_x, exit_y = config["EXIT"]
    start = grid[entry_y][entry_x]
    start.visited = True
    tracking: dict[Cell, tuple[Cell, str] | None] = {start: None}
    cell_queue: deque[Cell] = deque([start])
    while cell_queue:
        cell = cell_queue.popleft()
        if (cell.x, cell.y) == (exit_x, exit_y):
            return backtrack(tracking, cell)
        (cx, cy) = (cell.x, cell.y)
        neighbor: tuple[str, int, int] | None = get_neighbor(grid, cell,
                                                             cx, cy,
                                                             config["WIDTH"],
                                                             config["HEIGHT"])
        while neighbor:
            (label, nx, ny) = neighbor
            grid[ny][nx].visited = True
            tracking.update({grid[ny][nx]: (cell, label)})
            cell_queue.append(grid[ny][nx])
            neighbor = get_neighbor(grid, cell, cx, cy,
                                    config["WIDTH"], config["HEIGHT"])
    return []
