from models.vector_record import VectorRecord
from services.in_memory_vector_store import (
    InMemoryVectorStore,
    cosine_similarity,
)


def test_cosine_similarity_identical_vectors():
    result = cosine_similarity(
        [1.0, 0.0, 0.0],
        [1.0, 0.0, 0.0],
    )

    assert result == 1.0


def test_cosine_similarity_orthogonal_vectors():
    result = cosine_similarity(
        [1.0, 0.0],
        [0.0, 1.0],
    )

    assert result == 0.0


def test_cosine_similarity_zero_vector():
    result = cosine_similarity(
        [0.0, 0.0],
        [1.0, 0.0],
    )

    assert result == 0.0


def test_upsert_and_search_returns_most_similar_chunk():

    store = InMemoryVectorStore()

    records = [
        VectorRecord(
            chunk_id="chunk_1",
            document_id="doc_1",
            text="Annual leave policy",
            chunk_index=0,
            vector=[1.0, 0.0, 0.0],
            metadata={"source": "hr_policy.pdf"},
        ),
        VectorRecord(
            chunk_id="chunk_2",
            document_id="doc_1",
            text="Medical insurance policy",
            chunk_index=1,
            vector=[0.0, 1.0, 0.0],
            metadata={"source": "benefits.pdf"},
        ),
        VectorRecord(
            chunk_id="chunk_3",
            document_id="doc_2",
            text="Software deployment process",
            chunk_index=0,
            vector=[0.0, 0.0, 1.0],
            metadata={"source": "engineering.pdf"},
        ),
    ]

    store.upsert(records)

    query_vector = [0.9, 0.1, 0.0]

    results = store.search(
        query_vector=query_vector,
        top_k=2,
    )

    assert len(results) == 2

    # Most similar to the query
    assert results[0].chunk_id == "chunk_1"

    # Second most similar
    assert results[1].chunk_id == "chunk_2"

def test_search_empty_store_returns_empty_list():

    store = InMemoryVectorStore()

    results = store.search(
        query_vector=[1.0, 0.0],
        top_k=3,
    )

    assert results == []

def test_upsert_updates_existing_record():

    store = InMemoryVectorStore()

    original_record = VectorRecord(
        chunk_id="chunk_1",
        document_id="doc_1",
        text="Old leave policy",
        chunk_index=0,
        vector=[1.0, 0.0],
        metadata={"version": "old"},
    )

    updated_record = VectorRecord(
        chunk_id="chunk_1",
        document_id="doc_1",
        text="Updated leave policy",
        chunk_index=0,
        vector=[0.0, 1.0],
        metadata={"version": "new"},
    )

    store.upsert([original_record])
    store.upsert([updated_record])

    results = store.search(
        query_vector=[0.0, 1.0],
        top_k=1,
    )

    assert len(results) == 1

    assert results[0].chunk_id == "chunk_1"
    assert results[0].text == "Updated leave policy"
    assert results[0].metadata["version"] == "new"