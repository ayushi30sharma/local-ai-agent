# vector_store.py

from typing import List
from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings


# Load embeddings once (efficient)
def load_embeddings():
    return HuggingFaceEmbeddings(
        model_name="all-MiniLM-L6-v2",
        model_kwargs={"device": "cpu"},
        encode_kwargs={"normalize_embeddings": True}
    )


def create_vector_store(texts: List[str]):
    """
    Create FAISS vector store from list of texts.
    """
    embeddings = load_embeddings()

    # Add simple metadata (good practice)
    documents = [
        {"page_content": text, "metadata": {"source": f"doc_{i}"}}
        for i, text in enumerate(texts)
    ]

    vector_store = FAISS.from_texts(
        texts=[doc["page_content"] for doc in documents],
        embedding=embeddings,
        metadatas=[doc["metadata"] for doc in documents],
    )

    return vector_store


def save_vector_store(vector_store, path: str = "faiss_index"):
    """
    Save FAISS index locally.
    """
    vector_store.save_local(path)


def load_vector_store(path: str = "faiss_index"):
    """
    Load saved FAISS index.
    """
    embeddings = load_embeddings()
    return FAISS.load_local(path, embeddings, allow_dangerous_deserialization=True)