from pathlib import Path
from dotenv import find_dotenv
from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import BaseModel

BASE_DIR = Path(__file__).parent.parent.parent


class AuthJWT(BaseModel):
    private_key_path: Path = BASE_DIR / "app" / "certs" / "jwt-private.pem"
    public_key_path: Path = BASE_DIR / "app" / "certs" / "jwt-public.pem"
    algorithm: str = "RS256"
    access_token_expire_minutes: int = 15


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=find_dotenv())
    DATABASE_URL: str
    SECRET_KEY: str
    auth_jwt: AuthJWT = AuthJWT()

    # @property
    # def DATABASE_URL(self):
    #     return self.DATABASE_URL


settings = Settings()
