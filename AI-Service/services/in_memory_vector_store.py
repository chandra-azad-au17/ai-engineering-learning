from typing import List, Dict, Any
from services.vector_store import VectorStore
from models.chunk import Chunk
from models.vector_record import VectorRecord
import math

def cosine_similarity(vec_a: list[float], vec_b: list[float]) -> float:

    dot_product = sum(a * b for a, b in zip(vec_a, vec_b))
    norm_a = math.sqrt(sum(a *a for a in vec_a))
    norm_b = math.sqrt (sum(b * b for b in vec_b))
    if norm_a ==0 or norm_b == 0: 
        return 0.0
    return dot_product/ (norm_a * norm_b)



class InMemoryVectorStore(VectorStore):
    """Temporary in-memory implementation for testing without external DB dependencies."""

    def __init__(self):
        self._store: Dict[str, VectorRecord] = {}
        

    def search(self, query_vector: list[float], top_k: int = 4) -> List[Chunk]:
        # Simple placeholder match / slice for now; FAISS/Embedding logic replaces this later
        if not self._store:
            return []
        #records = list(self._store.values())[:top_k]

        scored_records = []
        for record in self._store.values():
            score = cosine_similarity(query_vector, record.vector)
            scored_records.append((score, record))

        scored_records.sort(key=lambda item: item[0], reverse= True)

        top_records = [record for _, record in scored_records[:top_k]]

        return [
            Chunk(
                chunk_id= item.chunk_id,
                document_id= item.document_id,
                text= item.text,
                chunk_index = item.metadata.get("chunk_index",0),
                metadata= item.metadata
            )
            for item in top_records
        ]

    def upsert(self, vector_record: list[VectorRecord]) -> None:
        for record in vector_record:
            self._store[record.chunk_id] = record