from sample_chunks import chunks
from bm25_search import BM25Search
from vector_search import VectorSearch
from hybrid_search import HybridSearch
from reranker import CrossEncoderReranker

query = "What is the casual leave policy HR-204?"

bm25 = BM25Search(chunks)
vector = VectorSearch(chunks)
hybrid = HybridSearch(bm25, vector)
reranker = CrossEncoderReranker()

print("\n--- BM25 RESULTS ---")
for doc in bm25.search(query, top_k=3):
    print(doc["source"], doc["chunk_id"], doc["text"])

print("\n--- VECTOR RESULTS ---")
for doc in vector.search(query, top_k=3):
    print(doc["source"], doc["chunk_id"], doc["text"])

print("\n--- HYBRID RESULTS ---")
hybrid_results = hybrid.search(query, top_k=20)
for doc in hybrid_results[:3]:
    print(doc["source"], doc["chunk_id"], doc["text"])

print("\n--- HYBRID + RERANKER RESULTS ---")
for doc in reranker.rerank(query, hybrid_results, top_k=5):
    print(doc["source"], doc["chunk_id"], doc["text"])