from typing import Optional
from .Cell import Cell
import random

class MazeGenerator:
    """
    Generate a 2D maze using the Depth-First Search algorithm.

    Builds a grid of Cell objects, carves corridors through it using
    iterative recursive backtracking, and optionally breaks extra walls
    to produce an imperfect maze. A central '42' pattern is embedded by
    marking those cells as permanently closed.

    Attributes
    ----------
    width : int
        Number of cells along the horizontal axis.
    height : int
        Number of cells along the vertical axis.
    entry : tuple of int
        Coordinates ``(x, y)`` of the maze entry point.
    exit_pos : tuple of int
        Coordinates ``(x, y)`` of the maze exit point.
    algorithm : str
        Generation algorithm in use.
    perfect : bool
        Whether the maze has a single path (True) or multiple paths (False).
    """

    _DIRECTIONS: dict[str, tuple[int, int]] = {
        'N': (0, -1),
        'S': (0, 1),
        'E': (1, 0),
        'W': (-1, 0),
    }

    _PATTERN_42: list[list[int]] = [
        [1, 0, 0, 0, 1, 1, 1],
        [1, 0, 0, 0, 0, 0, 1],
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
        algorithm: str = "DFS", # ap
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


    def generate(self) -> list[list[Cell]]:
        """
        Generate and return the maze grid.

        Resets the RNG to the stored seed, builds a fresh closed grid,
        applies the '42' pattern, runs DFS, and optionally breaks extra
        walls for an imperfect maze.

        Returns
        -------
        list[list[Cell]]
            The generated maze as a 2D grid accessed as ``grid[y][x]``.
            Returns an empty list if the '42' pattern cannot be placed.
        """
        self._rng = random.Random(self._seed)
        self._generate_grid()
        try:
            self._apply_42()
        except ValueError as e:
            print(f"Error: {e}")
            return []
        self._run_dfs()
        if not self.perfect:
            self._break_walls_imperfect()
        assert self._grid is not None
        return self._grid


    def get_grid(self) -> list[list[Cell]]:
        """
        Return the current maze grid without regenerating it.

        Returns
        -------
        list[list[Cell]]
            The maze grid accessed as ``grid[y][x]``.

        Raises
        ------
        RuntimeError
            If ``generate()`` has not been called yet.
        """
        if self._grid is None:
            raise RuntimeError("Maze not generated yet")
        return self._grid


    def encode_to_hex(self) -> str:
        """
        Encode the maze grid as a hexadecimal string matrix.

        Each cell is represented by a single hex digit (0-F). Each bit of
        the digit indicates whether a wall is closed (1) or open (0):
        bit 0 (1) north, bit 1 (2) east, bit 2 (4) south, bit 3 (8) west.

        Returns
        -------
        str
            A multiline string with HEIGHT rows and WIDTH characters per row,
            each character being a hex digit.

        Raises
        ------
        RuntimeError
            If the maze has not been generated yet.
        """
        if self._grid is None:
            raise RuntimeError("Maze not generated yet. Call generate() first.")

        rows: list[str] = []
        for y in range(self.height):
            row: str = ""
            for x in range(self.width):
                cell = self._grid[y][x]
                # bool é int em Python: True=1, False=0
                mask: int = cell.north + cell.east * 2 + cell.south * 4 + cell.west * 8
                row += format(mask, 'X')
            rows.append(row)
        return "\n".join(rows)


    def _generate_grid(self) -> None:
        """
        Build a fresh grid of fully closed, unvisited Cell objects.

        Stores the result in ``self._grid``, accessible as ``grid[y][x]``.
        All cells start with every wall closed and ``visited`` set to False.
        """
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
                    if cell.x == self.entry[0] and cell.y == self.entry[1]:
                        raise ValueError("Entry point is part of the 42 pattern")
                    if cell.x == self.exit_pos[0] and cell.y == self.exit_pos[1]:
                        raise ValueError("Exit point is part of the 42 pattern")


    def _get_neighbors(self, cell: Cell) -> list[tuple[str, Cell]]:
        """
        Return all unvisited neighbors of *cell* within the grid bounds.

        Parameters
        ----------
        cell : Cell
            The cell whose neighbors are to be found.

        Returns
        -------
        list of tuple[str, Cell]
            Each tuple contains a cardinal direction string and the
            corresponding neighbor Cell. Only in-bounds, unvisited
            neighbors are included.
        """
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


    # com o labirinto gerado, quebr paredes aleatorias para formar o labirinto imperfeito
    def _break_walls_imperfect(self) -> None:
        """
        Open random extra walls to create cycles (imperfect maze).

        Collects all breakable interior walls — those shared between two
        non-is_42 cells — shuffles them, then attempts to open each with a
        40% probability. A break is reverted if it would create a fully
        open 3x3 area, which is forbidden by the subject.
        """
        assert self._grid is not None

        # coleta pares (célula, vizinho, direção) de paredes fechadas
        # só olha E e S pra não duplicar: cada parede aparece uma vez
        walls: list[tuple[Cell, Cell, str]] = []
        for y in range(self.height):
            for x in range(self.width):
                cell = self._grid[y][x]
                if cell.is_42:
                    continue
                for direction in ('E', 'S'):
                    dx, dy = self._DIRECTIONS[direction]
                    nx, ny = x + dx, y + dy
                    if not self._in_bounds(nx, ny):
                        continue
                    neighbor = self._grid[ny][nx]
                    if neighbor.is_42:
                        continue
                    # só inclui paredes que ainda estão fechadas
                    if cell.has_wall(direction):
                        walls.append((cell, neighbor, direction))

        # embaralha para garantir aleatoriedade controlada pelo seed
        self._rng.shuffle(walls)

        for cell, neighbor, direction in walls:
            # 60% de chance de pular essa parede
            if self._rng.random() >= 0.4:
                continue

            # quebra tentativa: abre os dois lados da parede compartilhada
            cell.open_wall(direction)
            neighbor.open_wall(self._OPPOSITE[direction])

            # verifica se gerou área 3x3 proibida em qualquer das duas células
            if self._has_open_3x3_near(cell) or self._has_open_3x3_near(neighbor):
                # desfaz a quebra se violou a regra
                cell.close_wall(direction)
                neighbor.close_wall(self._OPPOSITE[direction])


    def _has_open_3x3_near(self, cell: Cell) -> bool:
        """
        Return True if any 3x3 window containing *cell* is fully open.

        Parameters
        ----------
        cell : Cell
            Pivot cell. All 3x3 windows that include this cell are checked.

        Returns
        -------
        bool
            True if at least one fully-open 3x3 window is found.
        """
        # checa todas as janelas 3x3 cujo canto superior esquerdo pode conter cell
        for tlx in range(cell.x - 2, cell.x + 1):
            for tly in range(cell.y - 2, cell.y + 1):
                if self._is_fully_open_3x3(tlx, tly):
                    return True
        return False


    def _is_fully_open_3x3(self, tlx: int, tly: int) -> bool:
        """
        Return True if the 3x3 block with top-left corner (tlx, tly) has no
        internal walls.

        A block is fully open when all 12 walls between adjacent cells inside
        it are open: 6 east-west connections and 6 north-south connections.

        Parameters
        ----------
        tlx : int
            X coordinate of the top-left cell of the block.
        tly : int
            Y coordinate of the top-left cell of the block.

        Returns
        -------
        bool
            True only if every internal wall in the 3x3 block is open.
        """
        assert self._grid is not None # já checo em break_walls, talvez posso tirar isso
        for y in range(tly, tly + 3):
            for x in range(tlx, tlx + 3):
                # se qualquer célula estiver fora do grid, o bloco não existe
                if not self._in_bounds(x, y):
                    return False
                cell = self._grid[y][x]
                # checa parede east (exceto última coluna do bloco)
                if x < tlx + 2 and cell.has_wall('E'):
                    return False
                # checa parede south (exceto última linha do bloco)
                if y < tly + 2 and cell.has_wall('S'):
                    return False
        return True


    def _in_bounds(self, x: int, y: int) -> bool:
        """
        Check whether coordinates (x, y) lie within the grid.

        Parameters
        ----------
        x : int
            Horizontal coordinate to check.
        y : int
            Vertical coordinate to check.

        Returns
        -------
        bool
            True if (x, y) is a valid grid position, False otherwise.
        """
        return 0 <= x < self.width and 0 <= y < self.height
