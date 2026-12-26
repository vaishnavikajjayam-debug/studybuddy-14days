
from studybuddy.chat import SYSTEM_MESSAGE, chat


# Start a conversation with the system message
history = [SYSTEM_MESSAGE]

print("\n===== STUDYBUDDY DAY 6 TEST =====")
print("Type 'quit' to exit.\n")

while True:
    user_text = input("You: ")

    if user_text.lower() in {"quit", "exit"}:
        print("StudyBuddy: Happy learning! See you again.")
        break

    # Get StudyBuddy's reply and updated conversation history
    reply, history = chat(history, user_text)

    print("\nStudyBuddy:", reply)
    print()
