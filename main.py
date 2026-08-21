from pathlib import Path
import hashlib
import sys
from collections import defaultdict

def sha256(path, chunk_size=1024 * 1024):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        while chunk := f.read(chunk_size):
            h.update(chunk)
    return h.hexdigest()

def find_duplicates(folder):
    groups = defaultdict(list)
    for path in Path(folder).rglob("*"):
        if path.is_file():
            try:
                groups[sha256(path)].append(path)
            except OSError:
                pass
    return [files for files in groups.values() if len(files) > 1]

if __name__ == "__main__":
    folder = sys.argv[1] if len(sys.argv) > 1 else "."
    for group in find_duplicates(folder):
        print("\nDUPLICATE GROUP")
        for path in group:
            print(" -", path)
