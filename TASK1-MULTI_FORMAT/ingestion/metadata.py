import os
from datetime import datetime

def extract_metadata(file_path):
    metadata = {
        "file_name": os.path.basename(file_path),
        "file_extension": os.path.splitext(file_path)[1].lower(),
        "file_size": os.path.getsize(file_path),
        "created_at": datetime.fromtimestamp(
            os.path.getctime(file_path)
        ).isoformat(),
        "modified_at": datetime.fromtimestamp(
            os.path.getmtime(file_path)
        ).isoformat()
    }

    return metadata