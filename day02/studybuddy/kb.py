from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_ollama import OllamaEmbeddings


def split_docs(docs):
    """Split documents into smaller chunks for retrieval."""
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200,
    )
    return splitter.split_documents(docs)


def get_embeddings():
    """Return the local Ollama embedding model."""
    return OllamaEmbeddings(model="nomic-embed-text")
