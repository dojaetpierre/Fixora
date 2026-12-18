from __future__ import annotations
import shutil, uuid
from pathlib import Path

class BackupManager:
    def __init__(self, base: str | Path): self.base = Path(base); self.base.mkdir(parents=True, exist_ok=True)
    def backup(self, source: str | Path) -> Path:
        source = Path(source); target = self.base / uuid.uuid4().hex / source.name; target.parent.mkdir(parents=True)
        shutil.copy2(source, target); return target
    def restore(self, backup: str | Path, destination: str | Path) -> None:
        Path(destination).parent.mkdir(parents=True, exist_ok=True); shutil.copy2(backup, destination)

