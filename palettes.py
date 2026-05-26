from abc import ABC, abstractmethod


class BasePalette(ABC):
    @abstractmethod
    def get_chars(self) -> dict[str, str]:
        pass


class DefaultPalette(BasePalette):
    def get_chars(self) -> dict[str, str]:
        return {"wall": "\033[38;2;255;255;255m█\033[0m",
                "wall_42": "\033[38;2;80;80;80m█\033[0m",
                "open": " ",
                "entry": "\033[38;2;0;255;0m█\033[0m",
                "exit": "\033[38;2;255;0;0m█\033[0m",
                "path": "\033[38;2;0;200;255m█\033[0m"}


class PacmanPalette(BasePalette):
    def get_chars(self) -> dict[str, str]:
        return {"wall": "\033[38;2;0;100;255m█\033[0m",
                "wall_42": "\033[38;2;255;220;0m█\033[0m",
                "open": " ",
                "entry": "\033[38;2;0;255;0m█\033[0m",
                "exit": "\033[38;2;255;0;0m█\033[0m",
                "path": "\033[38;2;0;200;255m█\033[0m"}
