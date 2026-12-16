from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    llm_endpoint: str
    llm_model: str 
    system_prompt: str
    azure_storage_connection: str
    azure_container_name: str
    assets_path:  Path = Path(__file__).resolve().parent / "assets/documents"

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")
