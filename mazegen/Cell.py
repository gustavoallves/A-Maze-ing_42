class Cell:
    """
    Represent a single cell of the maze grid.

    Each cell has four walls (north, south, east, west) and is part of
    a 2D grid accessed as ``grid[y][x]``. Walls are stored as booleans
    where ``True`` means the wall is closed and ``False`` means it is open.
    Cells start with all walls closed and become carved by the maze
    generation algorithm.

    Attributes
    ----------
    x : int
        Horizontal coordinate of the cell in the grid.
    y : int
        Vertical coordinate of the cell in the grid.
    north : bool
        True if the north wall is closed.
    south : bool
        True if the south wall is closed.
    east : bool
        True if the east wall is closed.
    west : bool
        True if the west wall is closed.
    visited : bool
        True if the cell has been visited by the generation algorithm.
        Reset by path-finding algorithms before reuse.
    is_42 : bool
        True if the cell is part of the central '42' pattern. Such cells
        remain fully closed and are skipped by the generation algorithm.
    """
    def __init__(self, x: int, y: int) -> None:
        """
        Initialize a cell with all four walls closed and unvisited.

        Parameters
        ----------
        x : int
            Horizontal coordinate of the cell in the grid.
        y : int
            Vertical coordinate of the cell in the grid.
        """
        self.x: int = x
        self.y: int = y
        self.north: bool = True
        self.south: bool = True
        self.east: bool = True
        self.west: bool = True
        self.visited: bool = False
        self.is_42: bool = False

    # fecha a parede da celula na direção dada. Uso pra 
    def close_wall(self, direction: str) -> None:
        """
        Close the wall on the given direction.

        Parameters
        ----------
        direction : str
            Cardinal direction of the wall to close. Must be one of
            ``'N'``, ``'S'``, ``'E'``, ``'W'``.

        Raises
        ------
        ValueError
            If ``direction`` is not one of the supported values.
        """
        if direction == 'N':
            self.north = True
        elif direction == 'S':
            self.south = True
        elif direction == 'E':
            self.east = True
        elif direction == 'W':
            self.west = True
        else:
            raise ValueError("Invalid direction")



    def open_wall(self, direction: str) -> None:
        """
        Open the wall on the given direction.

        Parameters
        ----------
        direction : str
            Cardinal direction of the wall to open. Must be one of
            ``'N'``, ``'S'``, ``'E'``, ``'W'``.

        Raises
        ------
        ValueError
            If ``direction`` is not one of the supported values.
        """
        if direction == 'N':
            self.north = False
        elif direction == 'S':
            self.south = False
        elif direction == 'E':
            self.east = False
        elif direction == 'W':
            self.west = False
        else:
            raise ValueError("Invalid direction")


    def has_wall(self, direction: str) -> bool:
        """
        Check whether the wall on the given direction is closed.

        Parameters
        ----------
        direction : str
            Cardinal direction to inspect. Must be one of
            ``'N'``, ``'S'``, ``'E'``, ``'W'``.

        Returns
        -------
        bool
            True if the wall is closed, False if open.

        Raises
        ------
        ValueError
            If ``direction`` is not one of the supported values.
        """
        if direction == 'N':
            return self.north
        elif direction == 'S':
            return self.south
        elif direction == 'E':
            return self.east
        elif direction == 'W':
            return self.west
        raise ValueError("Invalid direction")


    def __repr__(self) -> str:
        """Return a debug-friendly string representation of the cell."""
        return f"Cell(x={self.x}, y={self.y} walls= {'N' if self.north else ''}{'S' if self.south else ''}{'E' if self.east else ''}{'W' if self.west else ''} visited={self.visited} is_42={self.is_42})"
