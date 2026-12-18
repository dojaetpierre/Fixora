from __future__ import annotations
from pathlib import Path
import requests
from .integrity import sha256_file

def download_verified(url: str, destination: str | Path, expected_sha256: str) -> Path:
    if not url.lower().startswith("https://"): raise ValueError("Only HTTPS replacement sources are allowed")
    destination = Path(destination); destination.parent.mkdir(parents=True, exist_ok=True)
    with requests.get(url, stream=True, timeout=(10, 60)) as response:
        response.raise_for_status()
        with destination.open("wb") as handle:
            for chunk in response.iter_content(1024 * 1024):
                if chunk: handle.write(chunk)
    if sha256_file(destination).lower() != expected_sha256.lower():
        destination.unlink(missing_ok=True); raise ValueError("Downloaded file did not match trusted SHA-256")
    return destination

