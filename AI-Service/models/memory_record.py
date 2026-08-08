from pydantic import BaseModel

class MemoryRecord (BaseModel):
    session_id: str
    question: str
    answer: str
    timestamp: str