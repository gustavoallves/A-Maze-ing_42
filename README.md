*This project has been created as part of the 42 curriculum by glasilva, gualves-.*

# Description

A-Maze-ing is a Python program that generates, solves, and visually displays a maze in the terminal. The core challenge is to implement a standalone, reusable maze generation module (`mazegen`) that handles grid creation, wall carving, path solving, and hexadecimal output. The program reads from a configuration file and outputs both a visual representation and a hex-encoded output file.

# File Structure

```
a_maze_ing/
├── a_maze_ing.py         # Entry point — parses config and starts the menu
├── menu.py               # Interactive menu loop
├── visualizer.py         # Terminal rendering (ASCII + ANSI colors)
├── palettes.py           # Color palette classes (DefaultPalette, PacmanPalette)
├── config.txt            # Default configuration file
├── output_maze.txt       # Generated hex output (created at runtime)
├── Makefile
├── pyproject.toml        # Package build configuration
├── requirements.txt
├── mazegen-1.0.0.tar.gz  # Distributable source package
├── mazegen-1.0.0-py3-none-any.whl  # Distributable wheel package
└── mazegen/              # Standalone installable package
    ├── __init__.py
    ├── Cell.py           # Cell data class
    ├── MazeGenerator.py  # DFS maze generator + hex encoder
    ├── bfs_solver.py     # BFS shortest-path solver
    ├── output_writer.py  # Output file writer
    └── parser.py         # Config file reader and validator
```

# Instructions

### Setup

```bash
make install   # creates venv and installs dependencies from requirements.txt
```

### Running

```bash
make run       # runs the program with config.txt
make debug     # runs with Python's built-in debugger (pdb)
```

The program can also be run directly:

```bash
python3 a_maze_ing.py <config_file>
```

Once running, the maze is displayed in the terminal with a color-coded representation and an interactive menu:

```
=== A-Maze-Ing ===
1. Re-generate a new maze
2. Show/Hide path from entry to exit
3. Rotate maze colors
4. Apply seed
5. Change path pattern
6. Quit
```

### Building the mazegen package

```bash
make build     # generates mazegen-*.whl and mazegen-*.tar.gz at the repo root
```

### Code quality

```bash
make lint         # runs flake8 + mypy with subject flags
make lint-strict  # runs flake8 + mypy --strict
```

### Cleanup

```bash
make clean    # removes __pycache__, .mypy_cache, and build artifacts
make fclean   # clean + removes the virtual environment
```

# Configuration File

The program requires a `.txt` configuration file. Each setting must be on its own line in `KEY=VALUE` format. Lines starting with `#` are treated as comments.

| Key | Type | Required | Description | Example |
|-----|------|----------|-------------|---------|
| `WIDTH` | int | yes | Number of cells horizontally | `WIDTH=20` |
| `HEIGHT` | int | yes | Number of cells vertically | `HEIGHT=15` |
| `ENTRY` | x,y | yes | Entry point coordinates | `ENTRY=0,1` |
| `EXIT` | x,y | yes | Exit point coordinates | `EXIT=19,14` |
| `OUTPUT_FILE` | str | yes | Name of the hex output file (.txt) | `OUTPUT_FILE=output_maze.txt` |
| `PERFECT` | bool | yes | `True` for single-path, `False` for multi-path | `PERFECT=True` |
| `SEED` | int | no | RNG seed for reproducibility | `SEED=42` |

# Output File

After each maze generation, `output_maze.txt` is written with the following structure:

```
<hex grid — one row per line, one hex digit per cell>

<entry_x>,<entry_y>
<exit_x>,<exit_y>
<path directions — sequence of N/S/E/W characters>
```

Each hex digit encodes the four walls of a cell using bit flags:
`bit 0 (1)` = north, `bit 1 (2)` = east, `bit 2 (4)` = south, `bit 3 (8)` = west.
A fully closed cell is `F`; a fully open cell is `0`.

# Algorithms

### Generation — Depth-First Search (DFS)

The maze starts as a fully closed grid. DFS (Recursive Backtracking) carves corridors through it: starting from the entry cell, it walks to random unvisited neighbors while opening the shared wall between them, and backtracks when it hits a dead end. This continues until every cell has been visited, producing a perfect maze with exactly one path between any two points.

