# from models.chunk import Chunk
# from models.chunk_embedding import ChunkEmbedding
# from models.vector_record import VectorRecord
# from services.embedding_service import EmbeddingService
# from services.vector_store import VectorStore
# from services.document_service import DocumentService
# from services.chunk_service import ChunkService

# class IngestionService:

#     def __init__(self,document_service:DocumentService,
#                   chunk_service:ChunkService, 
#                   embedding_service: EmbeddingService,
#                     vector_store: VectorStore):
#         self.document_service = document_service
#         self.chunk_service = chunk_service
#         self.embedding_service = embedding_service
#         self.vector_store = vector_store

#     def handle_ingestion(self, file_path:str):

#         documents = self.document_service.load_pdf(file_path)
#         chunks = self.chunk_service.chunk_documents(document_record =list[tuple[documents]])
#         embeddings = self.embedding_service.embed(chunks= chunks)
#         vector_records = self._build_vector_record(chunks,embeddings)
#         self.vector_store.upsert(vector_record= vector_records)
        
#     def _build_vector_record(self, chunks: list[Chunk], embeddings: list[ChunkEmbedding]) -> list[VectorRecord]:

#         embedding_map = {embedding.chunk_id : embedding
#                          for embedding in embeddings}
#         record=[]

#         for chunk in chunks:
#             embedding = embedding_map.get(chunk.chunk_id)
#             if embedding is None:
#                 raise ValueError (f"Embedding not found for chunk: {chunk.chunk_id}")

#             record.append (
#                 VectorRecord(
#                     chunk_id= chunk.chunk_id,
#                     document_id= chunk.document_id,
#                     text= chunk.text,
#                     vector= embedding.vector,
#                     metadata= {
#                         ** chunk.metadata,
#                         "embedding_model": embedding.model_name,
#                         "embedding_dimension": embedding.dimensions,
#                         "embedding_provider": embedding.provider
#                     }
#                 )
#             )

#             return record


from models.chunk import Chunk
from models.chunk_embedding import ChunkEmbedding
from models.vector_record import VectorRecord

from services.embedding_service import EmbeddingService
from services.vector_store import VectorStore
from services.chunk_service import ChunkService

from loaders.file_type_detector import FileTypeDetector
from loaders.loader_factory import LoaderFactory


class IngestionService:

    def __init__(
        self,
        file_type_detector: FileTypeDetector,
        loader_factory: LoaderFactory,
        chunk_service: ChunkService,
        embedding_service: EmbeddingService,
        vector_store: VectorStore,
    ):
        self._file_type_detector = file_type_detector
        self._loader_factory = loader_factory
        self._chunk_service = chunk_service
        self._embedding_service = embedding_service
        self._vector_store = vector_store

    def handle_ingestion(self, source: str) -> None:

        # 1. Determine source type
        file_type = self._file_type_detector.detect(source)

        # 2. Select appropriate loader
        loader = self._loader_factory.get_loader(file_type)

        # 3. Load documents
        documents = loader.load(source)

        # 4. Process one document at a time
        for document in documents:

            # 5. Chunk
            chunks = self._chunk_service.chunk_document(document)

            if not chunks:
                continue

            # 6. Generate embeddings
            embeddings = self._embedding_service.embed(chunks)

            # 7. Build vector records
            vector_records = self._build_vector_records(
                chunks,
                embeddings
            )

            # 8. Store vectors
            self._vector_store.upsert(vector_records)

    def _build_vector_records(
        self,
        chunks: list[Chunk],
        embeddings: list[ChunkEmbedding],
    ) -> list[VectorRecord]:

        embedding_map = {
            embedding.chunk_id: embedding
            for embedding in embeddings
        }

        records: list[VectorRecord] = []

        for chunk in chunks:

            embedding = embedding_map.get(chunk.chunk_id)

            if embedding is None:
                raise ValueError(
                    f"Embedding not found for chunk: {chunk.chunk_id}"
                )

            records.append(
                VectorRecord(
                    chunk_id=chunk.chunk_id,
                    document_id=chunk.document_id,
                    text=chunk.text,
                    vector=embedding.vector,
                    metadata={
                        **chunk.metadata,
                        "embedding_model": embedding.model_name,
                        "embedding_dimension": embedding.dimensions,
                        "embedding_provider": embedding.provider,
                    },
                )
            )

        return records