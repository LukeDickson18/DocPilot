import os

from langchain_google_genai import ChatGoogleGenerativeAI

GENAI_BASE_URL = os.environ.get("GENAI_BASE_URL") or None
GENAI_MODEL_NAME = os.environ.get("GENAI_MODEL_NAME") or '"gemini-2.5-flash"'
GENAI_API_KEY = os.environ.get("GENAI_API_KEY")
if not GENAI_API_KEY:
    raise NotImplementedError("GENAI_API_KEY is not set in environment variables.")



def get_genai_llm():
    genai_params = {
        "model" : GENAI_MODEL_NAME,
        "api_key": GENAI_API_KEY,
    }
    if GENAI_BASE_URL:
        genai_params["base_url"] = GENAI_BASE_URL
        
    return ChatGoogleGenerativeAI(**genai_params)
