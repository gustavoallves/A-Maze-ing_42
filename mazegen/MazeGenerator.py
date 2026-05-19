from typing import Optional
from .Cell import Cell
import random

class MazeGenerator:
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



    # Gera grid de células fechadas e não visitadas | Aplica o 42 central
    def generate(self) -> list[list[Cell]]:
        self._rng = random.Random(self.seed)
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
        pass


    # Aplica o 42 central
    def _apply_42(self) -> None:
        # Validar se tem espaço pro 42, se não, printar erro
        pass

    # O algoritmo que abre o caminho no labirinto
    def _run_dfs(self) -> None:
        pass


    # Gera o labirinto usando o algoritmo escolhido
    def _break_walls_imperfect(self) -> None:
        pass


    def _in_bounds(self, x: int, y: int) -> bool:
        return 0 <= x < self.width and 0 <= y < self.height