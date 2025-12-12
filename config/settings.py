"""
Configuration management for the Telegram bot.
Loads environment variables and provides configuration settings.
"""

import os
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables from .env file
env_path = Path(__file__).parent.parent / ".env"
load_dotenv(dotenv_path=env_path)


class Config:
    """Application configuration."""

    # Telegram Bot Configuration
    TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
    
    # OpenAI Configuration
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
    OPENAI_MODEL = os.getenv("OPENAI_MODEL", "gpt-4o")
    
    # Gemini Configuration
    GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
    GEMINI_MODEL = os.getenv("GEMINI_MODEL", "gemini-1.5-flash")
    
    # Selected AI Provider (will be set at runtime)
    AI_PROVIDER = None  # Will be 'openai' or 'gemini'
    
    # Bot Settings
    BOT_NAME = os.getenv("BOT_NAME", "Jester Image Generator")
    MAX_IMAGE_SIZE_MB = int(os.getenv("MAX_IMAGE_SIZE_MB", "10"))
    ALLOWED_IMAGE_FORMATS = os.getenv("ALLOWED_IMAGE_FORMATS", "jpg,jpeg,png,webp").split(",")
    
    # Logging
    LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")
    LOG_FILE = os.getenv("LOG_FILE", "logs/bot.log")
    
    # Rate Limiting
    MAX_REQUESTS_PER_USER_PER_HOUR = int(os.getenv("MAX_REQUESTS_PER_USER_PER_HOUR", "10"))
    
    # Paths
    BASE_DIR = Path(__file__).parent.parent
    LOGS_DIR = BASE_DIR / "logs"
    TEMP_DIR = BASE_DIR / "temp"
    
    @classmethod
    def validate(cls):
        """Validate required configuration."""
        if not cls.TELEGRAM_BOT_TOKEN:
            raise ValueError("TELEGRAM_BOT_TOKEN is not set in environment variables")
        
        # Validate selected AI provider
        if not cls.AI_PROVIDER:
            raise ValueError("AI_PROVIDER not selected. This should be set at runtime.")
        
        if cls.AI_PROVIDER == "openai":
            if not cls.OPENAI_API_KEY:
                raise ValueError("OPENAI_API_KEY is not set in environment variables")
        elif cls.AI_PROVIDER == "gemini":
            if not cls.GEMINI_API_KEY:
                raise ValueError("GEMINI_API_KEY is not set in environment variables")
        else:
            raise ValueError(f"Invalid AI_PROVIDER: {cls.AI_PROVIDER}. Must be 'openai' or 'gemini'")
    
    @classmethod
    def get_available_providers(cls):
        """Get list of available AI providers based on configured API keys."""
        providers = []
        if cls.OPENAI_API_KEY and cls.OPENAI_API_KEY != "your_openai_api_key_here":
            providers.append("openai")
        if cls.GEMINI_API_KEY and cls.GEMINI_API_KEY != "your_gemini_api_key_here":
            providers.append("gemini")
        return providers
    
    @classmethod
    def set_provider(cls, provider: str):
        """Set the AI provider to use."""
        if provider not in ["openai", "gemini"]:
            raise ValueError(f"Invalid provider: {provider}. Must be 'openai' or 'gemini'")
        cls.AI_PROVIDER = provider
    
    @classmethod
    def setup_directories(cls):
        """Create necessary directories if they don't exist."""
        cls.LOGS_DIR.mkdir(exist_ok=True)
        cls.TEMP_DIR.mkdir(exist_ok=True)


# Create a singleton instance
config = Config()
