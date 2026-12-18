import asyncio
from pathlib import Path

from ingestion.document_loader import extract_document
from ingestion.hashing import calculate_file_hash
from ingestion.metadata import extract_metadata
from ingestion.registry import is_file_changed, update_registry


async def process_file(file_path):
    file_path = Path(file_path)

    file_hash = calculate_file_hash(file_path)

    if not is_file_changed(file_path, file_hash):
        print(f"SKIPPED: {file_path.name} - No changes")
        return

    print(f"PROCESSING: {file_path.name}")

    text = await asyncio.to_thread(extract_document, file_path)
    metadata = extract_metadata(file_path)

    update_registry(file_path, file_hash, metadata)

    print(f"SUCCESS: {file_path.name}")
    print(f"Extracted characters: {len(text)}")


async def ingest_folder(folder_path):
    files = [
        path for path in Path(folder_path).rglob("*")
        if path.is_file()
    ]

    await asyncio.gather(
        *(process_file(path) for path in files)
    )


if __name__ == "__main__":
    asyncio.run(ingest_folder("input_files"))