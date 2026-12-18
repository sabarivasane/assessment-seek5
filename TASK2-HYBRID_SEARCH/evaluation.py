from sample_chunks import chunks
from bm25_search import BM25Search
from vector_search import VectorSearch
from hybrid_search import HybridSearch
from reranker import CrossEncoderReranker

questions = [
    {"query": "What is HR-204?", "expected": ("hr_policy.pdf", 1)},
    {"query": "How many casual leave days are available per year?", "expected": ("hr_policy.pdf", 1)},
    {"query": "Who approves annual leave requests?", "expected": ("hr_policy.pdf", 2)},
    {"query": "What happens when an employee is sick?", "expected": ("hr_policy.pdf", 3)},
    {"query": "Where should employees apply for leave?", "expected": ("hr_policy.pdf", 4)},
    {"query": "When does unused casual leave expire?", "expected": ("hr_policy.pdf", 5)},
    {"query": "When should new employees complete onboarding?", "expected": ("employee_handbook.docx", 1)},
    {"query": "Which department manages attendance records?", "expected": ("employee_handbook.docx", 2)},
    {"query": "How many people work in Finance?", "expected": ("leave_data.xlsx", 1)},
    {"query": "What is the employee count in HR department?", "expected": ("leave_data.xlsx", 2)}
]

bm25 = BM25Search(chunks)
vector = VectorSearch(chunks)
hybrid = HybridSearch(bm25, vector)
reranker = CrossEncoderReranker()

methods = {
    "BM25": lambda q: bm25.search(q, top_k=3),
    "Vector": lambda q: vector.search(q, top_k=3),
    "Hybrid": lambda q: hybrid.search(q, top_k=3),
    "Hybrid + Reranker": lambda q: reranker.rerank(
        q, hybrid.search(q, top_k=20), top_k=3
    )
}

for method_name, search_function in methods.items():
    hits = 0

    for question in questions:
        results = search_function(question["query"])

        found = any(
            (doc["source"], doc["chunk_id"]) == question["expected"]
            for doc in results
        )

        if found:
            hits += 1

    hit_rate = hits / len(questions) * 100

    print(f"{method_name}: {hits}/10 ({hit_rate:.1f}%)")