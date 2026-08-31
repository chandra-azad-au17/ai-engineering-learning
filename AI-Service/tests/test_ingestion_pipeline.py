from pathlib import Path

from services.ingestion_service import IngestionService
from services.in_memory_vector_store import InMemoryVectorStore
from services.chunk_service import ChunkService
from services.embedding_service import EmbeddingService
from services.bge_embedding_provider import BGEEmbeddingProvider

from loaders.file_type_detector import FileTypeDetector
from loaders.loader_factory import LoaderFactory
from loaders.pdf_loader import PdfLoader

from config.settings import Settings


def test_pdf_ingestion_pipeline():

    # --------------------------------------------------
    # Arrange
    # --------------------------------------------------

    pdf_path = Path("tests/data/Clims-Features.pdf")

    settings = Settings()

    pdf_loader = PdfLoader()

    detector = FileTypeDetector()

    factory = LoaderFactory(
        pdf_loader=pdf_loader
    )

    chunk_service = ChunkService(
        chunk_size=500,
        chunk_overlap=50
    )

    embedding_provider = BGEEmbeddingProvider(
        settings
    )

    embedding_service = EmbeddingService(
        provider=embedding_provider
    )

    vector_store = InMemoryVectorStore()

    ingestion_service = IngestionService(
        file_type_detector=detector,
        loader_factory=factory,
        chunk_service=chunk_service,
        embedding_service=embedding_service,
        vector_store=vector_store
    )

    # --------------------------------------------------
    # Act
    # --------------------------------------------------

    ingestion_service.handle_ingestion(
        str(pdf_path)
    )

    # --------------------------------------------------
    # Assert
    # --------------------------------------------------

    assert len(vector_store._store) > 0

    records = list(
        vector_store._store.values()
    )

    assert all(
        record.chunk_id
        for record in records
    )

    assert all(
        record.document_id
        for record in records
    )

    assert all(
        record.text.strip()
        for record in records
    )

    assert all(
        len(record.vector) == 1024
        for record in records
    )

    assert all(
        record.metadata["embedding_model"]
        == "BAAI/bge-m3"
        for record in records
    )

    print(
        f"Ingestion pipeline successful. "
        f"Created {len(records)} vector records."
    )