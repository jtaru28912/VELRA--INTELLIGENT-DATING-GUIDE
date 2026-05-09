from langchain_openai import ChatOpenAI
from backend.core.config import settings
from pydantic import SecretStr

def get_openai_llm():
    if not settings.OPENAI_API_KEY:
        raise ValueError("OPENAI_API_KEY missing")

    return ChatOpenAI(
        model=settings.MODEL_NAME,
        temperature=0.7,
        api_key=SecretStr(settings.OPENAI_API_KEY) 
    )