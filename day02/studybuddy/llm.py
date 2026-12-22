
import httpx
from dotenv import load_dotenv
from langchain_groq import ChatGroq

def get_llm(temperature=0.3):
    load_dotenv()

    http_client = httpx.Client(
        timeout=30.0,
        trust_env=False
    )

    llm = ChatGroq(
        model="openai/gpt-oss-120b",
        temperature=temperature,
        http_client=http_client
    )

    return llm
