from pydantic_settings import BaseSettings
from functools import lru_cache
"""
why we use BaseSettings?
it's a special class from pydantic that automatically reads environment variables and .env files. 
"""

class Settings(BaseSettings):
    # App
    APP_NAME: str = "RAG Chatbot API"
    APP_VERSION: str = "1.0.0"
    DEBUG: bool = False

    # Database
    DATABASE_URL: str

    # Groq
    GROQ_API_KEY: str
    GROQ_MODEL: str = "llama-3.1-8b-instant"
    GROQ_TEMPERATURE: float = 0.2

    # Embeddings
    EMBEDDING_MODEL: str = "sentence-transformers/all-MiniLM-L6-v2"
    FAISS_INDEX_PATH: str = "faiss_index"

    # Retriever
    RETRIEVER_K: int = 6
    RETRIEVER_LAMBDA_MULT: float = 0.7

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"


@lru_cache()
def get_settings() -> Settings:
    return Settings()


settings = get_settings()