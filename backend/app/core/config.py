import os
from pydantic_settings import BaseSettings, SettingsConfigDict

_PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

class Settings(BaseSettings):
    demo_mode: bool = True
    deepseek_api_key: str = ""
    deepseek_base_url: str = "https://api.deepseek.com"
    deepseek_model: str = "deepseek-chat"
    cohere_api_key: str = ""
    cohere_model: str = "command-r-plus-08-2024"
    database_url: str = "sqlite:///./travel_demo.db"
    redis_url: str = "redis://localhost:6379/0"
    qdrant_url: str = "http://localhost:6333"
    qdrant_collection: str = "travel_knowledge"
    embedding_model: str = "sentence-transformers/all-MiniLM-L6-v2"
    mcp_server_script: str = os.path.join(_PROJECT_ROOT, "mcp_server", "server.py")
    mcp_python: str = os.path.join(_PROJECT_ROOT, ".venv", "bin", "python3")
    cors_origins: str = "http://localhost:5173"
    max_tool_iterations: int = 5
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

settings = Settings()
