from sentence_transformers import SentenceTransformer


class EmbeddingModel:

    def __init__(self):
        self.model = SentenceTransformer(
            "sentence-transformers/all-MiniLM-L6-v2"
        )

    def encode_documents(self, texts):
        return self.model.encode(
            texts,
            show_progress_bar=True
        )

    def encode_query(self, query):
        return self.model.encode([query])


if __name__ == "__main__":

    model = EmbeddingModel()

    embeddings = model.encode_documents([
        "Ayushman Bharat provides health insurance."
    ])

    print(embeddings.shape)