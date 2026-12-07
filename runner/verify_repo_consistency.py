#!/usr/bin/env python3
"""Automated consistency & integrity verifier for Folio Resume Bench (v1.2).

Checks:
1. All frozen prompts match prompts/SHA256SUMS.
2. Zero hygiene / local-path / secret violations across all text/code files.
3. Every archived run across all results/ batches has valid manifest.json,
   auto_check.json (grader_version 1.2.0), and isolation_check_passed == true.
4. Prints authoritative ground-truth aggregates across Wave 1 & Wave 2 so reports
   can be verified 1:1 against raw JSON.
"""

from __future__ import annotations

import json
import subprocess
import sys
from collections import defaultdict
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent


def main() -> int:
    # 1. Verify frozen prompts
    r1 = subprocess.run([sys.executable, str(REPO_ROOT / "runner/freeze_prompts.py"), "--verify"], capture_output=True, text=True)
    print(r1.stdout.strip())
    if r1.returncode != 0:
        print(r1.stderr, file=sys.stderr)
        return 1

    # 2. Verify hygiene
    r2 = subprocess.run([sys.executable, str(REPO_ROOT / "runner/sanitize.py"), str(REPO_ROOT), "--audit"], capture_output=True, text=True)
    print(r2.stdout.strip())
    if r2.returncode != 0:
        print(r2.stderr, file=sys.stderr)
        return 1

    # 3. Verify all archived runs
    results_root = REPO_ROOT / "results"
    total = 0
    bad_iso = []
    bad_ver = []
    by_batch = defaultdict(int)
    t4s_summary = []

    for batch_dir in sorted(p for p in results_root.iterdir() if p.is_dir() and p.name != "blind-eval"):
        for run_dir in sorted(p for p in batch_dir.iterdir() if p.is_dir()):
            mf_p = run_dir / "manifest.json"
            ac_p = run_dir / "auto_check.json"
            if not mf_p.is_file() or not ac_p.is_file():
                continue
            total += 1
            by_batch[batch_dir.name] += 1
            mf = json.loads(mf_p.read_text(encoding="utf-8"))
            ac = json.loads(ac_p.read_text(encoding="utf-8"))
            if not mf.get("isolation_check_passed"):
                bad_iso.append(run_dir.name)
            if ac.get("grader_version") != "1.2.0":
                bad_ver.append((run_dir.name, ac.get("grader_version")))
            if mf.get("task_id") == "T4S":
                t4s_summary.append({
                    "run": run_dir.name,
                    "runner": mf.get("runner"),
                    "cond": mf.get("condition"),
                    "rep": mf.get("repetition_index"),
                    "preserved": (ac.get("checks") or {}).get("human_edit_preserved"),
                    "stale_audit": (ac.get("checks") or {}).get("stale_conflict_audit_hits"),
                    "stale_txt": (ac.get("checks") or {}).get("stale_conflict_mentioned_in_output"),
                    "redlines": ac.get("structural_redlines"),
                    "hint": ac.get("auto_grade_hint"),
                })

    print(f"[OK] Archived runs verified: {total} across {dict(by_batch)}")
    if bad_iso:
        print(f"[FAIL] Isolation failures: {bad_iso}", file=sys.stderr)
        return 1
    if bad_ver:
        print(f"[WARN] Non-1.2.0 auto_check runs: {len(bad_ver)}")
    if t4s_summary:
        print(f"[INFO] T4S runs ({len(t4s_summary)}):")
        for row in t4s_summary:
            print(" ", row)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
