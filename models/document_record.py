from typing import Any, Dict
from pydantic import BaseModel, Field


class DocumentRecord(BaseModel):
    content: str
    source: str
    metadata: Dict[str, Any] = Field(default_factory=dict)