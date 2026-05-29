"""
Módulo responsável por exportar os resultados do labirinto gerado e resolvido.
"""

from .Cell import Cell
from typing import Any


def write_output(file_path: str, config: dict[str, Any],
                 path: list[tuple[Cell, str]],
                 hex_grid: str) -> None:
    """
    Escreve a representação do labirinto, pontos de entrada/saída e o caminho
    percorrido em um arquivo de texto.

    Parameters
    ----------
    file_path : str
        O caminho e nome do arquivo de saída.
    config : dict[str, Any]
        Dicionário de configurações contendo a
        entrada ('ENTRY') e saída ('EXIT').
    path : list[tuple[Cell, str]]
        O caminho percorrido da entrada à saída, como uma lista de tuplas.
    hex_grid : str
        A representação do labirinto codificada em formato hexadecimal.
    """
    (entry_x, entry_y) = config["ENTRY"]
    (exit_x, exit_y) = config["EXIT"]
    output: str = hex_grid
    output += f"\n\n{entry_x},{entry_y}\n{exit_x},{exit_y}\n"
    for _, instruction in path:
        output += instruction
    output += "\n"
    with open(file_path, "w") as file:
        file.write(output)
