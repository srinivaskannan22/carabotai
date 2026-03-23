from openai import AzureOpenAI
from app.core.config import settings

def embedding_client() -> AzureOpenAI:
    return AzureOpenAI(
        api_version="2024-12-01-preview",
        azure_endpoint=settings.AZURE_OPENAI_CHAT_ENDPOINT,
        api_key=settings.OPENAI_API_KEY,
    )