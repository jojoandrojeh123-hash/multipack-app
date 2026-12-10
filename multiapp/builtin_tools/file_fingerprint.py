import hashlib
from pathlib import Path


TOOL = {
    "id": "file-fingerprint",
    "name": "File Fingerprint",
    "category": "binary",
    "description": "Show a local file's size and SHA-256 digest without modifying it.",
}


def run():
    path = Path(input("File path: ").strip().strip('"')).expanduser()
    if not path.is_file():
        print("That file does not exist.")
        return
    digest = hashlib.sha256()
    with path.open("rb") as file:
        for chunk in iter(lambda: file.read(1024 * 1024), b""):
            digest.update(chunk)
    print(f"Size:   {path.stat().st_size} bytes")
    print(f"SHA256: {digest.hexdigest()}")