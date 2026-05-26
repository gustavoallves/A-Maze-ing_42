from mazegen import MazeGenerator, Cell
from palettes import PacmanPalette
from visualizer import print_maze
from bfs_solver import solve_maze
from output_writer import write_output
import os


def run_menu(config: dict) -> None:
    generator: MazeGenerator = MazeGenerator(config["WIDTH"],
                                             config["HEIGHT"],
                                             config["ENTRY"],
                                             config["EXIT"],
                                             "DFS", config["PERFECT"])
    grid: list[list[Cell]] = generator.generate()
    if not grid:
        print("Closing program, Have a Amazeing day!")
        return
    path: list[tuple[Cell, str]] = solve_maze(grid, config)
    write_output("output_maze.txt", config, path, generator.encode_to_hex())
    show_path: bool = False
    palette_list: list[dict[str, str] | None] = [None,
                                                 PacmanPalette().get_chars()]
    palette_index: int = 0
    while True:
        os.system("cls" if os.name == "nt" else "clear")
        if show_path:
            print_maze(grid, config, path, palette_list[palette_index])
        else:
            print_maze(grid, config, None, palette_list[palette_index])
        print("\n=== A-Maze-Ing ===")
        print("1. Re-generate a new maze")
        print("2. Show/Exit path from entry to exit")
        print("3. Rotate maze colors")
        print("4. Quit")
        choice: int | None = None
        while choice is None:
            try:
                choice = int(input("Choice? (1-4): "))
                if choice < 1 or choice > 4:
                    print("Error: choose a valid option number (1-4)")
                    choice = None
            except ValueError:
                print("Error: choose a valid option number (1-4)")
                choice = None
        if choice == 1:
            grid = generator.generate()
            path = solve_maze(grid, config)
            write_output("output_maze.txt", config, path, generator.encode_to_hex())
        elif choice == 2:
            show_path = not show_path
        elif choice == 3:
            palette_index += 1
            if palette_index == len(palette_list):
                palette_index = 0
        elif choice == 4:
            print("Closing program, Have a Amazeing day!")
            break
