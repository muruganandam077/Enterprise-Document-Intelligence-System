from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    APP_NAME: str = "Enterprise Document Intelligence System"
    EMBEDDING_MODEL: str = "sentence-transformers/all-MiniLM-L6-v2"
    VECTOR_DB_PATH: str = "faiss_index.bin"
    # LLM_MODEL_PATH: str = "models/mistral-7b.gguf" # If using local GGUF
    
    class Config:
        env_file = ".env"

settings = Settings()
