from typing import List, Dict, Any
from services.vector_store import VectorStore
from models.chunk import Chunk

class InMemoryVectorStore(VectorStore):
    """Temporary in-memory implementation for testing without external DB dependencies."""

    def __init__(self, documents: List[Dict[str, Any]] = None):
        self._store = documents or [
            {
                "text": "Our refund policy allows returns within 30 days of purchase with original receipt.",
                "metadata": {"source": "policy.pdf", "page": 1}
            },
            {
                "text": "Standard shipping takes 3-5 business days. Express shipping takes 1-2 business days.",
                "metadata": {"source": "shipping.pdf", "page": 2}
            }
        ]

    def search(self, question: str, top_k: int = 4) -> List[Chunk]:
        # Simple placeholder match / slice for now; FAISS/Embedding logic replaces this later
        results = self._store[:top_k]
        return [
            Chunk(text=item["text"], metadata=item.get("metadata"))
            for item in results
        ]