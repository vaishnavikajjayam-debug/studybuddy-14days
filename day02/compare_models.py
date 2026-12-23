
import time
from langchain_groq import ChatGroq
from langchain_ollama import ChatOllama
from studybuddy.llm import get_llm

# Three models to compare
models = {
    "Large Groq (GPT-OSS 120B)": get_llm(temperature=0.3),
    "Small Groq (GPT-OSS 20B)": ChatGroq(
        model="openai/gpt-oss-20b",
        temperature=0.3
    ),
    "Local Ollama (Llama 3.2)": ChatOllama(
        model="llama3.2",
        temperature=0.3
    )
}

# Same three prompts for every model
prompts = [
    "What is generative AI? Explain in simple words.",
    "Explain the difference between AI and machine learning in three points.",
    "Give three practical examples of AI agents in education."
]

for prompt_number, prompt in enumerate(prompts, start=1):
    print("\n" + "=" * 70)
    print(f"PROMPT {prompt_number}: {prompt}")
    print("=" * 70)

    for model_name, model in models.items():
        start_time = time.perf_counter()

        try:
            response = model.invoke(prompt)
            elapsed = time.perf_counter() - start_time

            print(f"\nMODEL: {model_name}")
            print(f"TIME: {elapsed:.2f} seconds")
            print(f"ANSWER: {response.content}")

        except Exception as error:
            print(f"\nMODEL: {model_name}")
            print(f"ERROR: {error}")
