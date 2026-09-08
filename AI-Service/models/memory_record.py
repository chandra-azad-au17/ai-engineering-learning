from datetime import datetime, timezone
from pydantic import BaseModel, Field


class MemoryRecord(BaseModel):

    conversation_id: str

    question: str

    answer: str

    timestamp: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc)
    )