import sys
from mazegen import read_data
from menu import run_menu
from typing import Any


def validate_config(config: dict[str, Any]) -> None:
    width: int = config["WIDTH"]
    height: int = config["HEIGHT"]
    entry: tuple[int, int] = config["ENTRY"]
    exit_: tuple[int, int] = config["EXIT"]
    if width < 2 or height < 2:
        raise ValueError("WIDTH and HEIGHT must be at least 2.")
    if entry == exit_:
        raise ValueError("ENTRY and EXIT must be different cells.")
    for key, coord in (("ENTRY", entry), ("EXIT", exit_)):
        cx, cy = coord
        if not (0 <= cx < width and 0 <= cy < height):
            raise ValueError(f"{key} ({cx},{cy}) is outside the maze bounds "
                             f"(0-{width - 1}, 0-{height - 1}).")


def main() -> None:
    if len(sys.argv) != 2:
        print("Usage: python3 a_maze_ing.py <config_file>",
              file=sys.stderr)
        sys.exit(1)
    config_path: str = sys.argv[1]
    try:
        config = read_data(config_path)
        validate_config(config)
    except FileNotFoundError:
        print(f"Error: configuration file '{config_path}' not found.",
              file=sys.stderr)
        sys.exit(1)
    except (ValueError, KeyError) as e:
        print(f"Error: invalid configuration — {e}", file=sys.stderr)
        sys.exit(1)
    except OSError as e:
        print(f"Error: could not read '{config_path}' — {e}", file=sys.stderr)
        sys.exit(1)
    try:
        run_menu(config)
    except KeyboardInterrupt:
        print("\nClosing program, Have a Amazeing day")
        sys.exit(0)
    except Exception as e:
        print(f"Unexpected error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
