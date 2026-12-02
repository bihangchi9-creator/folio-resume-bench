#!/usr/bin/env python3
"""Run Codex Wave 1 (T1–T4 x G0/G1/G2 [gpt-6.2-astra] + G3 [gpt-6-luna]) with bounded concurrency."""

from __future__ import annotations

import argparse
import concurrent.futures
import subprocess
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent

MATRIX = [
    ("G0", "gpt-6.2-astra"),
    ("G1", "gpt-6.2-astra"),
    ("G2", "gpt-6.2-astra"),
    ("G3", "gpt-6-luna"),
]
TASKS = ["T1", "T2", "T3", "T4"]


def run_one(job: tuple[str, str, str, int, str]) -> tuple[str, int, str]:
    task, group, model, rep, batch = job
    label = f"{task}/{group}/{model}/r{rep}"
    cmd = [
        sys.executable,
        str(REPO_ROOT / "runner/bench.py"),
        "run",
        "--task", task,
        "--group", group,
        "--runner", "codex",
        "--model", model,
        "--rep", str(rep),
        "--batch", batch,
    ]
    res = subprocess.run(cmd, capture_output=True, text=True)
    tail = (res.stdout.strip() or res.stderr.strip())[-300:]
    print(f"[{'OK' if res.returncode == 0 else 'FAIL'}] {label} (exit={res.returncode})", flush=True)
    return (label, res.returncode, tail)


def main() -> int:
    parser = argparse.ArgumentParser(description="Batch runner for Codex Wave 1")
    parser.add_argument("--batch", default="pilot-codex-r1")
    parser.add_argument("--reps", type=int, default=1)
    parser.add_argument("--workers", type=int, default=2)
    args = parser.parse_args()

    jobs = [
        (task, group, model, rep, args.batch)
        for rep in range(1, args.reps + 1)
        for task in TASKS
        for (group, model) in MATRIX
    ]
    print(f"[START] Running {len(jobs)} isolated Codex jobs (workers={args.workers}, batch={args.batch})", flush=True)

    failures = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=args.workers) as ex:
        for label, rc, tail in ex.map(run_one, jobs):
            if rc != 0:
                failures.append((label, rc, tail))

    subprocess.run(
        [sys.executable, str(REPO_ROOT / "runner/summarize.py"), str(REPO_ROOT / "results" / args.batch)],
        check=False,
    )
    if failures:
        print(f"[DONE WITH FAILURES] {len(failures)} failed:", flush=True)
        for label, rc, tail in failures:
            print(f"  - {label} (exit={rc}): {tail}", flush=True)
        return 1
    print(f"[DONE] All {len(jobs)} jobs succeeded cleanly!", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
