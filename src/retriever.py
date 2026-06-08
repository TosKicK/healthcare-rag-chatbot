import numpy as np

from src.embeddings import EmbeddingModel
from src.vector_store import (
    VectorStore,
    load_metadata
)


class Retriever:

    def __init__(self):

        self.embedder = EmbeddingModel()

        self.index = VectorStore.load(
            "vectorstore/faiss_index.bin"
        )

        self.metadata = load_metadata(
            "vectorstore/metadata.pkl"
        )

    def retrieve(self, query, k=1):

        query_embedding = (
            self.embedder.encode_query(query)
        )

        query_embedding = np.array(
            query_embedding,
            dtype="float32"
        )

        distances, indices = (
            self.index.search(
                query_embedding,
                k
            )
        )

        results = []

        for idx in indices[0]:

            results.append(
                self.metadata[idx]
            )

        return results


if __name__ == "__main__":

    retriever = Retriever()

    results = retriever.retrieve(
        "Who is eligible for Ayushman Bharat?"
    )

    for i, result in enumerate(results):

        print(f"\nResult {i+1}")
        print("-" * 50)

        print(
            result["source"]
        )

        print(
            result["text"][:300]
        )