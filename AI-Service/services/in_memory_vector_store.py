from typing import List, Dict, Any
from services.vector_store import VectorStore
from models.chunk import Chunk
from models.vector_record import VectorRecord

class InMemoryVectorStore(VectorStore):
    """Temporary in-memory implementation for testing without external DB dependencies."""

    def __init__(self):
        self._store: Dict[str, VectorRecord] = {}
        

    def search(self, question: str, top_k: int = 4) -> List[Chunk]:
        # Simple placeholder match / slice for now; FAISS/Embedding logic replaces this later
        records = list(self._store.values())[:top_k]

        return [
            Chunk(
                chunk_id= item.chunk_id,
                document_id= item.document_id,
                text= item.text,
                chunk_index = item.metadata.get("chunk_index",0),
                metadata= item.metadata
            )
            for item in records
        ]

    def upsert(self, vector_record: list[VectorRecord]) -> None:
        for record in vector_record:
            self._store[record.chunk_id] = record