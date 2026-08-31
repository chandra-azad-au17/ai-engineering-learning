from pydantic import BaseModel, Field
from typing import Any, Dict

class VectorRecord(BaseModel):
    chunk_id:str
    document_id: str
    text: str
    vector: list[float]
    metadata: dict[str, Any] = Field(default_factory=dict)