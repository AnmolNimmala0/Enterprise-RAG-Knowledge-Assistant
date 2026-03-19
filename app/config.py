from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    APP_NAME: str = "Agentic RAG System"
    ENV: str = "production"
    LOG_LEVEL: str = "INFO"
    OPENAI_API_KEY: str

    class Config:
        env_file = ".env"

settings = Settings()
