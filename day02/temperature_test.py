
import httpx
from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()

http_client = httpx.Client(
    timeout=30.0,
    trust_env=False
)

question = "Explain artificial intelligence using a funny example."

for temp in [0, 1]:
    print(f"\n--- Temperature: {temp} ---")

    llm = ChatGroq(
        model="openai/gpt-oss-120b",
        temperature=temp,
        http_client=http_client
    )

    reply = llm.invoke([
        ("system", "You are a friendly and creative teacher."),
        ("human", question)
    ])

    print(reply.content)
