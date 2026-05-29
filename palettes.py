"""
Módulo que define as paletas de cores utilizadas para renderizar o labirinto.
"""

from abc import ABC, abstractmethod


class BasePalette(ABC):
    """
    Classe base abstrata para paletas de cores e caracteres do labirinto.
    """

    @abstractmethod
    def get_chars(self) -> dict[str, str]:
        """
        Retorna o dicionário de mapeamento de caracteres/cores.

        Returns
        -------
        dict[str, str]
            Dicionário com as chaves representando os
            tipos de células ('wall', 'open', etc.).
        """
        pass


class DefaultPalette(BasePalette):
    """
    Paleta padrão com cores neutras
    (Paredes brancas, 42 cinza, entrada verde, saída vermelha).
    """

    def get_chars(self) -> dict[str, str]:
        return {"wall": "\033[38;2;255;255;255m█\033[0m",
                "wall_42": "\033[38;2;80;80;80m█\033[0m",
                "open": " ",
                "entry": "\033[38;2;0;255;0m█\033[0m",
                "exit": "\033[38;2;255;0;0m█\033[0m",
                "path": "\033[38;2;0;200;255m█\033[0m"}


class PacmanPalette(BasePalette):
    """
    Paleta temática do Pacman com paredes azuis e padrão central amarelado.
    """

    def get_chars(self) -> dict[str, str]:
        return {"wall": "\033[38;2;0;100;255m█\033[0m",
                "wall_42": "\033[38;2;255;220;0m█\033[0m",
                "open": " ",
                "entry": "\033[38;2;0;255;0m█\033[0m",
                "exit": "\033[38;2;255;0;0m█\033[0m",
                "path": "\033[38;2;0;200;255m█\033[0m"}
