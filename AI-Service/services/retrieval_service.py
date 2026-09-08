from typing import List
from services.vector_store import VectorStore
from services.query_rewrite_service import QueryRewriteService
from models.memory_record import MemoryRecord
from models.chunk import Chunk
from services.query_embedding_service import QueryEmbeddingService


class RetrievalService:
    """Orchestrates knowledge retrieval using an abstracted VectorStore."""

    def __init__(self, vector_store: VectorStore, query_rewrite_service:QueryRewriteService, query_embedding_service: QueryEmbeddingService):
        # Injects the abstraction (VectorStore), not a concrete DB like FAISS
        self._vector_store = vector_store
        self._query_rewrite_service = query_rewrite_service
        self._query_embedding_service = query_embedding_service
        

    async def retrieve(self, question: str, history:List[MemoryRecord], top_k: int = 4) -> List[Chunk]:
        """Retrieves relevant knowledge chunks for a given query."""

        rewritten_query = await self._query_rewrite_service.rewrite( history=history,
    question=question)
        query_vector = self._query_embedding_service.embed(rewritten_query)

        return self._vector_store.search(query_vector, top_k=top_k)