from abc import ABC, abstractmethod
from models.document_record import DocumentRecord

class DocumentLoader(ABC):

    @abstractmethod
    def load(self, source:str)-> list[DocumentRecord]:
        pass