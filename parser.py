import typing

def read_data(file_path: str) -> dict[str, typing.Any]:
    data_dict: dict[str, str] = {}
    check_list: list[str] = ["WIDTH", "HEIGHT", "ENTRY", "EXIT", "OUTPUT_FILE", "PERFECT"]
    with open(file_path, "r") as file:
        for i, line in enumerate(file, 1):
            if line.startswith("#"):
                continue
            if "=" not in line:
                raise ValueError("Do not have = paizao")
            parts = line.split("=", 1)
            key = parts[0]
            value = parts[1].strip()
            if key not in check_list:
                raise ValueError(f"Key {key} does not exist")
            data_dict.update({key: value})
    return (data_processor(data_dict))

def data_processor(data_dict: dict[str, str]) -> dict[str, typing.Any]:
    processed_data: dict[str, typing.Any] = {}
    for item in data_dict.items():
        if item[0] == "WIDTH" or item[0] == "HEIGHT":
                processed_data.update({item[0]: int(item[1])})
        elif item[0] == "ENTRY" or item[0] == "EXIT":
            cords = item[1].split(",", 1)                       #fazer a verificação em caso de mais de uma vírgula retornar um erro personalizado
            processed_data.update({item[0]: (int(cords[0]), int(cords[1]))})
        elif item[0] == "OUTPUT_FILE":
            if not item[1].endswith(".txt"):
                raise ValueError("'OUTPUT_FILE' value should be a .txt file")
            processed_data.update({item[0]: item[1]})
        else:
            if item[1] == "True" or item[1] == "true":
                processed_data.update({item[0]: True})
            elif item[1] == "False" or item[1] == "false":
                processed_data.update({item[0]: False})
            else:
                raise ValueError("'PERFECT' value should be boolean")
    return (processed_data)

