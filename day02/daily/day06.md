# Day 6 – A Chatbot That Remembers

## What I Learned

Today I learned how conversation history helps an LLM remember previous messages.

- LLMs are stateless by default.
- Conversation history must be sent with every request.
- Longer histories consume more tokens and can increase response time.
- Trimming conversation history helps control its size.
- A system message defines the chatbot's personality and behaviour.

## What I Built

I created a conversational chatbot called StudyBuddy using LangChain.

Files created:
- `studybuddy/chat.py` – contains the chat function and history-trimming logic.
- `run_day06.py` – runs the interactive chatbot in the terminal.

StudyBuddy has a friendly teaching persona. It explains concepts in simple language and asks a short question to check understanding.

## Experiment: Conversation Memory

I introduced myself and shared my exam date:

- Name: Vaishnavi
- Exam date: January 5, 2027

I then asked StudyBuddy about prompt templates, LCEL in LangChain, and Python functions.

When I finally asked for my name and exam date, StudyBuddy could no longer recall them.

## Observation

The chatbot initially remembered my name and exam date correctly.

After several more messages, the earlier information was removed because the conversation history was trimmed to the system message and the last four messages.

This demonstrated that the LLM only receives the conversation history provided by the application.

## Key Takeaway

Conversation history gives an LLM the context needed to respond consistently across multiple turns. However, trimming history can cause it to lose access to older information.

**Day 6 Status:** Completed and tested successfully.