from __future__ import annotations
from dataclasses import dataclass, asdict
from pathlib import Path
from typing import Callable
from .integrity import ManifestFile, sha256_file

@dataclass
class ScanIssue:
    kind: str; path: str; detail: str

@dataclass
class ScanResult:
    root: str; files_scanned: int; issues: list[ScanIssue]
    def to_dict(self): return {"root": self.root, "files_scanned": self.files_scanned, "issues": [asdict(x) for x in self.issues]}

def scan_folder(root: str | Path, manifest: dict[str, ManifestFile] | None = None,
                progress: Callable[[int, str], None] | None = None) -> ScanResult:
    root = Path(root); manifest = manifest or {}; issues: list[ScanIssue] = []; found = set(); count = 0
    for item in root.rglob("*"):
        if not item.is_file(): continue
        count += 1; relative = item.relative_to(root).as_posix(); found.add(relative)
        expected = manifest.get(relative)
        if expected:
            if expected.size is not None and item.stat().st_size != expected.size:
                issues.append(ScanIssue("size_mismatch", relative, f"Expected {expected.size} bytes"))
            elif sha256_file(item) != expected.sha256:
                issues.append(ScanIssue("hash_mismatch", relative, "SHA-256 differs from trusted manifest"))
        elif manifest:
            issues.append(ScanIssue("unexpected_file", relative, "Not listed in trusted manifest"))
        if progress: progress(count, relative)
    for relative in manifest.keys() - found:
        issues.append(ScanIssue("missing_file", relative, "Listed by trusted manifest but not found"))
    return ScanResult(str(root), count, issues)

