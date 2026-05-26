from typing import Optional
from .Cell import Cell
import random

class MazeGenerator:
    _DIRECTIONS: dict[str, tuple[int, int]] = {
        'N': (0, -1),
        'S': (0, 1),
        'E': (1, 0),
        'W': (-1, 0),
    }

    _PATTERN_42: list[list[int]] = [
        [1, 0, 0, 1, 1, 1, 1],
        [1, 0, 1, 0, 0, 0, 1],
        [1, 1, 1, 0, 1, 1, 1],
        [0, 0, 1, 0, 1, 0, 0],
        [0, 0, 1, 0, 1, 1, 1],
    ]

    _OPPOSITE: dict[str, str] = {
    'N': 'S',
    'S': 'N',
    'E': 'W',
    'W': 'E'
    }

    def __init__(
        self,
        width: int,
        height: int,
        entry: tuple[int, int],
        exit_pos: tuple[int, int],
        algorithm: str = "DFS",
        perfect: bool = True,
        seed: Optional[int] = None
        ) -> None:
        """
        Initialize the maze generator and validate its parameters.

        Parameters
        ----------
        width : int
            Number of cells along the horizontal axis. Must be positive.
        height : int
            Number of cells along the vertical axis. Must be positive.
        entry : tuple of int
            Coordinates ``(x, y)`` of the entry point. Must lie within the
            grid bounds.
        exit_pos : tuple of int
            Coordinates ``(x, y)`` of the exit point. Must lie within the
            grid bounds and differ from ``entry``.
        algorithm : str, optional
            Algorithm used for generation. Currently only ``'DFS'`` is
            supported. Default is ``'DFS'``.
        perfect : bool, optional
            Whether the resulting maze should be perfect. Default is True.
        seed : int or None, optional
            Seed for the internal random number generator. ``None`` yields
            a non-reproducible maze. Default is None.

        Raises
        ------
        ValueError
            If ``width`` or ``height`` is not positive, if ``entry`` or
            ``exit_pos`` falls outside the grid bounds, if ``entry`` equals
            ``exit_pos``, or if ``algorithm`` is not supported.
        """

        self._validate_parameters(width, height, entry, exit_pos, algorithm)

        self.width: int = width
        self.height: int = height
        self.entry: tuple[int, int] = entry
        self.exit_pos: tuple[int, int] = exit_pos
        self.algorithm: str = algorithm
        self.perfect: bool = perfect
        self._seed: Optional[int] = seed

        self._grid: Optional[list[list[Cell]]] = None
        self._rng: random.Random = random.Random(seed)


    def _validate_parameters(
        self,
        width: int,
        height: int,
        entry: tuple[int, int],
        exit_pos: tuple[int, int],
        algorithm: str
        ) -> None:
        """
        Validate the constructor parameters.

        Parameters
        ----------
        width : int
            Number of cells along the horizontal axis.
        height : int
            Number of cells along the vertical axis.
        entry : tuple of int
            Coordinates ``(x, y)`` of the entry point.
        exit_pos : tuple of int
            Coordinates ``(x, y)`` of the exit point.
        algorithm : str
            Algorithm identifier.

        Raises
        ------
        ValueError
            If any parameter fails its validation rule.
        """
        if width <= 0 or height <= 0:
            raise ValueError(f"Width({width}) and height({height}) must be positive integers")
        if not (0 <= entry[0] < width and 0 <= entry[1] < height):
            raise ValueError(f"Entry position ({entry}) must be within the maze bounds")
        if not (0 <= exit_pos[0] < width and 0 <= exit_pos[1] < height):
            raise ValueError(f"Exit position ({exit_pos}) must be within the maze bounds")
        if entry == exit_pos:
            raise ValueError(f"Entry position ({entry}) and exit position ({exit_pos}) cannot be the same")
        if algorithm != "DFS":
            raise ValueError(f"Algorithm ({algorithm}) must be 'DFS'")



    def generate(self) -> list[list[Cell]]:
        self._rng = random.Random(self._seed)
        self._generate_grid()
        self._apply_42()
        self._run_dfs()
        if not self.perfect:
            self._break_walls_imperfect()
        assert self._grid is not None
        return self._grid


    def get_grid(self) -> list[list[Cell]]:
        if self._grid is None:
            raise RuntimeError("Maze not generated yet")
        return self._grid


    # Gera grid de células fechadas e não visitadas
    def _generate_grid(self) -> None:
        grid: list[list[Cell]] = []
        for y in range(self.height):
            row: list[Cell] = []
            for x in range(self.width):
                row.append(Cell(x, y))
            grid.append(row)
        self._grid = grid


    def _apply_42(self) -> None:
        """
        Mark the central '42' pattern cells as closed, visited, and is_42.

        The pattern is centered horizontally and vertically in the grid.
        Cells matching the pattern are marked so the generation algorithm
        will skip them and they remain fully closed in the final maze.
        If the grid is too small to fit the pattern, a warning is printed
        and the pattern is skipped.
        """
        assert self._grid is not None

        pattern_height = len(self._PATTERN_42)
        pattern_width = len(self._PATTERN_42[0])

        if self.width < pattern_width or self.height < pattern_height:
            print(
                f"Warning: maze size {self.width}x{self.height} "
                f"is too small for the 42 pattern. Skipping."
            )
            return

        start_x = (self.width - pattern_width) // 2
        start_y = (self.height - pattern_height) // 2

        for py in range(pattern_height):
            for px in range(pattern_width):
                if self._PATTERN_42[py][px] == 1:
                    grid_x = start_x + px
                    grid_y = start_y + py
                    cell = self._grid[grid_y][grid_x]
                    cell.is_42 = True
                    cell.visited = True


    def _get_neighbors(self, cell: Cell) -> list[tuple[str, Cell]]:
        neighbors: list[tuple[str, Cell]] = []
        assert self._grid is not None
        for direction, (dx, dy) in self._DIRECTIONS.items():
            nx = cell.x + dx
            ny = cell.y + dy
            if not self._in_bounds(nx, ny):
                continue
            neighbor = self._grid[ny][nx]
            if not neighbor.visited:
                neighbors.append((direction, neighbor))
        return neighbors

    def _run_dfs(self) -> None:
        """
        Carve corridors through the grid using iterative recursive backtracking.

        Starts from the entry cell, marks it as visited, and walks to random
        unvisited neighbors while opening the walls between cells. When a
        dead end is reached, backtracks through a stack until either an
        unvisited neighbor is found or the stack is empty.
        """
        assert self._grid is not None

        # pega a célula inicial a partir do entry (x, y)
        start_x, start_y = self.entry
        start_cell = self._grid[start_y][start_x]

        # marca como visitada e empilha
        start_cell.visited = True
        stack: list[Cell] = [start_cell]

        while stack:
            # olha o topo da stack sem remover
            current = stack[-1]

            # pega os vizinhos validos
            neighbors = self._get_neighbors(current)

            # se tem vizinho(s)
            if neighbors:
                # escolhe um vizinho aleatório
                direction, neighbor = self._rng.choice(neighbors)

                # abre as paredes entre current e neighbor
                current.open_wall(direction)
                neighbor.open_wall(self._OPPOSITE[direction])

                # marca o vizinho como visitado e empilha
                neighbor.visited = True
                stack.append(neighbor)
            else:
                # sem vizinho faz o backtracking, volta
                stack.pop()


    # Gera o labirinto usando o algoritmo escolhido
    def _break_walls_imperfect(self) -> None:
        pass


    def _in_bounds(self, x: int, y: int) -> bool:
        return 0 <= x < self.width and 0 <= y < self.height
