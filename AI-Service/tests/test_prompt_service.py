from models.chunk import Chunk
from models.memory_record import MemoryRecord
from services.prompt_service import PromptService


def test_prompt_service_builds_grounded_prompt():
    # --------------------------------------------------------
    # Arrange
    # --------------------------------------------------------

    prompt_service = PromptService()

    history = [
        MemoryRecord(
            conversation_id="conversation_123",
            question="How many leave days do employees get?",
            answer="Employees receive 20 days of annual leave.",
        )
    ]

    chunks = [
        Chunk(
            chunk_id="chunk_1",
            document_id="doc_1",
            text="Employees receive 20 days of annual leave.",
            chunk_index=0,
            metadata={
                "source": "employee_handbook.pdf"
            },
        )
    ]

    question = "Can I carry forward my annual leave?"

    # --------------------------------------------------------
    # Act
    # --------------------------------------------------------

    prompt = prompt_service.build_prompt(
        question=question,
        history=history,
        chunks=chunks,
    )

    # --------------------------------------------------------
    # Assert
    # --------------------------------------------------------

    # Grounding instructions
    assert "using ONLY the retrieved context" in prompt
    assert "do not have enough information" in prompt
    assert "Do not invent facts" in prompt

    # Conversation history
    assert "How many leave days do employees get?" in prompt
    assert "Employees receive 20 days of annual leave." in prompt

    # Retrieved context
    assert "[Chunk ID: chunk_1]" in prompt
    assert "[Source: employee_handbook.pdf]" in prompt
    assert "Employees receive 20 days of annual leave." in prompt

    # Current question
    assert "Can I carry forward my annual leave?" in prompt

    # Prompt sections
    assert "Conversation History:" in prompt
    assert "Retrieved Context:" in prompt
    assert "User Question:" in prompt
    assert "Answer:" in prompt


def test_prompt_service_handles_empty_history_and_chunks():
    # --------------------------------------------------------
    # Arrange
    # --------------------------------------------------------

    prompt_service = PromptService()

    # --------------------------------------------------------
    # Act
    # --------------------------------------------------------

    prompt = prompt_service.build_prompt(
        question="What is the leave policy?",
        history=[],
        chunks=[],
    )

    # --------------------------------------------------------
    # Assert
    # --------------------------------------------------------

    assert "No previous conversation." in prompt
    assert "No relevant context was retrieved." in prompt
    assert "What is the leave policy?" in prompt


def test_prompt_service_uses_unknown_source_when_metadata_missing():
    # --------------------------------------------------------
    # Arrange
    # --------------------------------------------------------

    prompt_service = PromptService()

    chunk = Chunk(
        chunk_id="chunk_2",
        document_id="doc_2",
        text="Employees are eligible for medical insurance.",
        chunk_index=0,
        metadata={},
    )

    # --------------------------------------------------------
    # Act
    # --------------------------------------------------------

    prompt = prompt_service.build_prompt(
        question="What insurance benefits are available?",
        history=[],
        chunks=[chunk],
    )

    # --------------------------------------------------------
    # Assert
    # --------------------------------------------------------

    assert "[Source: unknown]" in prompt
    assert "Employees are eligible for medical insurance." in prompt
