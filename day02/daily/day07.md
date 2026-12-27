# Day 07 – StudyBuddy Web App with Streamlit

## Objective

Build a web application for StudyBuddy using Streamlit and integrate the chatbot and study features developed in previous days.

## What I Built

Created `app.py` to turn StudyBuddy into an interactive web application.

### Features Implemented

**1. Chat with StudyBuddy**
- Integrated the chatbot developed on Day 06.
- Used `st.chat_input()` to accept user questions.
- Used `st.chat_message()` to display user and assistant messages.
- Used `st.session_state` to maintain conversation history.

**2. Explain**
- Added a topic input field in the sidebar.
- Integrated the existing `study_chain`.
- Generated an explanation in exactly three short revision points.

**3. Flashcards**
- Integrated the `make_flashcards()` function.
- Generated five structured flashcards for a selected topic.
- Used Streamlit expanders to reveal individual answers.

## Technologies Used

- Python
- Streamlit
- LangChain
- Groq LLM
- Ollama
- Pydantic

## Testing and Results

Tested all three features successfully.

|   Feature  |      Test Input     |                       Result                            |
|------------|---------------------|---------------------------------------------------------|
|    Chat    |   What is Python?   | Beginner-friendly explanation with a follow-up question |
|   Explain  |    Java functions   |              Three revision bullet points               |
| Flashcards |   Python functions  |            Five question-and-answer flashcards          |

All three features worked successfully in the Streamlit application.

## What I Learned

- How to build interactive web applications using Streamlit.
- How to use `st.session_state` to preserve application data across reruns.
- How to integrate existing LangChain chains into a web interface.
- How to display structured LLM outputs using Streamlit expanders.
- How to organize and document a small AI application.

## Challenges and Observations

- Initially, I needed to understand why the Streamlit terminal continued running after the application opened. I learned that this is normal because Streamlit keeps its server running while the app is active.
- I tested the Chat, Explain, and Flashcards features separately to verify that each feature worked correctly.
- Reusing the chatbot and chains from previous days made it easier to build the web interface without rewriting the underlying logic.

## GitHub Deliverables

- `day02/app.py`
- `day02/requirements.txt`
- `screenshots/studybuddy-v0.1.png`
- Updated `README.md`

**Git commit:** `769339d`

**Release tag:** `StudyBuddy-v0.1`

## Outcome

Successfully built and tested the first web version of StudyBuddy using Streamlit.

**StudyBuddy v0.1 is ready!**