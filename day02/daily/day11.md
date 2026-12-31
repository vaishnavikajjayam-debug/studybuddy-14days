## Day 11 — Build a RAG Chatbot With Sources



## Objective

Build a Retrieval-Augmented Generation (RAG) chatbot

that answers questions using my study notes and displays

the sources used.



## Concepts Learned

\- RAG: Retrieval, Augmentation and Generation.

\- Difference between closed-book and open-book LLMs.

\- Grounding answers in retrieved context.

\- Displaying source filenames and page numbers.

\- Handling questions that cannot be answered from notes.



## Implementation

\- Created `studybuddy/rag.py`.

\- Used the existing Chroma vector database.

\- Reused the existing retriever with k=4.

\- Created a prompt that restricts answers to retrieved context.

\- Added a fallback response:

&#x20; "I don't know from these notes."

\- Added an Ask my notes feature to Streamlit.

\- Displayed retrieved sources in an expandable section.



## Testing


### Answerable questions

Tested five questions about:

1\. Python functions.

2\. Lists and dictionaries.

3\. File handling.

4\. Errors and exceptions.

5\. Python modules.



The chatbot generated relevant answers with source information.



### Unanswerable questions

Tested:

1\. What is the capital of Japan?

2\. Who won the 2024 Olympic men's 100-metre final?



Both returned:

"I don't know from these notes."



### Streamlit testing

\- Asked a question about reusable Python functions.

\- Received an answer supported by python\_notes.txt.

\- Verified retrieved PDF source pages were displayed.

\- Asked an unrelated question about Japan.

\- Confirmed the chatbot returned the fallback response.



## Observations

\- The existing Chroma database contained 438 chunks.

\- Text files do not always contain page metadata.

\- The retriever sometimes returns unrelated chunks.

\- The chatbot correctly avoided inventing answers for the

&#x20; two unanswerable test questions.



## Files Created or Updated

\- `studybuddy/rag.py`

\- `app.py`

\- `test\_rag.py`

\- `test\_rag\_unknown.py`

\- `daily/day11.md`



## Learning Outcome

I learned how to build a RAG pipeline that retrieves

relevant notes, generates grounded answers and displays

sources. I also learned why an LLM should admit when

the available documents do not contain an answer.

