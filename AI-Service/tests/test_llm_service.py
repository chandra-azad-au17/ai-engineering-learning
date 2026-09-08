import pytest

from services.llm_service import LLMService
from services.fake_llm_provider import FakeLLMProvider


@pytest.mark.asyncio
async def test_llm_service_returns_provider_response():

    provider = FakeLLMProvider()

    llm_service = LLMService(
        provider=provider
    )

    prompt = "Hello, test prompt."

    result = await llm_service.generate(
        prompt
    )

    assert result is not None
    assert isinstance(result, str)
    assert result.strip() != ""


@pytest.mark.asyncio
async def test_llm_service_rejects_empty_prompt():

    provider = FakeLLMProvider()

    llm_service = LLMService(
        provider=provider
    )

    with pytest.raises(ValueError):

        await llm_service.generate(
            ""
        )