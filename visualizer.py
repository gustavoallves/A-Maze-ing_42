from mazegen import Cell
from palettes import DefaultPalette
from typing import Any


def print_maze(grid: list[list[Cell]],
               maze_config: dict[str, Any],
               path: list[tuple[Cell, str]] | None = None,
               path_pattern: bool = False,
               palette: dict[str, str] | None = None) -> None:
    result: str = ""
    bottom: str = ""
    path_cells: list[Cell] = []
    if not palette:
        palette = DefaultPalette().get_chars()
    if path:
        path_cells = [cell for cell, _ in path]
    for y in range(maze_config["HEIGHT"]):
        line1: str = ""
        line2: str = ""
        for x in range(maze_config["WIDTH"]):
            lines: tuple[str, str] = get_cell_char(grid,
                                                   grid[y][x],
                                                   palette,
                                                   path_cells,
                                                   path_pattern,
                                                   maze_config["ENTRY"],
                                                   maze_config["EXIT"])
            line1 += lines[0]
            line2 += lines[1]
        line1 += palette["wall"]
        line2 += palette["wall"]
        result += line1 + "\n" + line2 + "\n"
    for x in range(maze_config["WIDTH"]):
        bottom += palette["wall"] + palette["wall"] + palette["wall"]
    result += bottom + palette["wall"]
    print(result)


def get_cell_char(grid: list[list[Cell]],
                  cell: Cell,
                  chars: dict[str, str],
                  path: list[Cell],
                  path_pattern: bool,
                  entry: tuple[int, int],
                  exit_: tuple[int, int]) -> tuple[str, str]:
    line1: str = chars["wall"]
    line2: str = ""
    path.append(grid[entry[1]][entry[0]])
    if cell.is_42:
        line1 += chars["wall"] + chars["wall"]
        line2 += chars["wall"] + chars["wall_42"] + chars["wall_42"]
        return (line1, line2)
    if cell.north:
        line1 += chars["wall"] + chars["wall"]
    else:
        if path_pattern:
            if path and cell in path and grid[cell.y - 1][cell.x] in path:
                line1 += chars["path"] + chars["path"]
            else:
                line1 += chars["open"] + chars["open"]
        else:
            line1 += chars["open"] + chars["open"]
    if cell.west:
        line2 += chars["wall"]
    else:
        if path_pattern:
            if path and cell in path and grid[cell.y][cell.x - 1] in path:
                line2 += chars["path"]
            else:
                line2 += chars["open"]
        else:
            line2 += chars["open"]
    if (cell.x, cell.y) == entry:
        line2 += chars["entry"] + chars["entry"]
    elif (cell.x, cell.y) == exit_:
        line2 += chars["exit"] + chars["exit"]
    elif path and cell in path:
        line2 += chars["path"] + chars["path"]
    else:
        line2 += chars["open"] + chars["open"]
    return (line1, line2)
