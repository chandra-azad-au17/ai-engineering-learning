from models.chunk import Chunk
from models.chunk_embedding import ChunkEmbedding
from services.embedding_provider import EmbeddingProvider

class EmbeddingService():
    def __init__(self, provider:EmbeddingProvider):
        self._provider = provider

    def embed(self, chunks:list[Chunk]) ->list[ChunkEmbedding]:

        texts = [chunk.text for chunk in chunks]
        vectors = self._provider.embed(texts)
        embeddings:list[ChunkEmbedding] = []
        for chunk, vector in zip(chunks,vectors):
             embeddings.append(
                ChunkEmbedding(
                    chunk_id = chunk.chunk_id,
                    vector = vector,
                    model_name = self._provider.model_name,
                    dimensions = self._provider.dimensions,
                    max_input_length = self._provider.max_input_length,
                    provider = self._provider.provider_name
                )
            )

        return embeddings

    