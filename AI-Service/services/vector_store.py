from abc import abstractmethod,ABC
from dataclasses import dataclass
from typing import Any, Dict, Optional
from models.chunk import Chunk
from models.vector_record import VectorRecord

class VectorStore(ABC):

    @abstractmethod
    def search(self,question:str, top_k:int) ->list[Chunk]:
        pass

    @abstractmethod
    def upsert(self, vector_record:list[VectorRecord])->None:
        pass