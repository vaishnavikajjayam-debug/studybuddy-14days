
# Day 10 – Vector Stores and Retrievers

## Objective
Learn how vector stores save embeddings and how retrievers
find relevant document chunks using semantic search.

## 1. Tools Used
- LangChain Chroma
- Ollama embeddings
- nomic-embed-text
- Python
- Chroma persistent storage

## 2. Vector Store Implementation
Created a Chroma vector store using:
- Collection: studybuddy
- Persistence directory: ./chroma_db
- Embedding model: nomic-embed-text

The index contains 438 chunks.

Persistence test:
- First run: Added 438 chunks.
- Second run: Reused existing index.
- Total remained 438 chunks.
- No duplicate chunks were added.

## 3. Semantic Search Experiment

Tested five questions:

1. How do I define a reusable function in Python?
2. What are the differences between Python lists and dictionaries?
3. How can I read and write files using Python?
4. How do I handle errors and exceptions in Python?
5. What are Python modules and how can I reuse code from them?

Results:
- Python functions: python_notes.txt, Functions section.
- Lists and dictionaries: PDF page 43, Dictionaries section.
- File handling: PDF page 62, Reading and Writing Files.
- Exceptions: PDF pages 70–73, Errors and Exceptions.
- Modules: PDF pages 48 and 57, Modules section.

At least four questions retrieved relevant passages.
The lists-versus-dictionaries question retrieved a relevant
dictionary passage, but did not fully explain the comparison.

## 4. k Comparison

Question:
How can I read and write files using Python?

k = 2:
- Returned two focused passages.
- PDF pages 62 and 117.

k = 6:
- Returned six passages.
- Included additional relevant information from page 63.
- Also included less relevant passages from pages 8 and 6.

Observation:
A higher k provides more context but may introduce noise.
A lower k provides more focused results.

## 5. Similarity Search vs MMR

Used k = 4 for both methods.

Similarity search returned pages:
62, 117, 8, 63.

MMR returned pages:
62, 117, 8, 13.

Observation:
Both methods returned the same first three passages.
MMR selected a different fourth passage to increase diversity.
However, diversity does not always mean greater relevance.

## 6. Key Learnings

- Vector stores save document embeddings for efficient retrieval.
- Chroma supports persistent local storage.
- Semantic search retrieves content based on meaning.
- The k parameter controls the number of retrieved chunks.
- MMR balances relevance and diversity.
- Retrieval quality depends on document quality and chunking.

## 7. Project Files
- studybuddy/kb.py
- test_retrieval.py
- test_k_comparison.py
- test_mmr.py
- requirements.txt
- chroma_db/ (local persisted database; not committed)

## Conclusion
Successfully implemented a persistent Chroma vector store
and tested semantic search, k-based retrieval, and MMR.
