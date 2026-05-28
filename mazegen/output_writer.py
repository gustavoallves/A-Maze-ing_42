from .Cell import Cell
from typing import Any


def write_output(file_path: str, config: dict[str, Any],
                 path: list[tuple[Cell, str]],
                 hex_grid: str) -> None:
    (entry_x, entry_y) = config["ENTRY"]
    (exit_x, exit_y) = config["EXIT"]
    output: str = hex_grid
    output += f"\n\n{entry_x},{entry_y}\n{exit_x},{exit_y}\n"
    for _, instruction in path:
        output += instruction
    output += "\n"
    with open(file_path, "w") as file:
        file.write(output)
