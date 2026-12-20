from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict


BASE_DIR = Path(__file__).resolve().parent.parent


class Settings(BaseSettings):
    DB_PATH: Path

    @property
    def DATABASE_URL(self):
        path = (BASE_DIR / self.DB_PATH).resolve()
        return f"sqlite:///{path.as_posix()}"

    model_config = SettingsConfigDict(
        env_file=BASE_DIR / ".env",
    )


settings = Settings()
