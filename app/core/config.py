import os
from dotenv import load_dotenv

load_dotenv()


class Settings:

    DATABASE_URL: str = os.getenv("DATABASE_URL")

    SERVICENOW_INSTANCE: str = os.getenv("SERVICENOW_INSTANCE")
    SERVICENOW_USER: str = os.getenv("SERVICENOW_USER")
    SERVICENOW_PASSWORD: str = os.getenv("SERVICENOW_PASSWORD")

    GROQ_API_KEY: str = os.getenv("GROQ_API_KEY")

    LANGCHAIN_TRACING_V2: str = os.getenv("LANGCHAIN_TRACING_V2")
    LANGCHAIN_ENDPOINT: str = os.getenv("LANGCHAIN_ENDPOINT")
    LANGCHAIN_API_KEY: str = os.getenv("LANGCHAIN_API_KEY")
    LANGCHAIN_PROJECT: str = os.getenv("LANGCHAIN_PROJECT")

    LOG_LEVEL: str = os.getenv("LOG_LEVEL", "INFO")


settings = Settings()