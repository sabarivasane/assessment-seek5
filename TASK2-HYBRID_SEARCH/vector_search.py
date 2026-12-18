import numpy as np
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity


class VectorSearch:

    def __init__(self, chunks):
        self.chunks = chunks
        self.model = SentenceTransformer(
            "sentence-transformers/all-MiniLM-L6-v2"
        )

        texts = [chunk["text"] for chunk in chunks]
        self.embeddings = self.model.encode(
            texts,
            convert_to_numpy=True
        )

    def search(self, query, top_k=5):
        query_embedding = self.model.encode(
            [query],
            convert_to_numpy=True
        )

        scores = cosine_similarity(
            query_embedding,
            self.embeddings
        )[0]

        ranked = np.argsort(scores)[::-1][:top_k]

        return [
            {
                **self.chunks[index],
                "score": float(scores[index])
            }
            for index in ranked
        ]