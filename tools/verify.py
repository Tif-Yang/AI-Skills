"""Verify local skill files against the catalog without network access."""
import json
import subprocess
from pathlib import Path

root = Path(__file__).resolve().parents[1]
catalog = json.loads((root / "catalog.json").read_text(encoding="utf-8"))
for name, entry in catalog.items():
    if entry["distribution"] == "upstream-only":
        continue
    folder = root / "vendor" / name
    if not (folder / "LICENSE").is_file():
        raise SystemExit(f"Missing notice for {name}")
    for path, expected in entry["files"].items():
        data = (folder / path).read_bytes().replace(b"\r\n", b"\n")
        actual = subprocess.check_output(["git", "hash-object", "--stdin"], input=data)
        if actual.decode().strip() != expected:
            raise SystemExit(f"Review {name}/{path}")
    print(f"Verified {name}")
for folder in (root / "skills").iterdir():
    if folder.is_dir() and not (folder / "SKILL.md").is_file():
        raise SystemExit(f"Missing instructions for {folder.name}")
