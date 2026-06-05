# config/settings.py
import os
import streamlit as st
from pydantic_settings import BaseSettings, SettingsConfigDict
from streamlit.errors import StreamlitSecretNotFoundError

def get_safeguarded_api_key() -> str:
    """Safely extracts the API Key across both web server and CLI testing sessions."""
    try:
        if st.secrets and "OPENAI_API_KEY" in st.secrets:
            return st.secrets["OPENAI_API_KEY"]
    except (StreamlitSecretNotFoundError, FileNotFoundError, KeyError, RuntimeError):
        pass
    return os.getenv("OPENAI_API_KEY", "")

class CompilerSettings(BaseSettings):
    OPENROUTER_BASE_URL: str = "https://openrouter.ai/api/v1"
    OPENAI_API_KEY: str = get_safeguarded_api_key()
    
    # SWAP TO THE MOST STABLE SHARED FREE ROUTE ON OPENROUTER
    CODEGEN_MODEL: str = "openai/gpt-oss-120b:free"
    
    MAX_REPAIR_ATTEMPTS: int = 3

    model_config = SettingsConfigDict(
        env_file=".env",
        extra="allow"
    )

settings = CompilerSettings()