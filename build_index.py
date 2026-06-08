import os
import numpy as np

from src.ingest import load_documents
from src.chunking import chunk_text
from src.embeddings import EmbeddingModel
from src.vector_store import (
    VectorStore,
    save_metadata
)


VECTOR_DIR = "vectorstore"


def build():

    docs, filenames = load_documents("data")

    all_chunks = []

    metadata = []

    for doc, filename in zip(docs, filenames):

        chunks = chunk_text(
            doc,
            chunk_size=1000,
            overlap=200
        )

        for chunk in chunks:

            all_chunks.append(chunk)

            metadata.append({
                "source": filename,
                "text": chunk
            })

    print(
        f"Created {len(all_chunks)} chunks"
    )

    embedder = EmbeddingModel()

    embeddings = embedder.encode_documents(
        all_chunks
    )

    embeddings = np.array(
        embeddings,
        dtype="float32"
    )

    dimension = embeddings.shape[1]

    store = VectorStore(dimension)

    store.add_embeddings(embeddings)

    os.makedirs(
        VECTOR_DIR,
        exist_ok=True
    )

    store.save(
        f"{VECTOR_DIR}/faiss_index.bin"
    )

    save_metadata(
        metadata,
        f"{VECTOR_DIR}/metadata.pkl"
    )

    print("Index saved successfully")


if __name__ == "__main__":
    build()