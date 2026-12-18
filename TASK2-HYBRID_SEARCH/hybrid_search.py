class HybridSearch:

    def __init__(self, bm25, vector):
        self.bm25 = bm25
        self.vector = vector

    def search(self, query, top_k=5, rrf_k=60):

        bm25_results = self.bm25.search(query, top_k=20)
        vector_results = self.vector.search(query, top_k=20)

        scores = {}
        documents = {}

        for rank, doc in enumerate(bm25_results, start=1):
            doc_id = doc["source"] + str(doc["chunk_id"])
            scores[doc_id] = scores.get(doc_id, 0) + 1 / (rrf_k + rank)
            documents[doc_id] = doc

        for rank, doc in enumerate(vector_results, start=1):
            doc_id = doc["source"] + str(doc["chunk_id"])
            scores[doc_id] = scores.get(doc_id, 0) + 1 / (rrf_k + rank)
            documents[doc_id] = doc

        ranked = sorted(
            scores.items(),
            key=lambda item: item[1],
            reverse=True
        )

        return [
            {**documents[doc_id], "rrf_score": score}
            for doc_id, score in ranked[:top_k]
        ]