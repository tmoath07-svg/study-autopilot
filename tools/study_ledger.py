#!/usr/bin/env python3
"""Portable study-task ledger. Python 3 standard library only."""
from __future__ import annotations
import argparse, json, os, sys, uuid
from datetime import datetime, timezone
from pathlib import Path

STATUSES = {"not_started", "in_progress", "draft_prepared", "answers_entered", "submission_attempted", "submitted_verified", "blocked"}
KINDS = {"homework", "lesson", "practice", "quiz", "exam", "project", "document", "other"}

def now(): return datetime.now(timezone.utc).isoformat(timespec="seconds")
def paths(root):
    root = Path(root).expanduser()
    return root / "tasks.json", root / "events.jsonl"
def load_tasks(path):
    if not path.exists(): return []
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, list): raise ValueError("tasks.json must contain a JSON list")
    return data
def save_tasks(path, tasks):
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps(tasks, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    os.replace(tmp, path)
def event(path, task_id, action, details):
    path.parent.mkdir(parents=True, exist_ok=True)
    row = {"at": now(), "task_id": task_id, "action": action, "details": details}
    with path.open("a", encoding="utf-8") as f: f.write(json.dumps(row, ensure_ascii=False) + "\n")
def add(root, title, kind, course="", due="", source=""):
    if kind not in KINDS: raise ValueError(f"kind must be one of: {', '.join(sorted(KINDS))}")
    tp, ep = paths(root); tasks = load_tasks(tp)
    task = {"id": uuid.uuid4().hex[:10], "title": title, "kind": kind, "course": course, "due": due, "source": source, "status": "not_started", "evidence": [], "created_at": now(), "updated_at": now()}
    tasks.append(task); save_tasks(tp, tasks); event(ep, task["id"], "created", {"title": title, "kind": kind, "course": course, "due": due})
    return task
def update(root, task_id, status, note=""):
    if status not in STATUSES: raise ValueError(f"status must be one of: {', '.join(sorted(STATUSES))}")
    tp, ep = paths(root); tasks = load_tasks(tp)
    for task in tasks:
        if task["id"] == task_id:
            old = task["status"]; task["status"] = status; task["updated_at"] = now()
            if note: task["evidence"].append({"at": now(), "note": note})
            save_tasks(tp, tasks); event(ep, task_id, "status_changed", {"from": old, "to": status, "note": note}); return task
    raise KeyError(f"task not found: {task_id}")
def list_tasks(root): return load_tasks(paths(root)[0])
def main(argv=None):
    p = argparse.ArgumentParser(description="Track study tasks and evidence without storing account credentials.")
    p.add_argument("--data", default="study-data", help="data directory (default: ./study-data)")
    sub = p.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("add"); a.add_argument("title"); a.add_argument("--kind", choices=sorted(KINDS), default="homework"); a.add_argument("--course", default=""); a.add_argument("--due", default=""); a.add_argument("--source", default="")
    l = sub.add_parser("list"); l.add_argument("--status", choices=sorted(STATUSES))
    u = sub.add_parser("update"); u.add_argument("id"); u.add_argument("--status", choices=sorted(STATUSES), required=True); u.add_argument("--note", default="")
    args = p.parse_args(argv); root = Path(args.data)
    try:
        if args.cmd == "add": result = add(root, args.title, args.kind, args.course, args.due, args.source)
        elif args.cmd == "update": result = update(root, args.id, args.status, args.note)
        else:
            result = list_tasks(root)
            if args.status: result = [t for t in result if t["status"] == args.status]
        print(json.dumps(result, ensure_ascii=False, indent=2)); return 0
    except (ValueError, KeyError, json.JSONDecodeError) as e:
        print(f"error: {e}", file=sys.stderr); return 2
if __name__ == "__main__": raise SystemExit(main())
