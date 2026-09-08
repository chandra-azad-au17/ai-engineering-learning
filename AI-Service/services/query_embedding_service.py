from services.embedding_provider import EmbeddingProvider

class QueryEmbeddingService:

    def __init__(self, provider: EmbeddingProvider):
        self._provider = provider

    def embed(self, query:str)-> list[float]:
        if not query or not query.strip():
            raise ValueError("Query cannot be empty.")

        vectors = self._provider.embed([query])

        if len(vectors) !=1 :
            raise ValueError("Expected exactly one embedding vector for the query")

        return vectors[0]
    