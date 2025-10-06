from dotenv import find_dotenv
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=find_dotenv())
    DATABASE_URL: str

    @property
    def DATABASE_URL(self):
        return self.DATABASE_URL


settings = Settings()
