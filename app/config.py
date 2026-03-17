from dotenv import load_dotenv
import os


load_dotenv()


class Config:
    POSTGRES_USER = os.getenv("POSTGRES_USER", "app")
    POSTGRES_PASSWORD = os.getenv("POSTGRES_PASSWORD", "app")
    POSTGRES_DB = os.getenv("POSTGRES_DB", "app")
    POSTGRES_HOST = os.getenv("POSTGRES_HOST", "db")
    POSTGRES_PORT = os.getenv("POSTGRES_PORT", "5432")

    DATABASE_URL = (
        f"postgresql+asyncpg://{POSTGRES_USER}:{POSTGRES_PASSWORD}"
        f"@{POSTGRES_HOST}:{POSTGRES_PORT}/{POSTGRES_DB}"
    )


config = Config()
