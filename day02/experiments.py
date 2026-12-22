
import httpx
from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()

http_client = httpx.Client(
    timeout=30.0,
    trust_env=False
)

llm = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0.3,
    http_client=http_client
)

question = "Explain artificial intelligence in simple words."

personas = [
    "You are a patient teacher for absolute beginners.",
    "You are a strict examiner. Explain clearly and directly.",
    "You are a friendly person who explains everything using cricket examples."
]

for i, persona in enumerate(personas, start=1):
    print(f"\n--- Experiment {i} ---")
    print("System message:", persona)

    reply = llm.invoke([
        ("system", persona),
        ("human", question)
    ])

    print("AI response:", reply.content)
