from dotenv import load_dotenv
import os

from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

def get_llm_from_google():
    return ChatGoogleGenerativeAI(
    model=os.getenv("CHAT_MODEL", "gemini-3.1-flash-lite"),
    api_key=os.environ["GOOGLE_API_KEY"],
)

llm = get_llm_from_google()