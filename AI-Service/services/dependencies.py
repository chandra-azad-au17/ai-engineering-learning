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

# Retrieval & Chat services
from services.memory_service import MemoryService
from services.retrieval_service import RetrievalService
from services.query_rewrite_service import QueryRewriteService
from services.query_embedding_service import QueryEmbeddingService
from services.prompt_service import PromptService
from services.chat_service import ChatService

# Embedding abstraction
from services.embedding_provider import EmbeddingProvider

# LLM Service
from services.llm_provider import LLMProvider
from services.llm_service import LLMService
from services.fake_llm_provider import FakeLLMProvider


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
# LLM
# ============================================================

#_llm_service = LLMService()

_llm_provider: LLMProvider = FakeLLMProvider()

_llm_service = LLMService(provider=_llm_provider)

def get_llm_provider() -> LLMProvider:
    return _llm_provider

def get_llm_service() -> LLMService:
    return _llm_service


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
# Query Optimization
# ============================================================

_query_rewrite_service = QueryRewriteService(
    llm_service=_llm_service
)

_query_embedding_service = QueryEmbeddingService(
    provider=_embedding_provider
)


def get_query_rewrite_service() -> QueryRewriteService:
    return _query_rewrite_service


def get_query_embedding_service() -> QueryEmbeddingService:
    return _query_embedding_service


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

_retrieval_service = RetrievalService(
    vector_store=_vector_store,
    query_rewrite_service=_query_rewrite_service,
    query_embedding_service=_query_embedding_service,
)


def get_retrieval_service() -> RetrievalService:
    return _retrieval_service


# ============================================================
# Prompt
# ============================================================

_prompt_service = PromptService()


def get_prompt_service() -> PromptService:
    return _prompt_service


# ============================================================
# Chat
# ============================================================

_chat_service = ChatService(
    retrieval_service=_retrieval_service,
    memory_service=_memory_service,
    prompt_service=_prompt_service,
    llm_service=_llm_service,
)


def get_chat_service() -> ChatService:
    return _chat_service