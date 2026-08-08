from typing import Any, Dict, Optional
from pydantic import BaseModel, Field

class Chunk(BaseModel):
    chunk_id: str
    document_id: str
    text: str
    chunk_index: int
    metadata: Dict[str, Any] = Field(default_factory=dict)