When `PERFECT=False`, a second pass randomly breaks ~40% of remaining closed interior walls to create cycles. A break is reverted if it would produce a fully open 3×3 area, which is forbidden by the subject.

**Why DFS?** Simple to implement iteratively, guarantees full connectivity with no isolated cells, and naturally produces mazes with long, winding corridors.

### Solving — Breadth-First Search (BFS)

BFS explores the maze level by level from the entry point until it reaches the exit, tracking each cell's predecessor in a dictionary. It then backtracks through that dictionary to reconstruct the shortest path, returning a list of `(Cell, direction)` tuples used for both visualization and the output file.

**Why BFS?** BFS guarantees the shortest path, which is a hard requirement of the subject.

# Code Reusability — mazegen

The `mazegen` package is a standalone module installable via pip:

```bash
pip install mazegen-1.0.0-py3-none-any.whl
```

### Public API

| Symbol | Type | Description |
|--------|------|-------------|
| `MazeGenerator` | class | Generates and encodes the maze |
| `Cell` | class | Represents a single grid cell |
| `solve_maze` | function | Finds the shortest path via BFS |
| `write_output` | function | Writes the hex output file |
| `read_data` | function | Reads and validates the config file |

### Basic usage

```python
from mazegen import MazeGenerator, solve_maze, write_output, read_data

config = read_data("config.txt")

gen = MazeGenerator(
    width=config["WIDTH"],
    height=config["HEIGHT"],
    entry=config["ENTRY"],
    exit_pos=config["EXIT"],
    perfect=config["PERFECT"],
    seed=config.get("SEED"),
)

grid = gen.generate()           # list[list[Cell]]
hex_str = gen.encode_to_hex()   # multiline hex string

path = solve_maze(grid, config) # list[tuple[Cell, str]]
write_output("output_maze.txt", config, path, hex_str)
```

### MazeGenerator parameters

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `width` | `int` | — | Grid width in cells |
| `height` | `int` | — | Grid height in cells |
| `entry` | `tuple[int, int]` | — | Entry coordinates `(x, y)` |
| `exit_pos` | `tuple[int, int]` | — | Exit coordinates `(x, y)` |
| `perfect` | `bool` | `True` | Perfect or imperfect maze |
| `seed` | `int \| None` | `None` | RNG seed for reproducibility |

### Accessing the grid

```python
cell = grid[y][x]   # grid is indexed [y][x], not [x][y]
cell.north   # True = wall closed, False = wall open
cell.east
cell.south
cell.west
cell.is_42   # True if part of the central '42' pattern
```

The module exposes only what is needed to generate a maze, traverse its structure, solve it, and encode the result.

# Team

**glasilva** — visualizer, menu, palettes.

**gualves-** — `mazegen` core module (Cell, MazeGenerator, DFS, imperfect mode, hex encoder, BFS solver, output writer, config parser), pyproject.toml, packaging.

### Planning and evolution

We split the project into two independent tracks from the start — core module (gualves-) and application layer (glasilva) — so both could work in parallel. The main integration point was the `mazegen` API, which we agreed on early. The planning mostly held; the imperfect mode and 3×3 constraint check took more iteration than expected.

### What worked well

- Splitting the module from the application layer made integration straightforward.
- Agreeing on the `grid[y][x]` convention and the `Cell` interface early avoided most conflicts.

### What could be improved

- Setting up flake8 and mypy from day one would have avoided late-stage type and style fixes.
- More unit tests during development rather than only at the end.

### Tools used

- **Claude Code** — used throughout development for explaining concepts (DFS, BFS, hex encoding, packaging).
- **flake8** — PEP 8 style enforcement.
- **mypy** — static type checking.
- **pytest** — unit tests.

# Resources

- [Depth-First Search — GeeksforGeeks](https://www.geeksforgeeks.org/dsa/depth-first-search-or-dfs-for-a-graph/)
- [Breadth-First Search — GeeksforGeeks](https://www.geeksforgeeks.org/dsa/breadth-first-search-or-bfs-for-a-graph/)
- [A-Maze-ing Guide Wiki (lunnaboo & thasampa)](https://github.com/LunnaBoo/A_Maze_ing_Guide/wiki)
- [ANSI Escape Codes — colorist-for-python](https://jakob-bagterp.github.io/colorist-for-python/ansi-escape-codes/introduction/)
- [Python Packaging User Guide](https://packaging.python.org/en/latest/)
