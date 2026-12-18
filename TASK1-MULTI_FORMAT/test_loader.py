from pathlib import Path

from ingestion.hashing import calculate_file_hash
from ingestion.metadata import extract_metadata
from ingestion.registry import (
    is_file_changed,
    update_registry
)

file_path = Path("input_files/excel/sample_sales.xlsx")

file_hash = calculate_file_hash(file_path)
metadata = extract_metadata(file_path)

if is_file_changed(file_path, file_hash):
    print("FILE CHANGED - RE-INDEX REQUIRED")
    update_registry(file_path, file_hash, metadata)
    print("Registry Updated")
else:
    print("FILE UNCHANGED - SKIP PROCESSING")