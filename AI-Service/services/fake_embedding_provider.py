from services.embedding_provider import EmbeddingProvider


class FakeEmbeddingProvider(EmbeddingProvider):

    def __init__(self, model_name:str,max_input_length:int,provider_name:str,dimensions:int):
        self._model_name = model_name
        self._dimensions = dimensions
        self._max_input_length = max_input_length
        self._provider_name = provider_name


    @property
    def model_name(self) ->str:
        return self._model_name

    @property
    def dimensions(self) ->int:
        return self._dimensions

    @property
    def max_input_length(self) ->int:
        return self._max_input_length


    @property
    def provider_name(self):
        return self._provider_name

    def embed(self, texts:list[str]) ->list[list[float]]:
        vectors = []
        for text in texts:
            vector = [0.1, 0.2, 0.3]
            vectors.append(vector)

        return vectors
