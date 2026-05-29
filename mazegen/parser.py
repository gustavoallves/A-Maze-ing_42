"""
Módulo responsável por ler, validar e processar
o arquivo de configuração do labirinto.
"""

from typing import Any


def read_data(file_path: str) -> dict[str, Any]:
    """
    Lê o arquivo de configuração (.txt) e extrai os parâmetros declarados.

    Parameters
    ----------
    file_path : str
        O caminho para o arquivo de configuração.

    Returns
    -------
    dict[str, Any]
        Um dicionário contendo os parâmetros
        validados e com os tipos processados.

    Raises
    ------
    ValueError
        Se as chaves não seguirem o padrão 'KEY=Value', se alguma chave
        for inválida, ou se chaves obrigatórias estiverem ausentes.
    """
    data_dict: dict[str, str] = {}
    check_list: list[str] = ["WIDTH", "HEIGHT", "ENTRY", "EXIT",
                             "OUTPUT_FILE", "PERFECT", "SEED"]
    with open(file_path, "r") as file:
        for i, line in enumerate(file, 1):
            if line.startswith("#") or line == "\n":
                continue
            if "=" not in line:
                raise ValueError("all keys must follow the "
                                 "pattern 'KEY=Value'")
            parts = line.split("=", 1)
            key = parts[0].strip()
            value = parts[1].strip()
            if key not in check_list:
                raise ValueError(f"the key '{key}' isn't a valid parameter")
            data_dict.update({key: value})
        for parameter in check_list:
            if parameter not in data_dict.keys():
                if parameter != "SEED":
                    raise ValueError(f"the key '{parameter}' is missing from"
                                     " the maze config file")
    return (data_processor(data_dict))


def data_processor(data_dict: dict[str, str]) -> dict[str, Any]:
    """
    Converte os valores brutos lidos do arquivo para seus respectivos
    tipos nativos (int, tuple, bool).

    Parameters
    ----------
    data_dict : dict[str, str]
        Dicionário com os valores em formato de string.

    Returns
    -------
    dict[str, Any]
        Dicionário com os valores já convertidos.

    Raises
    ------
    ValueError
        Se as coordenadas estiverem mal formatadas, se a extensão do arquivo
        de saída for inválida ou se valores booleanos não forem reconhecidos.
    """
    processed_data: dict[str, Any] = {}
    for item in data_dict.items():
        if item[0] == "WIDTH" or item[0] == "HEIGHT":
            processed_data.update({item[0]: int(item[1])})
        elif item[0] == "ENTRY" or item[0] == "EXIT":
            coords = item[1].split(",", 1)
            for coord in coords:
                if "," in coord:
                    raise ValueError(f"'{item[0]}' coordinates must "
                                     "follow the pattern '(x,y)'")
            processed_data.update({item[0]: (int(coords[0]), int(coords[1]))})
        elif item[0] == "OUTPUT_FILE":
            if not item[1].endswith(".txt"):
                raise ValueError("'OUTPUT_FILE' value should be a .txt file")
            processed_data.update({item[0]: item[1]})
        elif item[0] == "SEED":
            processed_data.update({item[0]: int(item[1])})
        else:
            if item[1] == "True" or item[1] == "true":
                processed_data.update({item[0]: True})
            elif item[1] == "False" or item[1] == "false":
                processed_data.update({item[0]: False})
            else:
                raise ValueError("'PERFECT' value should be boolean")
    return (processed_data)
