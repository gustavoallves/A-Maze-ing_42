class Cell:
    def __init__(self, x: int, y: int) -> None:
        self.x: int = x
        self.y: int = y
        self.north: bool = True
        self.south: bool = True
        self.east: bool = True
        self.west: bool = True
        self.visited: bool = False
        self.is_42: bool = False


    def open_wall(self, direction: str) -> None:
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
        return f"Cell(x={self.x}, y={self.y} walls= {'N' if self.north else ''}{'S' if self.south else ''}{'E' if self.east else ''}{'W' if self.west else ''} visited={self.visited} is_42={self.is_42})"
