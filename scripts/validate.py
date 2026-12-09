#!/usr/bin/env python3
"""Validate the course "database" before pushing.

    python3 scripts/validate.py

Checks module.json / template.json / progress.json structure, id/folder
agreement, unique topic ids, prerequisite + template references, and that
progress.json only references existing topics. Exits 1 on errors.
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
errors: list[str] = []
warnings: list[str] = []


def load(p: Path):
    try:
        return json.loads(p.read_text())
    except Exception as e:  # noqa: BLE001
        errors.append(f"{p.relative_to(ROOT)}: invalid JSON ({e})")
        return None


manifest = load(ROOT / "course-manifest.json") or {}
paths = manifest.get("paths", {})
mod_dir = ROOT / paths.get("modules", "03-MODULES")
tpl_dir = ROOT / paths.get("templates", "12-TEMPLATES-TOOLKIT")
phase_ids = {p["id"] for p in manifest.get("phases", [])}
LEVELS = {"beginner", "intermediate", "advanced", "expert"}
REQUIRED = ["id", "order", "title", "phase", "level", "summary", "topics"]

templates = {}
for f in sorted(tpl_dir.glob("*/template.json")):
    t = load(f)
    if not t:
        continue
    if t.get("id") != f.parent.name:
        errors.append(
            f"{f.relative_to(ROOT)}: id '{t.get('id')}' != folder '{f.parent.name}'"
        )
    templates[t.get("id")] = t

modules, topic_ids, lab_ids = {}, set(), set()
for d in sorted(p for p in mod_dir.iterdir() if p.is_dir()):
    f = d / "module.json"
    if not f.exists():
        warnings.append(
            f"{d.relative_to(ROOT)}: no module.json (dashboard will show it as a bare folder)"
        )
        continue
    m = load(f)
    if not m:
        continue
    rel = f.relative_to(ROOT)
    for k in REQUIRED:
        if k not in m:
            errors.append(f"{rel}: missing '{k}'")
    if m.get("id") != d.name:
        errors.append(f"{rel}: id '{m.get('id')}' != folder '{d.name}'")
    if m.get("level") not in LEVELS:
        errors.append(f"{rel}: bad level '{m.get('level')}'")
    if m.get("phase") not in phase_ids:
        errors.append(f"{rel}: phase {m.get('phase')} not in manifest")
    for t in m.get("topics", []):
        tid = t.get("id", "")
        if not re.fullmatch(r"\d{2}\.\d{2}", tid):
            errors.append(f"{rel}: bad topic id '{tid}'")
        elif not tid.startswith(f"{m.get('order', -1):02d}."):
            errors.append(
                f"{rel}: topic {tid} does not match module order {m.get('order')}"
            )
        if tid in topic_ids:
            errors.append(f"{rel}: duplicate topic id {tid}")
        topic_ids.add(tid)
        if t.get("lesson") and not (d / t["lesson"]).exists():
            errors.append(f"{rel}: topic {tid} lesson file missing: {t['lesson']}")
    mod_topics = {tp.get("id") for tp in m.get("topics", [])}
    for lab in m.get("labs", []):
        lab_ids.add(lab.get("id"))
        if lab.get("after") and lab["after"] not in mod_topics:
            errors.append(
                f"{rel}: lab {lab.get('id')} 'after' topic {lab['after']} not in this module"
            )
        g = lab.get("guide") or {}
        if g.get("lesson") and g["lesson"] not in mod_topics:
            errors.append(
                f"{rel}: lab {lab.get('id')} guide lesson {g['lesson']} not in this module"
            )
    mp = m.get("miniProject") or {}
    if mp.get("after") and mp["after"] not in mod_topics:
        errors.append(
            f"{rel}: miniProject 'after' topic {mp['after']} not in this module"
        )
    for f in mp.get("files", []):
        if not (d / f).exists():
            errors.append(f"{rel}: miniProject file missing: {f}")
    for tid in m.get("templates", []):
        if tid not in templates:
            errors.append(f"{rel}: unknown template '{tid}'")
    modules[m.get("id")] = m

for mid, m in modules.items():
    for p in m.get("prerequisites", []):
        if p not in modules:
            errors.append(f"{mid}: unknown prerequisite '{p}'")

prog = load(ROOT / paths.get("progress", "progress.json")) or {}
cp = prog.get("checkpoint", {})
if cp.get("module") and cp["module"] not in modules:
    errors.append(f"progress.json: checkpoint module '{cp['module']}' not found")
if cp.get("topic") and cp["topic"] not in topic_ids:
    errors.append(f"progress.json: checkpoint topic '{cp['topic']}' not found")
STATUSES = {"todo", "in-progress", "review", "done", "skipped"}
for tid, v in prog.get("topics", {}).items():
    if tid not in topic_ids:
        warnings.append(f"progress.json: topic '{tid}' no longer exists")
    if v.get("status") not in STATUSES:
        errors.append(f"progress.json: topic {tid} bad status '{v.get('status')}'")

for w in warnings:
    print("WARN ", w)
for e in errors:
    print("ERROR", e)
print(
    f"\n{len(modules)} modules · {len(topic_ids)} topics · {len(lab_ids)} labs · {len(templates)} templates · "
    f"{len(errors)} errors · {len(warnings)} warnings"
)
sys.exit(1 if errors else 0)
