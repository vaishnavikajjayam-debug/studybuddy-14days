
import streamlit as st

from studybuddy.chat import SYSTEM_MESSAGE, chat
from studybuddy.chains import study_chain, make_flashcards


# --------------------------------
# STEP 1: Configure the web page
# --------------------------------

st.set_page_config(
    page_title="StudyBuddy",
    page_icon="📚",
    layout="wide"
)

st.title("📚 StudyBuddy")
st.caption("Your friendly AI study assistant")


# --------------------------------
# STEP 2: Initialize chat history
# --------------------------------

if "history" not in st.session_state:
    st.session_state.history = [SYSTEM_MESSAGE]


# --------------------------------
# STEP 3: Create the sidebar
# --------------------------------

st.sidebar.title("Study Tools")

topic = st.sidebar.text_input(
    "Enter a topic to study",
    placeholder="Example: Python functions"
)


# --------------------------------
# STEP 4: Explain button
# --------------------------------

if st.sidebar.button("Explain", use_container_width=True):

    if topic.strip():
        with st.spinner("Preparing your explanation..."):
            try:
                explanation = study_chain.invoke(
                    {"topic": topic, "level": "beginner"}
                )
                st.session_state.explanation = explanation
            except Exception as e:
                st.sidebar.error(f"Could not generate explanation: {e}")
    else:
        st.sidebar.warning("Please enter a topic first.")


# Display the explanation
if "explanation" in st.session_state:
    st.subheader("📖 Topic Explanation")
    st.write(st.session_state.explanation)


# --------------------------------
# STEP 5: Flashcards button
# --------------------------------

if st.sidebar.button("Flashcards", use_container_width=True):

    if topic.strip():
        with st.spinner("Creating your flashcards..."):
            try:
                result = make_flashcards(topic)
                st.session_state.flashcards = result
            except Exception as e:
                st.sidebar.error(f"Could not generate flashcards: {e}")
    else:
        st.sidebar.warning("Please enter a topic first.")


# Display flashcards
if "flashcards" in st.session_state:
    st.subheader(f"📝 Flashcards: {st.session_state.flashcards.topic}")

    for index, card in enumerate(st.session_state.flashcards.cards, start=1):
        with st.expander(f"Flashcard {index}: {card.question}"):
            st.write(card.answer)


# --------------------------------
# STEP 6: Display previous messages
# --------------------------------

st.subheader("💬 Chat with StudyBuddy")

for message in st.session_state.history:
    if message.type == "human":
        with st.chat_message("user"):
            st.write(message.content)

    elif message.type == "ai":
        with st.chat_message("assistant"):
            st.write(message.content)


# --------------------------------
# STEP 7: Accept a new chat message
# --------------------------------

if prompt := st.chat_input("Ask me anything you are studying"):

    with st.chat_message("user"):
        st.write(prompt)

    with st.spinner("StudyBuddy is thinking..."):
        try:
            reply, updated_history = chat(
                st.session_state.history,
                prompt
            )

            st.session_state.history = updated_history

            with st.chat_message("assistant"):
                st.write(reply)

        except Exception as e:
            st.error(f"Something went wrong: {e}")
