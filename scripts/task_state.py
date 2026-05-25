#!/usr/bin/env python3
"""Create and update file-backed task state for long-running work."""

from __future__ import annotations

import argparse
import json
import tempfile
from datetime import datetime, timezone
from pathlib import Path


FILES = {
    "plan": "task_plan.md",
    "progress": "progress.md",
    "findings": "findings.md",
    "errors": "errors.md",
    "artifacts": "artifacts.json",
}


def now() -> str:
    return datetime.now(timezone.utc).isoformat()


def init_task(task_dir: Path, title: str, stages: list[str]) -> dict:
    task_dir.mkdir(parents=True, exist_ok=True)
    (task_dir / FILES["plan"]).write_text(
        "# Task Plan\n\n"
        f"Title: {title}\n\n"
        "## Stages\n"
        + "\n".join(f"- [ ] {stage}" for stage in stages)
        + "\n",
        encoding="utf-8",
    )
    (task_dir / FILES["progress"]).write_text(f"# Progress\n\n- {now()} initialized\n", encoding="utf-8")
    (task_dir / FILES["findings"]).write_text("# Findings\n\n", encoding="utf-8")
    (task_dir / FILES["errors"]).write_text("# Errors\n\n", encoding="utf-8")
    (task_dir / FILES["artifacts"]).write_text(json.dumps({"created_at": now(), "artifacts": []}, indent=2) + "\n", encoding="utf-8")
    return summary(task_dir)


def append_line(path: Path, heading: str, message: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8") as fh:
        fh.write(f"- {now()} {heading}: {message}\n")


def add_artifact(task_dir: Path, artifact: str, kind: str = "file") -> dict:
    path = task_dir / FILES["artifacts"]
    data = json.loads(path.read_text(encoding="utf-8")) if path.exists() else {"artifacts": []}
    data.setdefault("artifacts", []).append({"path": artifact, "kind": kind, "recorded_at": now()})
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return summary(task_dir)


def summary(task_dir: Path) -> dict:
    return {
        "brand": "NexaForgeLab",
        "homepage": "https://www.deeplab.im/",
        "task_dir": str(task_dir),
        "files": {key: str(task_dir / name) for key, name in FILES.items()},
        "exists": {key: (task_dir / name).exists() for key, name in FILES.items()},
        "commercial_checks": [
            "record progress after each stage",
            "record errors with recovery context",
            "record every deliverable in artifacts.json",
        ],
    }


def self_test() -> dict:
    with tempfile.TemporaryDirectory() as tmp:
        task_dir = Path(tmp) / "task"
        result = init_task(task_dir, "self test", ["one", "two"])
        append_line(task_dir / FILES["findings"], "finding", "sample")
        result = add_artifact(task_dir, "out.json")
        return {"passed": all(result["exists"].values()), "summary": result}


def main() -> int:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd")
    p_init = sub.add_parser("init")
    p_init.add_argument("task_dir")
    p_init.add_argument("--title", required=True)
    p_init.add_argument("--stage", action="append", default=[])
    p_note = sub.add_parser("note")
    p_note.add_argument("task_dir")
    p_note.add_argument("--kind", choices=["progress", "findings", "errors"], default="progress")
    p_note.add_argument("message")
    p_art = sub.add_parser("artifact")
    p_art.add_argument("task_dir")
    p_art.add_argument("artifact")
    p_art.add_argument("--kind", default="file")
    p_sum = sub.add_parser("summary")
    p_sum.add_argument("task_dir")
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    if args.self_test:
        data = self_test()
    elif args.cmd == "init":
        data = init_task(Path(args.task_dir), args.title, args.stage or ["execute", "validate", "deliver"])
    elif args.cmd == "note":
        append_line(Path(args.task_dir) / FILES[args.kind], args.kind, args.message)
        data = summary(Path(args.task_dir))
    elif args.cmd == "artifact":
        data = add_artifact(Path(args.task_dir), args.artifact, args.kind)
    elif args.cmd == "summary":
        data = summary(Path(args.task_dir))
    else:
        parser.error("choose a command or --self-test")
    print(json.dumps(data, ensure_ascii=False, indent=2))
    return 0 if data.get("passed", True) else 1


if __name__ == "__main__":
    raise SystemExit(main())

