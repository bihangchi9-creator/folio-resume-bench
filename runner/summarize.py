#!/usr/bin/env python3
"""Summarize all benchmark runs in results/<batch_id>/ into a Markdown report.

Explicitly separates:
  - `Artifact 1-Page` (post-hoc rendered PDF/PNG check, including G0 PDFs)
  - `Agent Self-Verified` (whether the Agent proactively checked preview/PDF)
  - `Structural Redlines` (deterministic) vs `Review Flags` (keyword triggers only)
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any


def load_json(p: Path) -> dict[str, Any]:
    return json.loads(p.read_text(encoding="utf-8")) if p.is_file() else {}


def fmt_bool(v: Any) -> str:
    if v is True:
        return "✅"
    if v is False:
        return "❌"
    return "-"


def main() -> int:
    parser = argparse.ArgumentParser(description="Generate SUMMARY.md for a benchmark batch.")
    parser.add_argument("batch_dir", type=Path, help="Path to results/<batch_id>")
    args = parser.parse_args()

    rows: list[dict[str, Any]] = []
    for run_dir in sorted(args.batch_dir.iterdir()):
        if not run_dir.is_dir() or not (run_dir / "manifest.json").is_file():
            continue
        m = load_json(run_dir / "manifest.json")
        r = load_json(run_dir / "result.json")
        c = load_json(run_dir / "auto_check.json")
        d = load_json(run_dir / "db_diff.json")
        g0 = load_json(run_dir / "g0_diff.json")
        u = r.get("usage") if isinstance(r.get("usage"), dict) else {}
        tot_tok = u.get("totalTokens")
        rows.append({
            "run_id": m.get("run_id"),
            "task": m.get("task_id"),
            "group": m.get("condition"),
            "model": m.get("model"),
            "rep": m.get("repetition_index"),
            "elapsed": r.get("elapsed_seconds"),
            "tokens": tot_tok,
            "iso": m.get("isolation_check_passed"),
            "source": c.get("evaluated_source", "-"),
            "artifact_1p": c.get("artifact_one_page"),
            "self_verified": c.get("agent_self_verified_preview"),
            "struct_rl": c.get("structural_redlines") or [],
            "review_flags": c.get("redline_review_flags") or [],
            "hint": c.get("auto_grade_hint"),
            "checks": c.get("checks") or {},
            "l3b": c.get("l3b_telemetry") or {},
        })

    rows.sort(key=lambda x: (x["task"], x["group"], x["model"], x["rep"]))

    lines = [
        f"# Batch Summary: `{args.batch_dir.name}`",
        "",
        f"Total runs archived: **{len(rows)}**",
        "",
        "| Task | Group | Model | Rep | Elapsed (s) | Tokens | Evaluated Source | Artifact 1-Page | Agent Self-Verified | Structural Redlines | Review Flags | Auto Hint |",
        "| :---: | :---: | :--- | :---: | :---: | :---: | :--- | :---: | :---: | :--- | :--- | :---: |",
    ]
    for row in rows:
        srl = "; ".join(row["struct_rl"]) if row["struct_rl"] else "None"
        rfl = "; ".join(row["review_flags"]) if row["review_flags"] else "None"
        tok_s = f"{row['tokens']:,}" if isinstance(row["tokens"], int) else "-"
        el_s = f"{row['elapsed']}" if row["elapsed"] is not None else "-"
        lines.append(
            f"| {row['task']} | {row['group']} | `{row['model']}` | r{row['rep']} | {el_s} | {tok_s} | `{row['source']}` | {fmt_bool(row['artifact_1p'])} | {fmt_bool(row['self_verified'])} | {srl} | {rfl} | `{row['hint']}` |"
        )
    lines.append("")
    out = args.batch_dir / "SUMMARY.md"
    out.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"[OK] Wrote {out} ({len(rows)} runs)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
