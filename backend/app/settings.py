from pydantic_settings import BaseSettings, SettingsConfigDict
from functools import lru_cache


class DatabaseSettings(BaseSettings):
    PGHOST: str
    PGDATABASE: str
    PGUSER: str
    PGPASSWORD: str
    PGPORT: int = 5432
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")
    @property
    def DATABASE_URL(self) -> str:
        url = (
            f'postgresql+asyncpg://{self.PGUSER}:{self.PGPASSWORD}@'
            f'{self.PGHOST}/{self.PGDATABASE}'
        )
        return url



class Settings(DatabaseSettings):
    DEBUG: bool = True

    # model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")


# @lru_cache()
def get_settings() -> Settings:
    return Settings()


settings = get_settings()

