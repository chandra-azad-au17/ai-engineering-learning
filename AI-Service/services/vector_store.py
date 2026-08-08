from abc import abstractmethod,ABC
from dataclasses import dataclass
from typing import Any, Dict, Optional
from models.chunk import Chunk

class VectorStore(ABC):

    @abstractmethod
    def search(self,question:str, top_k:int) ->list[Chunk]:
        pass
