
from langchain_google_genai import ChatGoogleGenerativeAI

# Import settings from the config package
from ..config.config import settings


# Initialize the Gemini chat model
llm = ChatGoogleGenerativeAI(
    model=settings.google_model,
    google_api_key=settings.google_api_key,
    timeout=30,
    max_retries=1
)
