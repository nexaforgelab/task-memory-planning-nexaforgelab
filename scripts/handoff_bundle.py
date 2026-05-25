#!/usr/bin/env python3
"""Create a portable task handoff bundle manifest."""

from __future__ import annotations

import argparse
import hashlib
import json
import tempfile
from pathlib import Path


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    h.update(path.read_bytes())
    return h.hexdigest()


def bundle(task_dir: Path, out: Path | None = None) -> dict:
    files = []
    for path in sorted(task_dir.rglob("*")):
        if path.is_file():
            files.append({"path": str(path), "size_bytes": path.stat().st_size, "sha256": sha256(path)})
    manifest = {
        "brand": "NexaForgeLab",
        "homepage": "https://www.deeplab.im/",
        "task_dir": str(task_dir),
        "files": files,
        "handoff_checks": [
            "read task_plan.md first",
            "resume from progress.md",
            "inspect errors.md before continuing",
            "verify artifacts.json paths still exist",
        ],
    }
    if out:
        out.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return manifest


def self_test() -> dict:
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        (root / "task_plan.md").write_text("# Plan", encoding="utf-8")
        report = bundle(root, root / "manifest.json")
        return {"passed": len(report["files"]) == 1 and (root / "manifest.json").exists(), "report": report}


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("task_dir", nargs="?")
    parser.add_argument("--out", type=Path)
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    data = self_test() if args.self_test else bundle(Path(args.task_dir), args.out)
    print(json.dumps(data, ensure_ascii=False, indent=2))
    return 0 if data.get("passed", True) else 1


if __name__ == "__main__":
    raise SystemExit(main())

