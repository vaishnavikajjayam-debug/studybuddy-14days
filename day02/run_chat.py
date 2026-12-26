from langchain_core.messages import SystemMessage, HumanMessage
from studybuddy.llm import get_llm

# Load the LLM
llm = get_llm()

# Start conversation with StudyBuddy's persona
history = [
    SystemMessage(
        content="You are StudyBuddy, a friendly study helper for beginners."
    )
]

print("\n===== STUDYBUDDY CHAT =====")
print("Tell StudyBuddy about yourself!")
print("Type 'quit' to exit.\n")

while True:
    text = input("You: ")

    if text.lower() in {"quit", "exit"}:
        print("StudyBuddy: Happy learning! See you again.")
        break

    # Add the user's message to history
    history.append(HumanMessage(content=text))

    # Send the complete conversation history to the LLM
    reply = llm.invoke(history)

    # Save the AI reply in history
    history.append(reply)

    # Keep the system message and the last 10 messages
    history = [history[0]] + history[-4:]

    print("StudyBuddy:", reply.content)
