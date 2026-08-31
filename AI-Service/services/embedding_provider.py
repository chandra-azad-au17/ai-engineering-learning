from abc import abstractmethod,ABC
from typing import List

class EmbeddingProvider(ABC):

    @property
    @abstractmethod
    def model_name(self)->str:
        pass

    @property
    @abstractmethod
    def dimensions(self)->int:
        pass

    @property
    @abstractmethod
    def max_input_length(self) -> int:
        pass

    @property
    @abstractmethod
    def provider_name(self) ->str:
        pass

    @abstractmethod
    def embed(self,texts: list[str]) -> list[list[float]]:
        pass