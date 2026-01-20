"""Application configuration using Pydantic Settings."""

import os
from functools import lru_cache
from dotenv import load_dotenv
from pydantic_settings import BaseSettings

# Force load .env file, overriding system environment variables
load_dotenv(override=True)


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""
    
    # Twilio Configuration
    twilio_account_sid: str
    twilio_auth_token: str
    twilio_whatsapp_number: str
    twilio_conversations_service_sid: str | None = None  # Optional
    
    # OpenAI Configuration
    openai_api_key: str
    openai_base_url: str = "https://api.openai.com/v1"  # Default to OpenAI, can be overridden
    
    # Application Settings
    app_env: str = "development"
    debug: bool = True
    base_url: str = "http://localhost:8000"  # Default, override with ngrok URL
    
    # Redis (optional, for conversation state)
    redis_url: str | None = None
    
    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"


def get_settings() -> Settings:
    """Get settings instance."""
    return Settings()
