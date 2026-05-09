from langchain_openai import ChatOpenAI
from backend.core.config import settings
from pydantic import SecretStr
def get_amd_llm():
    if not settings.AMD_BASE_URL:
        raise ValueError("AMD_BASE_URL missing")

    return ChatOpenAI(
        base_url=settings.AMD_BASE_URL,
        model=settings.MODEL_NAME,
        api_key= SecretStr(settings.OPENAI_API_KEY or "EMPTY"),  
        temperature=0.5,
        )

    