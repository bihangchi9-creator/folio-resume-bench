#!/usr/bin/env python3
"""Parallel isolated batch runner for Wave 2 (T4S silent conflict + k=3 stability).

Each job invokes `runner/bench.py run` with its own isolated temp directory,
isolated SQLite copy, isolated ephemeral port, and isolated CODEX_HOME.
"""

from __future__ import annotations

import argparse
import concurrent.futures
import json
import subprocess
import sys
import time
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent


def run_one(job: tuple[str, str, str, int, str, int]) -> dict:
    task, group, model, rep, batch, timeout = job
    t0 = time.time()
    cmd = [
        sys.executable,
        str(REPO_ROOT / "runner/bench.py"),
        "run",
        "--task", task,
        "--group", group,
        "--runner", "codex",
        "--model", model,
        "--rep", str(rep),
        "--lang", "zh",
        "--batch", batch,
        "--timeout", str(timeout),
    ]
    proc = subprocess.run(cmd, capture_output=True, text=True)
    elapsed = round(time.time() - t0, 2)
    status = "OK" if proc.returncode == 0 else f"RC={proc.returncode}"
    summary = {}
    if proc.stdout.strip():
        try:
            summary = json.loads(proc.stdout)
        except Exception:
            summary = {"raw_tail": proc.stdout[-300:]}
    print(f"[{status}] {batch} {task} {group} r{rep} ({elapsed}s) -> {summary.get('auto_check', {}).get('auto_grade_hint', summary.get('status', ''))}", flush=True)
    if proc.returncode != 0 and proc.stderr.strip():
        print(f"  STDERR: {proc.stderr[-300:]}", flush=True)
    return {"task": task, "group": group, "rep": rep, "rc": proc.returncode, "elapsed": elapsed, "summary": summary}


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--mode", required=True, choices=["t4s", "stability", "all"])
    parser.add_argument("--model", default="gpt-6.2-astra")
    parser.add_argument("--workers", type=int, default=4)
    parser.add_argument("--timeout", type=int, default=300)
    args = parser.parse_args()

    jobs: list[tuple[str, str, str, int, str, int]] = []
    if args.mode in ("t4s", "all"):
        for rep in (1, 2, 3):
            for group in ("G0", "G1", "G2"):
                jobs.append(("T4S", group, args.model, rep, "wave2-t4s-silent", args.timeout))
    if args.mode in ("stability", "all"):
        for rep in (2, 3):
            for task in ("T1", "T2", "T3", "T4", "T5"):
                for group in ("G0", "G1", "G2"):
                    jobs.append((task, group, args.model, rep, "wave2-codex-stability", args.timeout))

    print(f"Launching {len(jobs)} isolated Codex jobs (mode={args.mode}, workers={args.workers})...", flush=True)
    results = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=args.workers) as ex:
        futs = [ex.submit(run_one, j) for j in jobs]
        for f in concurrent.futures.as_completed(futs):
            results.append(f.result())

    ok = sum(1 for r in results if r["rc"] == 0)
    print(f"Finished {len(results)} jobs: {ok} OK, {len(results) - ok} non-zero/timeout.", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
