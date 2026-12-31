from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough

from studybuddy.llm import get_llm
from studybuddy.kb import build_index, get_retriever


# Build or reuse the persistent Chroma vector store.
store = build_index()

# Retrieve the four most relevant document chunks.
retriever = get_retriever(store, k=4, search_type="similarity")


# Prompt: answer only using the retrieved notes.
rag_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """You are StudyBuddy, a helpful AI study assistant.

Answer the user's question using ONLY the context provided below.

Rules:
1. Do not use outside knowledge or make up information.
2. If the context does not contain the answer, respond exactly:
   I don't know from these notes.
3. Keep the answer clear and beginner-friendly.
4. At the end, list the actual source filenames and page numbers
   from the context that support your answer.
5. Never invent a source or page number.

Context:
{context}"""
    ),
    ("human", "{question}"),
])


def format_docs(docs):
    """Format retrieved chunks with their source and page metadata."""
    if not docs:
        return "No relevant notes were retrieved."

    formatted = []

    for doc in docs:
        source = doc.metadata.get("source", "Unknown source")
        page = doc.metadata.get("page", "Not available")

        formatted.append(
            f"[SOURCE: {source} | PAGE: {page}]\n"
            f"{doc.page_content}"
        )

    return "\n\n".join(formatted)


# RAG pipeline: Retrieve -> Augment -> Generate.
rag_chain = (
    {
        "context": retriever | format_docs,
        "question": RunnablePassthrough(),
    }
    | rag_prompt
    | get_llm()
    | StrOutputParser()
)