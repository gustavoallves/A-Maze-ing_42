"""
Módulo responsável por resolver o labirinto utilizando o algoritmo
de Busca em Largura (Breadth-First Search - BFS).
"""

from .Cell import Cell
from collections import deque
from typing import Any


def get_neighbor(grid: list[list[Cell]],
                 cell: Cell, cx: int, cy: int,
                 width: int, height: int
                 ) -> tuple[str, int, int] | None:
    """
    Encontra um vizinho não visitado e acessível (sem parede bloqueando)
    para a célula atual.

    Parameters
    ----------
    grid : list[list[Cell]]
        A grade 2D do labirinto.
    cell : Cell
        A célula atual a partir da qual os vizinhos serão verificados.
    cx : int
        Coordenada horizontal (X) da célula atual.
    cy : int
        Coordenada vertical (Y) da célula atual.
    width : int
        Largura total do labirinto.
    height : int
        Altura total do labirinto.

    Returns
    -------
    tuple[str, int, int] | None
        Uma tupla contendo a direção ('N', 'S', 'E', 'W')
        e as coordenadas (nx, ny) do vizinho encontrado.
        Retorna None se não houver vizinhos acessíveis.
    """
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
    """
    Reconstrói o caminho percorrido da entrada à saída usando o
    dicionário de rastreamento.

    Parameters
    ----------
    tracking : dict[Cell, tuple[Cell, str] | None]
        Dicionário que mapeia cada célula visitada para a célula
        anterior e a direção tomada.
    actual : Cell
        A célula final (saída) a partir da qual o
        caminho será rastreado de volta.

    Returns
    -------
    list[tuple[Cell, str]]
        Lista de tuplas contendo a célula e a direção tomada para chegar nela,
        representando o caminho ordenado do início ao fim.
    """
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
    """
    Resolve o labirinto encontrando o menor caminho
    da entrada até a saída usando BFS.

    Parameters
    ----------
    grid : list[list[Cell]]
        A grade do labirinto a ser resolvida.
    config : dict[str, Any]
        Dicionário contendo as configurações (ex: ENTRY, EXIT, WIDTH, HEIGHT).

    Returns
    -------
    list[tuple[Cell, str]]
        Uma lista representando o caminho encontrado da entrada à saída,
        ou uma lista vazia se não houver caminho possível.
    """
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
