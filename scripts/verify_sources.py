"""Check imported PDF identity against upstream Git blob IDs; print SHA-256."""
import hashlib
import json
from pathlib import Path

root = Path(__file__).resolve().parents[1]
records = json.loads((root / "sources/manifest.json").read_text())
for record in records:
    data = (root / record["path"]).read_bytes()
    if not data.startswith(b"%PDF-"):
        raise SystemExit(f"Not a PDF: {record['path']}")
    blob = hashlib.sha1(f"blob {len(data)}\0".encode() + data).hexdigest()
    if blob != record["git_blob_sha1"]:
        raise SystemExit(f"Source mismatch: {record['path']}")
    print(f"{hashlib.sha256(data).hexdigest()}  {record['path']}")
