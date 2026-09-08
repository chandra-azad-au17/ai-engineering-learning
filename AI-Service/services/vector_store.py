from abc import abstractmethod,ABC
from dataclasses import dataclass
from typing import Any, Dict, Optional
from models.chunk import Chunk
from models.vector_record import VectorRecord

class VectorStore(ABC):

    @abstractmethod
    def search(self,query_vector: list[float], top_k:int) ->list[Chunk]:
        """Performs vector similarity search given a dense query vector."""
        pass

    @abstractmethod
    def upsert(self, vector_record:list[VectorRecord])->None:
        """Saves or updates vector embeddings and metadata."""
        pass