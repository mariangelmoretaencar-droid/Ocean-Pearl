
import json
from pathlib import Path


def read_json(file_path, default=None):
    """
    Lee un archivo JSON.
    Si no existe, devuelve el valor predeterminado.
    """
    file_path = Path(file_path)

    if default is None:
        default = []

    if not file_path.exists():
        return default

    try:
        with file_path.open("r", encoding="utf-8") as file:
            return json.load(file)

    except (json.JSONDecodeError, OSError):
        raise ValueError(
            f"No se pudo leer correctamente: {file_path.name}"
        )


def write_json(file_path, data):
    """
    Guarda información en formato JSON.
    """
    file_path = Path(file_path)
    file_path.parent.mkdir(parents=True, exist_ok=True)

    temporary_file = file_path.with_name(
        file_path.name + ".tmp"
    )

    with temporary_file.open("w", encoding="utf-8") as file:
        json.dump(
            data,
            file,
            indent=4,
            ensure_ascii=False
        )

    temporary_file.replace(file_path)
