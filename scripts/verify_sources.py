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
    digest = hashlib.sha256(data).hexdigest()
    if digest != record["sha256"] or len(data) != record["bytes"]:
        raise SystemExit(f"SHA-256 or length mismatch: {record['path']}")
    print(f"{digest}  {record['path']}")
