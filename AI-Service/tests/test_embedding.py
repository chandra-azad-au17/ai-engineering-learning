from models.chunk import Chunk
from services.embedding_service import EmbeddingService
from services.fake_embedding_provider import FakeEmbeddingProvider


provider = FakeEmbeddingProvider(
    model_name="fake-model",
    max_input_length=512,
    provider_name="fake",
    dimensions=3
)

embedding_service = EmbeddingService(provider)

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

# Verify the results
assert len(results) == 2

assert results[0].chunk_id == "doc1_c0"
assert results[1].chunk_id == "doc1_c1"

assert results[0].vector == [0.1, 0.2, 0.3]
assert results[1].vector == [0.1, 0.2, 0.3]

assert results[0].dimensions == 3
assert results[1].dimensions == 3

assert results[0].model_name == "fake-model"
assert results[0].provider == "fake"

print("All tests passed!")