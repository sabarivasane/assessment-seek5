import json
from pathlib import Path
from datetime import datetime, timezone

REGISTRY_PATH = Path(__file__).resolve().parent.parent / "index_registry.json"


def load_registry():
    if not REGISTRY_PATH.exists():
        return {}

    with open(REGISTRY_PATH, "r", encoding="utf-8") as file:
        return json.load(file)


def save_registry(registry):
    with open(REGISTRY_PATH, "w", encoding="utf-8") as file:
        json.dump(registry, file, indent=4)


def is_file_changed(file_path, file_hash):
    registry = load_registry()
    file_key = str(file_path)

    if file_key not in registry:
        return True

    return registry[file_key]["file_hash"] != file_hash


def update_registry(file_path, file_hash, metadata):
    registry = load_registry()

    file_key = str(file_path)

    registry[file_key] = {
        "file_hash": file_hash,
        "metadata": metadata,
        "indexed_at": datetime.now(timezone.utc).isoformat()
    }

    save_registry(registry)