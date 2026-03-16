import os
from pathlib import Path
from dotenv import load_dotenv

# Локально можно хранить настройки в .env рядом с проектом.
# В Docker обычно передают переменные окружения через compose/run, поэтому .env необязателен.
_env_path = Path(__file__).resolve().parent / ".env"
if _env_path.exists():
    load_dotenv(dotenv_path=_env_path, override=True)

def _getenv_nonempty(key: str, default: str) -> str:
    value = os.getenv(key)
    return value if value not in (None, "") else default

# Токен бота
BOT_TOKEN = _getenv_nonempty("BOT_TOKEN", "PASTE_YOUR_BOT_TOKEN_HERE")

# ID администратора (целое число)
ADMIN_ID = int(_getenv_nonempty("ADMIN_ID", "123456789"))

# Путь к базе данных
DB_PATH = _getenv_nonempty("DB_PATH", "database/bot.db")

# Настройки канала для проверки подписки
CHANNEL_ID = _getenv_nonempty("CHANNEL_ID", "-1001234567890")  # например, -100xxxx
CHANNEL_LINK = _getenv_nonempty("CHANNEL_LINK", "https://t.me/your_channel_link")
