import os
import httpx
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_ollama import ChatOllama


def get_llm(temperature=0.3):
    load_dotenv()

    provider = os.getenv("LLM_PROVIDER", "groq").lower()

    if provider == "groq":
        api_key = os.getenv("GROQ_API_KEY")

        if not api_key:
            raise ValueError("GROQ_API_KEY is missing in the .env file.")

        return ChatGroq(
            model="openai/gpt-oss-120b",
            temperature=temperature,
            http_client=httpx.Client(
                timeout=30.0,
                trust_env=False
            )
        )

    elif provider == "ollama":
        return ChatOllama(
            model="llama3.2",
            temperature=temperature
        )

    else:
        raise ValueError(
            "Invalid LLM_PROVIDER. Choose 'groq' or 'ollama'."
        )