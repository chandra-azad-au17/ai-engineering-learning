from sentence_transformers import SentenceTransformer
from services.embedding_provider import EmbeddingProvider
from config.settings import Settings

class BGEEmbeddingProvider(EmbeddingProvider):

    def __init__(self, settings:Settings):
        self._model_name = settings.embedding_model_name
        self._provider_name = settings.embedding_provider
        self._batch_size = settings.embedding_batch_size

        self._model = SentenceTransformer(self._model_name)
        self._max_input_length = self._model.get_max_seq_length()
        self._dimension = self._model.get_embedding_dimension()


    @property
    def model_name(self):
        return self._model_name

    @property
    def max_input_length(self):
        return self._max_input_length

    @property
    def dimensions(self):
        return self._dimension

    @property
    def provider_name(self):
        return self._provider_name


    def embed(self, texts:list[str]) -> list[list[float]]:
        embedding = self._model.encode(
            texts,
            batch_size= self._batch_size,
            normalize_embeddings= True
        )

        return embedding.tolist()