import hashlib
from pathlib import Path


def calculate_file_hash(file_path):
    """Generate SHA-256 hash for a file."""

    sha256 = hashlib.sha256()

    with open(file_path, "rb") as file:
        for chunk in iter(lambda: file.read(4096), b""):
            sha256.update(chunk)

    return sha256.hexdigest()


if __name__ == "__main__":
    file_path = Path("input_files/excel/sample_sales.xlsx")

    file_hash = calculate_file_hash(file_path)

    print("File:", file_path.name)
    print("SHA-256 Hash:", file_hash)