import os 
from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import SecretStr


currend_directory = os.path.dirname(os.path.abspath(__file__))
env_file_path = os.path.join(currend_directory, "..", ".env")

class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=env_file_path)
    app_name: str
    secret_key: SecretStr
    algorithm: str
    token_expiration_minutes: int
    db_name: str
    db_user: str
    db_password: SecretStr
    db_host: str
    db_port: int

    @property
    def database_url(self) -> str:
            return f"postgresql+asyncpg://{self.db_user}:{self.db_password.get_secret_value()}@{self.db_host}:{self.db_port}/{self.db_name}"
    
settings = Settings()