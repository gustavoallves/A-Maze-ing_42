*This project has been created as part of the 42 curriculum by glasilva, gualves-.*

# Description

A-Maze-ing is a Python program that generates, solves, and visually displays a maze in the terminal. The core challenge is to implement a standalone, reusable maze generation module (`mazegen`) that handles grid creation, wall carving, path solving, and hexadecimal output. The program reads from a configuration file and outputs both a visual representation and a hex-encoded output file.

# Instructions

### Setup

It is recommended to use a virtual environment:

```bash
make install   # creates venv and installs dependencies from requirements.txt
```

### Running

```bash
make run       # runs the program with config.txt
make debug     # runs with Python's built-in debugger (pdb)
```

Once running, a maze is displayed in the terminal along with a menu:

1. Re-generate a new maze
2. Show/Hide the shortest path from entry to exit
3. Rotate maze wall colors
4. Quit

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

The program requires a `config.txt` file. Each setting must be on its own line in `KEY=VALUE` format. Lines starting with `#` are treated as comments.

| Key | Description | Example |
|-----|-------------|---------|
| `WIDTH` | Number of cells horizontally | `WIDTH=20` |
| `HEIGHT` | Number of cells vertically | `HEIGHT=15` |
| `ENTRY` | Entry point coordinates `x,y` | `ENTRY=0,1` |
| `EXIT` | Exit point coordinates `x,y` | `EXIT=19,14` |
| `OUTPUT_FILE` | Name of the hex output file | `OUTPUT_FILE=output_maze.txt` |
| `PERFECT` | `True` for a single-path maze, `False` for multi-path | `PERFECT=True` |
| `SEED` | Optional integer seed for reproducibility | `SEED=42` |

# Algorithms

### Generation — Depth-First Search (DFS)

The maze starts as a fully closed grid. DFS (Recursive Backtracking) then carves corridors through it: starting from the entry cell, it walks to random unvisited neighbors while opening shared walls, and backtracks when it hits a dead end. This continues until every cell has been visited, producing a perfect maze.

When `PERFECT=False`, a second pass randomly breaks ~40% of remaining closed walls to create cycles, skipping walls that would produce a fully open 3×3 area (forbidden by the subject).

**Why DFS?** It is simple to implement iteratively, guarantees full connectivity with no isolated cells, and naturally produces mazes with long, winding corridors — a good fit for a visually interesting result.

### Solving — Breadth-First Search (BFS)

BFS explores the maze level by level from the entry point until it reaches the exit, then backtracks through a parent-tracking dictionary to reconstruct the shortest path. The result is a list of `(Cell, direction)` tuples used both for visualization and for the hex output file.

**Why BFS?** BFS guarantees the shortest path, which is a hard requirement of the subject.

# Code Reusability — mazegen

The `mazegen` package is a standalone module installable via pip:

```bash
pip install mazegen-1.0.0-py3-none-any.whl
```

### Basic usage

```python
from mazegen import MazeGenerator

gen = MazeGenerator(
    width=20,
    height=15,
    entry=(0, 1),
    exit_pos=(19, 14),
    perfect=True,
    seed=42
)

grid = gen.generate()         # returns list[list[Cell]]
hex_str = gen.encode_to_hex() # returns multiline hex string
```

### Accessing the structure

```python
cell = grid[y][x]
cell.north   # True = wall closed, False = open
cell.east
cell.south
cell.west
cell.is_42   # True if part of the central '42' pattern
```

### Custom parameters

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `width` | `int` | — | Grid width in cells |
| `height` | `int` | — | Grid height in cells |
| `entry` | `tuple[int, int]` | — | Entry coordinates `(x, y)` |
| `exit_pos` | `tuple[int, int]` | — | Exit coordinates `(x, y)` |
| `algorithm` | `str` | `"DFS"` | Generation algorithm (only DFS supported) |
| `perfect` | `bool` | `True` | Perfect or imperfect maze |
| `seed` | `int \| None` | `None` | RNG seed for reproducibility |

The module exposes only `Cell` and `MazeGenerator` — everything needed to generate a maze, access its structure, and encode it.

# Team

**glasilva** — BFS solver, visualizer, menu, output writer, palettes, config parser.

**gualves-** — `mazegen` core module (Cell, MazeGenerator, DFS, imperfect mode, hex encoder), pyproject.toml, packaging.

### Planning and evolution

We split the project into two independent tracks from the start — core module (glasilva) and application layer (gualves-) — so both could work in parallel. The main integration point was the `mazegen` API, which we agreed on early. The planning mostly held; the imperfect mode and 3×3 constraint check took more iteration than expected.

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
- [A-Maze-ing Guide Wiki (luccribe & thasampa)](https://github.com/LunnaBoo/A_Maze_ing_Guide/wiki)
- [ANSI Escape Codes — colorist-for-python](https://jakob-bagterp.github.io/colorist-for-python/ansi-escape-codes/introduction/)
- [Python Packaging User Guide](https://packaging.python.org/en/latest/)
