from models.chunk import Chunk
from services.bge_embedding_provider import BGEEmbeddingProvider
from services.embedding_service import EmbeddingService
from config.settings import Settings

settings = Settings()
_provider = BGEEmbeddingProvider(settings)


embedding_service = EmbeddingService(_provider)


chunks = [
    Chunk(
        chunk_id="doc1_c0",
        document_id="doc1",
        text="Employees can carry forward 30 days of leave.",
        chunk_index=0,
        metadata={"source": "hr_policy.pdf"}
    ),
    Chunk(
        chunk_id="doc1_c1",
        document_id="doc1",
        text="Employees receive medical insurance.",
        chunk_index=1,
        metadata={"source": "hr_policy.pdf"}
    )
]

results = embedding_service.embed(chunks)

assert len(results) == 2
assert results[0].chunk_id == "doc1_c0"
assert results[1].chunk_id == "doc1_c1"

assert len(results[0].vector) == results[0].dimensions
assert len(results[0].vector) == results[0].dimensions

assert results[0].vector != results[1].vector