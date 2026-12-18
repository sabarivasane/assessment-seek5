import json
from pathlib import Path
from ragas.run_config import RunConfig

from datasets import Dataset
from langchain_ollama import ChatOllama, OllamaEmbeddings
from ragas import evaluate
from ragas.metrics import (
    Faithfulness,
    ResponseRelevancy,
    LLMContextPrecisionWithReference,
    LLMContextRecall,
)

BASE_DIR = Path(__file__).resolve().parent
INPUT_FILE = BASE_DIR / "evaluation_input.jsonl"
OUTPUT_FILE = BASE_DIR / "config_a_results.csv"

llm = ChatOllama(
    model="llama3.1:8b",
    temperature=0
)

embeddings = OllamaEmbeddings(
    model="nomic-embed-text:latest"
)

with open(INPUT_FILE, "r", encoding="utf-8") as file:
    records = [json.loads(line) for line in file if line.strip()]

# RAGAS requires all four evaluation fields.
valid_records = [
    row for row in records
    if row.get("retrieved_contexts")
    and row.get("reference")
    and row.get("response")
]

print("Total records:", len(records))
print("Records with context:", len(valid_records))

dataset = Dataset.from_list(valid_records)

metrics = [
    Faithfulness(),
    ResponseRelevancy(),
    LLMContextPrecisionWithReference(),
    LLMContextRecall(),
]

run_config = RunConfig(
    timeout=600,
    max_retries=2,
    max_workers=1
)

result = evaluate(
    dataset=dataset,
    metrics=metrics,
    llm=llm,
    embeddings=embeddings,
    run_config=run_config
)
result_df = result.to_pandas()
result_df.to_csv(OUTPUT_FILE, index=False)

print("\nCONFIG A - RAGAS RESULTS")
print(result)
print("\nSaved:", OUTPUT_FILE)