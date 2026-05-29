"""
Módulo responsável pela execução do menu interativo do sistema no terminal.
"""

from mazegen import MazeGenerator, Cell
from palettes import PacmanPalette
from visualizer import print_maze
from mazegen import solve_maze
from mazegen import write_output
from typing import Any
import os


def run_menu(config: dict[str, Any]) -> None:
    """
    Inicia e controla o loop do menu interativo, permitindo visualizar,
    regerar, aplicar sementes, ocultar/exibir caminhos e alterar paletas.

    Parameters
    ----------
    config : dict[str, Any]
        Dicionário contendo as configurações de
        base do labirinto lidas no parser.
    """
    generator: MazeGenerator = MazeGenerator(config["WIDTH"],
                                             config["HEIGHT"],
                                             config["ENTRY"],
                                             config["EXIT"],
                                             config["PERFECT"])
    if "SEED" in config.keys():
        generator.set_seed(config["SEED"])
    grid: list[list[Cell]] = generator.generate()
    if not grid:
        print("Closing program, Have a Amazeing day!")
        return
    path: list[tuple[Cell, str]] = solve_maze(grid, config)
    write_output("output_maze.txt", config, path, generator.encode_to_hex())
    show_path: bool = False
    path_pattern: bool = False
    palette_list: list[dict[str, str] | None] = [None,
                                                 PacmanPalette().get_chars()]
    palette_index: int = 0
    while True:
        os.system("cls" if os.name == "nt" else "clear")
        if show_path:
            print_maze(grid, config, path, path_pattern,
                       palette_list[palette_index])
        else:
            print_maze(grid, config, None, False, palette_list[palette_index])
            print("\n")
        if config["WIDTH"] < 7 or config["HEIGHT"] < 5:
            print("Warning: the maze is too small for the 42 pattern"
                  " (minimum of 7 wide and 5 high)")
        print("=== A-Maze-Ing ===")
        print("1. Re-generate a new maze")
        print("2. Show/Hide path from entry to exit")
        print("3. Rotate maze colors")
        print("4. Apply seed")
        print("5. Change path pattern")
        print("6. Quit")
        choice: int | None = None
        while choice is None:
            try:
                choice = int(input("Choice? (1-6): "))
                if choice < 1 or choice > 6:
                    print("Error: choose a valid option number (1-6)")
                    choice = None
            except ValueError:
                print("Error: choose a valid option number (1-6)")
                choice = None
        if choice == 1:
            generator.set_seed(None)
            grid = generator.generate()
            path = solve_maze(grid, config)
            write_output("output_maze.txt", config, path,
                         generator.encode_to_hex())
        elif choice == 2:
            show_path = not show_path
        elif choice == 3:
            palette_index += 1
            if palette_index == len(palette_list):
                palette_index = 0
        elif choice == 4:
            seed: int | None = None
            while seed is None:
                try:
                    seed = int(input("Enter seed number: "))
                except ValueError:
                    print("Error: seed must be a valid integer (base 10)")
                    seed = None
            generator.set_seed(seed)
            grid = generator.generate()
            path = solve_maze(grid, config)
            write_output("output_maze.txt", config, path,
                         generator.encode_to_hex())
        elif choice == 5:
            path_pattern = not path_pattern
        elif choice == 6:
            print("Closing program, Have a Amazeing day!")
            break
