class Cell:
    def __init__(self, y: int, x: int) -> None:
        self.y = y
        self.x = x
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


    def has_wall(self, direction: str) -> bool:
        if direction == 'N':
            return self.north
        elif direction == 'S':
            return self.south
        elif direction == 'E':
            return self.east
        elif direction == 'W':
            return self.west
        return False


    def __repr__(self) -> str:
        return f"Cell(y={self.y}, x={self.x} walls= {'N' if self.north else ''}{'S' if self.south else ''}{'E' if self.east else ''}{'W' if self.west else ''} visited={self.visited} is_42={self.is_42})"
