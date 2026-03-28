import json
import os
from embedder import get_embedding, cosine_similarity


class DocumentStore:
    """A simple in-memory vector store for RAG."""

    def __init__(self):
        self.documents = []

    def add_document(self, text: str, metadata: dict = None):
        """Embed and store a document."""
        print(f"  Embedding: {text[:60]}...")
        embedding = get_embedding(text)
        self.documents.append({
            "text": text,
            "embedding": embedding,
            "metadata": metadata or {}
        })

    def search(self, query: str, top_k: int = 3) -> list[dict]:
        """Find the most relevant documents for a query."""
        query_embedding = get_embedding(query)

        scored = []
        for doc in self.documents:
            score = cosine_similarity(query_embedding, doc["embedding"])
            scored.append({
                "text": doc["text"],
                "metadata": doc["metadata"],
                "score": score
            })

        scored.sort(key=lambda x: x["score"], reverse=True)
        return scored[:top_k]

    def save(self, filepath: str):
        """Save the document store to disk."""
        data = []
        for doc in self.documents:
            data.append({
                "text": doc["text"],
                "embedding": doc["embedding"],
                "metadata": doc["metadata"]
            })
        with open(filepath, "w") as f:
            json.dump(data, f)
        print(f"Saved {len(data)} documents to {filepath}")

    def load(self, filepath: str):
        """Load the document store from disk."""
        with open(filepath, "r") as f:
            data = json.load(f)
        self.documents = data
        print(f"Loaded {len(data)} documents from {filepath}")