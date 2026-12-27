
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    APP_NAME: str
    DATABASE_URL: str
    SECRET_KEY:str
    JWT_ALGORITHM:str ="HS256"
    ACCES_TOKEN_EXPIRE_MINUTE:int =60
    GROQ_API_KEY: str
    GROQ_MODEL: str = "openai/gpt-oss-120b"
    

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore"
    )


settings = Settings()
