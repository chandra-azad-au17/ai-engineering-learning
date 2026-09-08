import pytest

from models.memory_record import MemoryRecord
from services.llm_service import LLMService
from services.query_rewrite_service import QueryRewriteService


class FakeRewriteLLMProvider:

    async def generate(
        self,
        prompt: str,
    ) -> str:

        return "annual leave policy"


@pytest.mark.asyncio
async def test_query_rewrite_returns_rewritten_query():

    # Arrange
    provider = FakeRewriteLLMProvider()

    llm_service = LLMService(
        provider=provider
    )

    rewrite_service = QueryRewriteService(
        llm_service=llm_service
    )

    history = []

    question = (
        "How much can I carry forward?"
    )

    # Act
    rewritten_query = await rewrite_service.rewrite(
        history=history,
        question=question,
    )

    # Assert
    assert rewritten_query == "annual leave policy"