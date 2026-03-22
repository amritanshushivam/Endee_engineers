import os
from dotenv import load_dotenv

# Load environment variables from .env file
# This keeps secrets out of the code and makes config flexible across environments
load_dotenv()

class Config:
    """Base configuration class
    
    Settings that apply to everything. I like keeping these separate
    because you might want to change behavior based on Debug mode.
    """
    DEBUG = os.getenv("DEBUG", "False").lower() == "true"
    LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")

class EndeeConfig:
    """Endee Vector Database configuration
    
    All the settings needed to connect to Endee.
    Read from environment variables so you can change them without
    modifying code. This is standard practice for secrets management.
    """
    API_KEY = os.getenv("ENDEE_API_KEY", "")
    HOST = os.getenv("ENDEE_HOST", "localhost")
    PORT = os.getenv("ENDEE_PORT", "8000")
    COLLECTION_NAME = "semantic_search_collection"  # Where we store vectors
    
    @classmethod
    def get_connection_string(cls):
        """Get Endee connection string
        
        Builds the URL from host and port. Could be localhost for
        development or a cloud instance for production.
        """
        return f"http://{cls.HOST}:{cls.PORT}"

class OpenAIConfig:
    """OpenAI API configuration
    
    Settings for the embeddings API. Using ada-002 because it's
    the best quality embeddings available (as of 2024).
    """
    API_KEY = os.getenv("OPENAI_API_KEY", "")
    MODEL = "gpt-3.5-turbo"  # For future LLM integration
    EMBEDDING_MODEL = "text-embedding-ada-002"  # Best embeddings available

class AppConfig(Config, EndeeConfig, OpenAIConfig):
    """Application configuration combining all settings
    
    Combines all config classes using multiple inheritance.
    This way, everywhere in the app, you just do AppConfig()
    and get access to all settings.
    """
    VERSION = "1.0.0"
    APP_NAME = "Endee Semantic Search"
