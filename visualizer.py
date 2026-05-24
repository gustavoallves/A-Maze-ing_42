from mazegen import Cell

def print_maze(grid: list[list[Cell]],
               maze_config: dict,
               path=None,
               palette=None) -> None:
    result: str = ""
    bottom: str = ""
    for y in range(maze_config["HEIGHT"]):
        line1: str = ""
        line2: str = ""
        for x in range(maze_config["WIDTH"]):
            cell: Cell = grid[y][x]
            line1 += "█"
            if cell.is_42 == True:
                line1 += "██"
                line2 += "███"
            else:
                if cell.north == True:
                    line1 += "██"
                else:
                    line1 += "  "
                if cell.west == True:
                    line2 += "█"
                else:
                    line2 += " "
                line2 += "  "
        result += line1 + "█\n" + line2 + "█\n"
    for x in range(maze_config["WIDTH"]):
        bottom += "███"
    result += bottom + "█"
    print(result)
