
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_ollama import OllamaEmbeddings
from langchain_chroma import Chroma

from studybuddy.loaders import load_all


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


def build_index():
    """Build and persist the Chroma vector store without duplicate additions."""
    store = Chroma(
        collection_name="studybuddy",
        embedding_function=get_embeddings(),
        persist_directory="./chroma_db",
    )

    # Add documents only when the collection is empty.
    if not store.get(limit=1)["ids"]:
        docs = load_all("data")
        chunks = split_docs(docs)
        store.add_documents(chunks)
        print(f"Added {len(chunks)} chunks to Chroma.")

    else:
        print(f"Chroma index already exists with {store._collection.count()} chunks.")

    return store


def get_retriever(store, k=4, search_type="similarity"):
    """Return a retriever using similarity or MMR search."""
    return store.as_retriever(
        search_type=search_type,
        search_kwargs={"k": k},
    )
