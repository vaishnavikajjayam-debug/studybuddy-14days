
from langchain_core.messages import SystemMessage, HumanMessage
from studybuddy.llm import get_llm


# Load the LLM
llm = get_llm()

# StudyBuddy's personality and instructions
SYSTEM_MESSAGE = SystemMessage(
    content=(
        "You are StudyBuddy, a friendly and encouraging study helper "
        "for beginners. Explain concepts in simple language. "
        "Focus on Python, AI, and LangChain when relevant. "
        "At the end of explanations, ask one short question "
        "to check the learner's understanding. "
        "If you are unsure about something, say so."
    )
)

# Keep the system message and the last four conversation messages
MAX_HISTORY_MESSAGES = 4


def chat(history, user_text):
    # Start with the system message if history is empty
    if not history:
        history = [SYSTEM_MESSAGE]

    # Add the user's new message
    history = list(history)
    history.append(HumanMessage(content=user_text))

    # Send the conversation history to the LLM
    reply = llm.invoke(history)

    # Add the assistant's response to history
    updated_history = history + [reply]

    # Preserve the system message and keep only the last four messages
    updated_history = (
        [updated_history[0]]
        + updated_history[-MAX_HISTORY_MESSAGES:]
    )

    # Return the reply and updated conversation history
    return reply.content, updated_history
