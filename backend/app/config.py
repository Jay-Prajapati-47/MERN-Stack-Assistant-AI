import os

from dotenv import load_dotenv


load_dotenv()


class Settings:
    def __init__(self) -> None:
        self.groq_api_key = os.getenv("GROQ_API_KEY", "")
        self.groq_model = os.getenv("GROQ_MODEL", "llama-3.1-8b-instant")
        self.frontend_origins = os.getenv("FRONTEND_ORIGINS", "")

    @property
    def cors_origins(self) -> list[str]:
        origins = self.frontend_origins.split(",")
        return [origin.strip() for origin in origins if origin.strip()]


settings = Settings()
