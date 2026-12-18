import sqlite3
from pathlib import Path

base_dir = Path("experiments")

for db_path in sorted(base_dir.glob("*/enterprise.db")):

    conn = sqlite3.connect(db_path)

    documents = conn.execute(
        "SELECT COUNT(*) FROM documents"
    ).fetchone()[0]

    chunks = conn.execute(
        "SELECT COUNT(*) FROM document_chunks"
    ).fetchone()[0]

    print(f"\nVariant: {db_path.parent.name}")
    print(f"Documents: {documents}")
    print(f"Chunks: {chunks}")

    conn.close()