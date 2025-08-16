from pydantic_settings import BaseSettings, SettingsConfigDict
from typing import Literal, Optional
import os , sys 
# ==

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
class EnvConfig(BaseSettings):
    # Pydantic v2 style config: load from src/.env and allow extra keys in .env
    model_config = SettingsConfigDict(
        env_file = r"D:\2025-2026\EDUAGENT\src\.env",
        extra = 'allow'
    )
    # OpenAI API
    # openai_api_key: str
    # anthropic_api_key: str
    # google_api_key: str
    groq_api_key: str 
    model: str = "meta-llama/llama-4-scout-17b-16e-instruct"
    # embedding_model: str
    api_provider: Literal["openai", "anthropic", "google", "groq"] = "groq"

    # MongoDB
    mongodb_uri: str = "mongodb+srv://dattran:123113@lop10.yi2djp2.mongodb.net/?retryWrites=true&w=majority&appName=lop10"
    
    # #QdrantDB
    # qdrant_url: str = "http://localhost:6333"
    # qdrant_api_key: str = ""
    
    # LangSmith Configuration
    langchain_api_key: Optional[str] = None
    langchain_project: str = "prompt-testing"
    langchain_tracing_v2: bool = True
    langchain_endpoint: str = "https://api.smith.langchain.com"
    
    # Logging
    console_log_level: Literal["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"] = "INFO"
    file_log_format: str = "%(asctime)s %(levelname)s %(message)s"
    console_log_format: str = "%(levelname)s %(message)s"
    
    # class Config:
    #     env_file = r"D:\2025-2026\EDUAGENT\src\.env"
    #     #  env_file = os.path.join(os.path.dirname(__file__), ".env")

env_config = EnvConfig()

# Setup logging after config is loaded
from src.app_logging import setup_logging
setup_logging()
print(env_config.model)
