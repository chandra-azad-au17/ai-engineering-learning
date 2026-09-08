import pytest

from models.memory_record import MemoryRecord
from models.vector_record import VectorRecord

from services.in_memory_vector_store import InMemoryVectorStore
from services.query_embedding_service import QueryEmbeddingService
from services.retrieval_service import RetrievalService


class FakeQueryEmbeddingProvider:

    @property
    def model_name(self):
        return "fake-model"

    @property
    def dimension(self):
        return 3

    @property
    def max_input_length(self):
        return 100

    @property
    def provider_name(self):
        return "fake"

    def embed(
        self,
        texts: list[str]
    ) -> list[list[float]]:

        return [
            [1.0, 0.0, 0.0]
            for _ in texts
        ]


class FakeQueryRewriteService:

    async def rewrite(
        self,
        history: list[MemoryRecord],
        question: str,
    ) -> str:

        return "annual leave policy"


@pytest.mark.asyncio
async def test_retrieval_pipeline_returns_relevant_chunks():

    # --------------------------------------------------------
    # Arrange
    # --------------------------------------------------------

    vector_store = InMemoryVectorStore()

    vector_store.upsert(
        [
            VectorRecord(
                chunk_id="chunk_1",
                document_id="doc_1",
                text="Employees receive 20 days of annual leave.",
                chunk_index=0,
                vector=[1.0, 0.0, 0.0],
                metadata={},
            ),
            VectorRecord(
                chunk_id="chunk_2",
                document_id="doc_1",
                text="Employees receive medical insurance.",
                chunk_index=1,
                vector=[0.0, 1.0, 0.0],
                metadata={},
            ),
        ]
    )

    fake_provider = FakeQueryEmbeddingProvider()

    query_embedding_service = QueryEmbeddingService(
        provider=fake_provider
    )

    query_rewrite_service = FakeQueryRewriteService()

    retrieval_service = RetrievalService(
        vector_store=vector_store,
        query_rewrite_service=query_rewrite_service,
        query_embedding_service=query_embedding_service,
    )

    # --------------------------------------------------------
    # Act
    # --------------------------------------------------------

    results = await retrieval_service.retrieve(
        question="How many annual leave days do employees get?",
        history=[],
        top_k=1,
    )

    # --------------------------------------------------------
    # Assert
    # --------------------------------------------------------

    assert len(results) == 1

    assert results[0].chunk_id == "chunk_1"

    assert (
        results[0].text
        == "Employees receive 20 days of annual leave."
    )