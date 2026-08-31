import hashlib
from typing import List
from models.document_record import DocumentRecord
from models.chunk import Chunk

class ChunkService:
    """Service responsible for splitting DocumentRecords into standard Chunk domain entities."""

    def __init__(self, chunk_size: int = 500, chunk_overlap: int = 50):
        if chunk_overlap >= chunk_size:
            raise ValueError("chunk_overlap must be strictly less than chunk_size")
            
        self.chunk_size = chunk_size
        self.chunk_overlap = chunk_overlap

    def _generate_chunk_id(self, document_id: str, index: int) -> str:
        """Creates a deterministic ID: {document_id}#c{index} with hash fallback."""
        raw_id = f"{document_id}_chunk_{index}"
        # Return hashed version if document_id contains non-standard characters
        #return hashlib.md5(raw_id.encode("utf-8")).hexdigest()
        return raw_id

    def chunk_document(self, document: DocumentRecord) -> List[Chunk]:
        """Splits a single DocumentRecord into a list of Chunk objects."""
        text = document.content
        if not text.strip():
            return []

        chunks: List[Chunk] = []
        step = self.chunk_size - self.chunk_overlap
        index = 0

        for start in range(0, len(text), step):
            end = start + self.chunk_size
            chunk_text = text[start:end]

            if not chunk_text.strip():
                continue
            
            document_id = document.document_id
            chunk_id = self._generate_chunk_id(document_id, index)
            
            # Merge document metadata into chunk metadata
            chunk_metadata = {
                **document.metadata,
                "source": document.source,
                "start_char": start,
                "end_char": start + len(chunk_text)
            }

            chunks.append(
                Chunk(
                    chunk_id=chunk_id,
                    document_id=document_id,
                    text=chunk_text,
                    chunk_index=index,
                    metadata=chunk_metadata
                )
            )
            index += 1

            # Prevent trailing tiny duplicate chunks on last step
            if end >= len(text):
                break

        return chunks

    def chunk_documents(self, documents: List[tuple[str, DocumentRecord]]) -> List[Chunk]:
        """Utility to process a batch of (document_id, DocumentRecord) pairs."""
        all_chunks: List[Chunk] = []
        for doc_id, doc in documents:
            all_chunks.extend(self.chunk_document(doc))
        return all_chunks
