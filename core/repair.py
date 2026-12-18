from __future__ import annotations
from pathlib import Path
from .backup import BackupManager
from .downloader import download_verified
from .integrity import ManifestFile

def repair_file(root: str | Path, entry: ManifestFile, backup: BackupManager) -> dict:
    """Repair only from an HTTPS URL and hash supplied by a trusted manifest."""
    if not entry.url:
        raise ValueError("No official verified source is listed. Use the software's official launcher repair feature.")
    target = Path(root) / entry.path
    saved = backup.backup(target) if target.exists() else None
    staged = target.with_suffix(target.suffix + ".fixora-download")
    download_verified(entry.url, staged, entry.sha256)
    staged.replace(target)  # downloads are data only; they are never executed
    return {"path": entry.path, "backup": str(saved) if saved else None, "status": "repaired"}
