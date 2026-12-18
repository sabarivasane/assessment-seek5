import json
from pathlib import Path

from langchain_ollama import ChatOllama, OllamaEmbeddings
from ragas import EvaluationDataset, evaluate
from ragas.metrics import Faithfulness, ResponseRelevancy

BASE_DIR = Path(__file__).resolve().parent
DATASET_PATH = BASE_DIR / "golden_dataset.jsonl"

# Ollama LLM
llm = ChatOllama(
    model="llama3.1:8b",
    temperature=0
)

# Ollama Embedding Model
embeddings = OllamaEmbeddings(
    model="nomic-embed-text:latest"
)

# Load golden dataset
samples = []

with open(DATASET_PATH, "r", encoding="utf-8") as file:
    for line in file:
        if line.strip():
            samples.append(json.loads(line))

print("Total Questions:", len(samples))

# Evaluation dataset
dataset = EvaluationDataset.from_list(samples)

# RAGAS evaluation
result = evaluate(
    dataset=dataset,
    metrics=[
        Faithfulness(),
        ResponseRelevancy()
    ],
    llm=llm,
    embeddings=embeddings
)

print("\nRAGAS EVALUATION RESULTS")
print(result)

# Save results
result_df = result.to_pandas()
result_df.to_csv(BASE_DIR / "evaluation_results.csv", index=False)

print("\nResults saved to evaluation_results.csv")