from typing import List, Dict

from services.memory_service import MemoryService
from services.retrieval_service import RetrievalService
from services.prompt_service import PromptService
from services.llm_service import LLMService

from models.memory_record import MemoryRecord


class ChatService:

    def __init__(
        self,
        retrieval_service: RetrievalService,
        memory_service: MemoryService,
        prompt_service: PromptService,
        llm_service: LLMService
    ):
        self._retrieval_service = retrieval_service
        self._memory_service = memory_service
        self._prompt_service = prompt_service
        self._llm_service = llm_service

    async def handle_message(
        self,
        conversation_id: str,
        question: str
    ) -> str:

        # Step 1 - Retrieve conversation history
        history = self._memory_service.get_history(
            conversation_id
        )

        # Step 2 - Retrieve relevant knowledge
        chunks = await self._retrieval_service.retrieve(
            question=question,
            history = history,
            top_k=4
        )

        # Step 3 - Build final prompt
        prompt = self._prompt_service.build_prompt(
            history=history,
            question=question,
            chunks=chunks
        )

        # Step 4 - Generate answer
        answer = await self._llm_service.generate(
            prompt
        )

        # Step 5 - Save conversation
        record = MemoryRecord(
            conversation_id=conversation_id,
            question=question,
            answer=answer
        )

        self._memory_service.save(record)

        return answer