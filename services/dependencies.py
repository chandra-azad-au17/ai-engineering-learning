from services.vector_store import VectorStore
from services.in_memory_vector_store import InMemoryVectorStore

from services.memory_service import MemoryService
from services.retrieval_service import RetrievalService
from services.prompt_service import PromptService
from services.llm_service import LLMService
from services.chat_service import ChatService


# Temporary singleton-like instances
_vector_store = InMemoryVectorStore()
_memory_service = MemoryService()


def get_vector_store() -> VectorStore:
    return _vector_store


def get_memory_service() -> MemoryService:
    return _memory_service


def get_retrieval_service() -> RetrievalService:
    return RetrievalService(
        vector_store=get_vector_store()
    )


def get_prompt_service() -> PromptService:
    return PromptService()


def get_llm_service() -> LLMService:
    return LLMService()


def get_chat_service() -> ChatService:
    return ChatService(
        retrieval_service=get_retrieval_service(),
        memory_service=get_memory_service(),
        prompt_service=get_prompt_service(),
        llm_service=get_llm_service()
    )