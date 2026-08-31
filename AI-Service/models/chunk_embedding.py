from typing import Dict, Any
from pydantic import BaseModel

class ChunkEmbedding(BaseModel):
    chunk_id:str
    vector: list[float]
    model_name : str
    dimensions: int
    max_input_length: int
    provider: str