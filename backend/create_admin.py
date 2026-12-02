
import getpass
from werkzeug.security import generate_password_hash

from backend.config import USERS_FILE
from backend.utils.json_manager import read_json, write_json


def create_admin():
    users = read_json(USERS_FILE, [])

    if users:
        print("Ya existe un administrador.")
        return

    print("\n=== CREAR ADMINISTRADOR OCEAN PEARL ===")

    username = input("Nombre de usuario: ").strip()
    password = getpass.getpass("Contraseña: ")
    confirm_password = getpass.getpass("Confirmar contraseña: ")

    if not username or len(username) < 4:
        print("El usuario debe tener al menos 4 caracteres.")
        return

    if len(password) < 12:
        print("La contraseña debe tener al menos 12 caracteres.")
        return

    if password != confirm_password:
        print("Las contraseñas no coinciden.")
        return

    admin = {
        "id": 1,
        "username": username,
        "password_hash": generate_password_hash(password),
        "role": "admin"
    }

    write_json(USERS_FILE, [admin])

    print("\n¡Administrador creado correctamente!")
    print(f"Usuario: {username}")


if __name__ == "__main__":
    create_admin()
