from studybuddy.llm import get_llm

llm = get_llm()

response = llm.invoke([
    ("system", "You are a friendly teacher."),
    ("human", "Explain what an LLM is in simple words.")
])

print(response.content)