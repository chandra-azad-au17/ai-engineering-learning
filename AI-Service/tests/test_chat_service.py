import pytest

from models.chunk import Chunk
from services.chat_service import ChatService
from services.memory_service import MemoryService
from services.prompt_service import PromptService


class FakeRetrievalService:

    async def retrieve(
        self,
        question: str,
        history,
        top_k: int = 4,
    ):

        return [
            Chunk(
                chunk_id="chunk_1",
                document_id="doc_1",
                text=(
                    "Employees can carry forward "
                    "up to 20 days of annual leave."
                ),
                chunk_index=0,
                metadata={
                    "source": "leave_policy.pdf",
                    "page": 1,
                },
            )
        ]


class FakeLLMService:

    async def generate(
        self,
        prompt: str,
    ) -> str:

        return (
            "Employees can carry forward "
            "up to 20 days of annual leave."
        )


@pytest.mark.asyncio
async def test_chat_service_retrieves_generates_and_saves_memory():

    # --------------------------------------------------------
    # Arrange
    # --------------------------------------------------------

    memory_service = MemoryService()

    retrieval_service = FakeRetrievalService()

    prompt_service = PromptService()

    llm_service = FakeLLMService()

    chat_service = ChatService(
        retrieval_service=retrieval_service,
        memory_service=memory_service,
        prompt_service=prompt_service,
        llm_service=llm_service,
    )

    conversation_id = "conversation_123"

    question = (
        "How many leave days can I carry forward?"
    )

    # --------------------------------------------------------
    # Act
    # --------------------------------------------------------

    answer = await chat_service.handle_message(
        conversation_id=conversation_id,
        question=question,
    )

    # --------------------------------------------------------
    # Assert answer
    # --------------------------------------------------------

    assert answer == (
        "Employees can carry forward "
        "up to 20 days of annual leave."
    )

    # --------------------------------------------------------
    # Assert memory
    # --------------------------------------------------------

    history = memory_service.get_history(
        conversation_id
    )

    assert len(history) == 1

    assert history[0].conversation_id == conversation_id

    assert history[0].question == question

    assert history[0].answer == answer