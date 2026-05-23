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


    # Aplica o 42 central
    def _apply_42(self) -> None:
        # Validar se tem espaço pro 42, se não, printar erro
        pass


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

    # O algoritmo que abre o caminho no labirinto
    def _run_dfs(self) -> None:
        pass


    # Gera o labirinto usando o algoritmo escolhido
    def _break_walls_imperfect(self) -> None:
        pass


    def _in_bounds(self, x: int, y: int) -> bool:
        return 0 <= x < self.width and 0 <= y < self.height