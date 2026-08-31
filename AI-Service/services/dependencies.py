from config.settings import Settings

# Loaders
from loaders.file_type_detector import FileTypeDetector
from loaders.loader_factory import LoaderFactory
from loaders.pdf_loader import PdfLoader

# Ingestion services
from services.chunk_service import ChunkService
from services.embedding_service import EmbeddingService
from services.bge_embedding_provider import BGEEmbeddingProvider
from services.ingestion_service import IngestionService

# Vector store
from services.vector_store import VectorStore
from services.in_memory_vector_store import InMemoryVectorStore

# Chat services
from services.memory_service import MemoryService
from services.retrieval_service import RetrievalService
from services.prompt_service import PromptService
from services.llm_service import LLMService
from services.chat_service import ChatService

# Embedding abstraction
from services.embedding_provider import EmbeddingProvider


# ============================================================
# Configuration
# ============================================================

_settings = Settings()


# ============================================================
# Vector Store
# ============================================================

_vector_store: VectorStore = InMemoryVectorStore()


def get_vector_store() -> VectorStore:
    return _vector_store


# ============================================================
# Memory
# ============================================================

_memory_service = MemoryService()


def get_memory_service() -> MemoryService:
    return _memory_service


# ============================================================
# Embedding
# ============================================================

_embedding_provider: EmbeddingProvider = BGEEmbeddingProvider(
    _settings
)

_embedding_service = EmbeddingService(
    provider=_embedding_provider
)


def get_embedding_provider() -> EmbeddingProvider:
    return _embedding_provider


def get_embedding_service() -> EmbeddingService:
    return _embedding_service


# ============================================================
# Loaders
# ============================================================

_pdf_loader = PdfLoader()

_file_type_detector = FileTypeDetector()

_loader_factory = LoaderFactory(
    pdf_loader=_pdf_loader
)


# ============================================================
# Chunking
# ============================================================

_chunk_service = ChunkService()


# ============================================================
# Ingestion
# ============================================================

_ingestion_service = IngestionService(
    file_type_detector=_file_type_detector,
    loader_factory=_loader_factory,
    chunk_service=_chunk_service,
    embedding_service=_embedding_service,
    vector_store=_vector_store,
)


def get_ingestion_service() -> IngestionService:
    return _ingestion_service


# ============================================================
# Retrieval
# ============================================================

def get_retrieval_service() -> RetrievalService:

    return RetrievalService(
        vector_store=get_vector_store()
    )


# ============================================================
# Prompt
# ============================================================

def get_prompt_service() -> PromptService:
    return PromptService()


# ============================================================
# LLM
# ============================================================

def get_llm_service() -> LLMService:
    return LLMService()


# ============================================================
# Chat
# ============================================================

def get_chat_service() -> ChatService:

    return ChatService(
        retrieval_service=get_retrieval_service(),
        memory_service=get_memory_service(),
        prompt_service=get_prompt_service(),
        llm_service=get_llm_service()
    )