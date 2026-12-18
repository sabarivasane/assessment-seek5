import re
from rank_bm25 import BM25Okapi


class BM25Search:

    def __init__(self, chunks):
        self.chunks = chunks
        tokenized_chunks = [
            self.tokenize(chunk["text"])
            for chunk in chunks
        ]
        self.index = BM25Okapi(tokenized_chunks)

    def tokenize(self, text):
        return re.findall(r"\b\w+\b", text.lower())

    def search(self, query, top_k=5):
        tokens = self.tokenize(query)
        scores = self.index.get_scores(tokens)

        ranked = sorted(
            enumerate(scores),
            key=lambda x: x[1],
            reverse=True
        )

        return [
            {
                **self.chunks[index],
                "score": float(score)
            }
            for index, score in ranked[:top_k]
        ]