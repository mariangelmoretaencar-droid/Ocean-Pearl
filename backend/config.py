
import os
from pathlib import Path

# Ruta principal del proyecto
BASE_DIR = Path(__file__).resolve().parent.parent

# Configuración de Flask
SECRET_KEY = os.environ.get(
    "OCEAN_PEARL_SECRET",
    "ocean-pearl-development-key-change-me"
)

DEBUG = True

# Carpetas principales
DATA_DIR = BASE_DIR / "data"
BACKUP_DIR = BASE_DIR / "backups"

# Archivos JSON
USERS_FILE = DATA_DIR / "users.json"
ROOMS_FILE = DATA_DIR / "rooms.json"
RESERVATIONS_FILE = DATA_DIR / "reservations.json"
CLIENTS_FILE = DATA_DIR / "clients.json"
NOTIFICATIONS_FILE = DATA_DIR / "notifications.json"
