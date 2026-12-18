"""Trusted-manifest parsing and streaming SHA-256 verification."""
from __future__ import annotations
import hashlib, json
from dataclasses import dataclass
from pathlib import Path

@dataclass(frozen=True)
class ManifestFile:
    path: str
    sha256: str
    size: int | None = None
    url: str | None = None

def sha256_file(path: Path, chunk_size: int = 1024 * 1024) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(chunk_size), b""):
            digest.update(chunk)
    return digest.hexdigest()

def load_manifest(path: str | Path) -> dict[str, ManifestFile]:
    """Load a user-supplied authoritative JSON manifest; never invent expected files."""
    payload = json.loads(Path(path).read_text(encoding="utf-8"))
    items = payload.get("files", payload) if isinstance(payload, dict) else payload
    result = {}
    for item in items:
        entry = ManifestFile(item["path"], item["sha256"].lower(), item.get("size"), item.get("url"))
        if Path(entry.path).is_absolute() or ".." in Path(entry.path).parts:
            raise ValueError(f"Unsafe manifest path: {entry.path}")
        result[entry.path.replace("\\", "/")] = entry
    return result

