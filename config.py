from pydantic import SecretStr
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    groq_api_key: SecretStr = SecretStr("api-key")
    model_name: str = "llama-3.1-8b-instant"
    temperature: float = 0.0

    class Config:
        env_file = ".env"


settings = Settings()
print(settings)
