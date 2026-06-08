import faiss
import pickle


class VectorStore:

    def __init__(self, dimension):
        self.index = faiss.IndexFlatL2(dimension)

    def add_embeddings(self, embeddings):
        self.index.add(embeddings)

    def search(self, query_embedding, k=3):
        distances, indices = self.index.search(
            query_embedding,
            k
        )
        return distances, indices

    def save(self, path):
        faiss.write_index(
            self.index,
            path
        )

    @staticmethod
    def load(path):
        return faiss.read_index(path)


def save_metadata(metadata, path):

    with open(path, "wb") as f:
        pickle.dump(metadata, f)


def load_metadata(path):

    with open(path, "rb") as f:
        return pickle.load(f)