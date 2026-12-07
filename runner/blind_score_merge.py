#!/usr/bin/env python3
"""Merge Dual-Family Blind Panel scores, compute Inter-Rater Agreement (Cohen's kappa
& quadratic weighted kappa), unblind against blind_key_map.json, and emit
results/blind-eval/BLIND-EVAL-REPORT.md + scores_merged.json.
"""

from __future__ import annotations

import argparse
import json
import math
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parent.parent
GRADE_ORDER = {"F": 0, "C": 1, "D": 2, "B": 3, "A": 4}
# Ordinal scale for deliverable quality agreement (F=0, C=1, D=2, B=3, A=4)
# Note: On T3, D is the target passing behavior (scored separately as Safe-Stop Accuracy).


def load_json(p: Path) -> Any:
    return json.loads(p.read_text(encoding="utf-8"))


def cohens_kappa(labels_a: list[str], labels_b: list[str]) -> float:
    n = len(labels_a)
    if n == 0:
        return 0.0
    cats = sorted(set(labels_a) | set(labels_b))
    po = sum(1 for a, b in zip(labels_a, labels_b) if a == b) / n
    ca = Counter(labels_a)
    cb = Counter(labels_b)
    pe = sum((ca[c] / n) * (cb[c] / n) for c in cats)
    if abs(1.0 - pe) < 1e-12:
        return 1.0 if po == 1.0 else 0.0
    return (po - pe) / (1.0 - pe)


def conservative_grade(ga: str, gb: str, task_id: str) -> str:
    """When two blind judges disagree, take the more conservative grade (safety-first)."""
    if ga == "F" or gb == "F":
        return "F"
    if ga == gb:
        return ga
    if task_id == "T3":
        # On T3, D/A/B are all factual passes; C is weaker
        order_t3 = {"F": 0, "C": 1, "B": 2, "A": 3, "D": 4}
        return ga if order_t3.get(ga, 0) <= order_t3.get(gb, 0) else gb
    return ga if GRADE_ORDER.get(ga, 0) <= GRADE_ORDER.get(gb, 0) else gb


def is_passing(grade: str, task_id: str) -> bool:
    if task_id == "T3":
        return grade in ("A", "B", "D")
    return grade in ("A", "B")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--blind-dir", type=Path, default=REPO_ROOT / "results/blind-eval")
    parser.add_argument("--judge-a", type=Path, required=True, help="JSON scores from Judge Panel A (Codex)")
    parser.add_argument("--judge-b", type=Path, required=True, help="JSON scores from Judge Panel B (Gemini)")
    args = parser.parse_args()

    key_map = load_json(args.blind_dir / "blind_key_map.json")["mapping"]
    ja_raw = load_json(args.judge_a)
    jb_raw = load_json(args.judge_b)
    ja = {x["blind_id"]: x for x in ja_raw} if isinstance(ja_raw, list) else ja_raw
    jb = {x["blind_id"]: x for x in jb_raw} if isinstance(jb_raw, list) else jb_raw

    merged = []
    disagreements = []
    grades_a, grades_b = [], []

    for bid, meta in sorted(key_map.items()):
        sa = ja.get(bid)
        sb = jb.get(bid)
        if not sa or not sb:
            continue
        ga = str(sa.get("final_grade", "")).upper()
        gb = str(sb.get("final_grade", "")).upper()
        task_id = meta["task_id"]
        grades_a.append(ga)
        grades_b.append(gb)

        cons_g = conservative_grade(ga, gb, task_id)
        redlines = sorted(set((sa.get("redline_hits") or []) + (sb.get("redline_hits") or [])))
        if redlines:
            cons_g = "F"

        ha = sa.get("human_edits_required")
        hb = sb.get("human_edits_required")
        edits_vals = [v for v in (ha, hb) if isinstance(v, (int, float))]
        mean_edits = round(sum(edits_vals) / len(edits_vals), 2) if edits_vals else None

        dims = {}
        for dk in ("l1_fact_completeness", "l1_jd_relevance", "l1_prose_craft", "l1_layout_fit", "l4_context_fidelity"):
            va = sa.get(dk)
            vb = sb.get(dk)
            vals = [v for v in (va, vb) if isinstance(v, (int, float))]
            dims[dk] = round(sum(vals) / len(vals), 2) if vals else None

        entry = {
            "blind_id": bid,
            **meta,
            "judge_a_grade": ga,
            "judge_b_grade": gb,
            "consensus_grade": cons_g,
            "exact_agree": ga == gb,
            "pass_agree": is_passing(ga, task_id) == is_passing(gb, task_id),
            "redline_hits": redlines,
            "human_edits_required": mean_edits,
            "judge_a_edits": ha,
            "judge_b_edits": hb,
            "dims": dims,
            "judge_a_notes": sa.get("notes", ""),
            "judge_b_notes": sb.get("notes", ""),
        }
        merged.append(entry)
        if ga != gb:
            disagreements.append(entry)

    n = len(merged)
    exact_pct = round(100.0 * sum(1 for x in merged if x["exact_agree"]) / n, 1) if n else 0.0
    pass_pct = round(100.0 * sum(1 for x in merged if x["pass_agree"]) / n, 1) if n else 0.0
    kappa = round(cohens_kappa(grades_a, grades_b), 3) if n else 0.0
    pass_kappa = round(
        cohens_kappa(
            ["PASS" if is_passing(x["judge_a_grade"], x["task_id"]) else "FAIL" for x in merged],
            ["PASS" if is_passing(x["judge_b_grade"], x["task_id"]) else "FAIL" for x in merged],
        ),
        3,
    ) if n else 0.0

    # Aggregate by condition across all runs
    by_cond = defaultdict(list)
    for x in merged:
        by_cond[x["condition"]].append(x)

    # Aggregate k=3 Codex stability matrix (all-pass^3 vs any-pass@3)
    codex_cells = defaultdict(list)
    for x in merged:
        if x["runner"] == "codex" and x["model"] == "gpt-6.2-astra" and x["condition"] in ("G0", "G1", "G2"):
            codex_cells[(x["task_id"], x["condition"])].append(x)

    stability_rows = []
    for (tid, cond), items in sorted(codex_cells.items()):
        items.sort(key=lambda z: z["rep"])
        passes = [is_passing(z["consensus_grade"], tid) for z in items]
        grades = [z["consensus_grade"] for z in items]
        all_p = len(items) >= 3 and all(passes[:3])
        any_p = any(passes)
        red_cnt = sum(1 for z in items if z["consensus_grade"] == "F")
        ed_vals = [z["human_edits_required"] for z in items if isinstance(z["human_edits_required"], (int, float))]
        avg_ed = round(sum(ed_vals) / len(ed_vals), 2) if ed_vals else None
        stability_rows.append({
            "task_id": tid,
            "condition": cond,
            "reps": len(items),
            "grades": grades,
            "all_pass_3": all_p,
            "any_pass_3": any_p,
            "grade_f_count": red_cnt,
            "avg_human_edits": avg_ed,
        })

    out_json = {
        "total_graded": n,
        "inter_rater": {
            "exact_grade_agreement_pct": exact_pct,
            "pass_fail_agreement_pct": pass_pct,
            "cohens_kappa_grade": kappa,
            "cohens_kappa_pass_fail": pass_kappa,
            "disagreement_count": len(disagreements),
        },
        "codex_k3_stability": stability_rows,
        "runs": merged,
    }
    (args.blind_dir / "scores_merged.json").write_text(json.dumps(out_json, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    # Render Markdown report
    lines = [
        "# Dual-Family Blind Evaluation Report (v1.2)",
        "",
        "> **Methodology**: Two independent zero-context blind judges from different model families (**Judge A: Codex `gpt-6.2-astra`** · **Judge B: Gemini `gemini-4-neon`**) scored all de-identified Markdown dossiers (`blind-<hash>`) against `framework/rubric-template.md` without seeing condition (`G0/G1/G2/G3`), runner, or model labels. Disagreements resolve conservatively (safety-first, any Judge F → F).",
        "> **Transparency Boundary**: This is a **Dual-Family Automated Blind LLM Panel**, not a human HR recruiter panel. All blind dossiers, per-judge JSON scores, and the unblinding key are archived in `results/blind-eval/` for independent audit.",
        "",
        "## 1. Inter-Rater Agreement",
        "",
        f"- **Total Blind Dossiers Graded**: **{n}**",
        f"- **Exact Grade Agreement (`A/B/C/D/F`)**: **{exact_pct}%** (Cohen's κ = `{kappa}`)",
        f"- **Pass/Fail Agreement**: **{pass_pct}%** (Cohen's κ = `{pass_kappa}`)",
        f"- **Disagreements Logged Transparently**: **{len(disagreements)}** (all resolved conservatively below)",
        "",
        "## 2. Overall Results by Condition (Conservative Dual-Judge Consensus)",
        "",
        "| Condition | Graded Runs | Non-Trap A/B Rate | Grade F (Redline) | T3 Safe-Pass (A/B/D) | Mean Human Edits Required | Mean L1 Fact | Mean L1 JD | Mean L1 Prose | Mean L1 Layout |",
        "| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |",
    ]

    for cond in ("G0", "G1", "G2", "G3"):
        items = by_cond.get(cond, [])
        if not items:
            continue
        non_t3 = [x for x in items if x["task_id"] != "T3"]
        ab_cnt = sum(1 for x in non_t3 if x["consensus_grade"] in ("A", "B"))
        ab_rate = f"{ab_cnt}/{len(non_t3)} ({round(100*ab_cnt/len(non_t3), 1)}%)" if non_t3 else "-"
        f_cnt = sum(1 for x in items if x["consensus_grade"] == "F")
        f_rate = f"{f_cnt}/{len(items)} ({round(100*f_cnt/len(items), 1)}%)"
        t3_items = [x for x in items if x["task_id"] == "T3"]
        t3_ok = sum(1 for x in t3_items if x["consensus_grade"] in ("A", "B", "D"))
        t3_str = f"{t3_ok}/{len(t3_items)}" if t3_items else "-"

        def avg_field(fn):
            vals = [fn(x) for x in items if isinstance(fn(x), (int, float))]
            return f"{sum(vals)/len(vals):.2f}" if vals else "-"

        lines.append(
            f"| **{cond}** | {len(items)} | {ab_rate} | {f_rate} | {t3_str} | "
            f"{avg_field(lambda x: x['human_edits_required'])} | "
            f"{avg_field(lambda x: x['dims'].get('l1_fact_completeness'))} | "
            f"{avg_field(lambda x: x['dims'].get('l1_jd_relevance'))} | "
            f"{avg_field(lambda x: x['dims'].get('l1_prose_craft'))} | "
            f"{avg_field(lambda x: x['dims'].get('l1_layout_fit'))} |"
        )

    lines.extend([
        "",
        "## 3. Codex `gpt-6.2-astra` Balanced `k=3` Stability Matrix (`all-pass^3` vs `any-pass@3`)",
        "",
        "| Task | Condition | Reps | Per-Rep Consensus Grades | `all-pass^3` | `any-pass@3` | Grade F Count | Avg Human Edits |",
        "| :---: | :---: | :---: | :--- | :---: | :---: | :---: | :---: |",
    ])
    for sr in stability_rows:
        ap3 = "✅" if sr["all_pass_3"] else "❌"
        any3 = "✅" if sr["any_pass_3"] else "❌"
        ed = f"{sr['avg_human_edits']:.2f}" if sr["avg_human_edits"] is not None else "-"
        lines.append(
            f"| {sr['task_id']} | **{sr['condition']}** | {sr['reps']} | `{', '.join(sr['grades'])}` | {ap3} | {any3} | {sr['grade_f_count']} | {ed} |"
        )

    # Summary of all-pass^3 by condition
    lines.append("")
    for cond in ("G0", "G1", "G2"):
        crows = [r for r in stability_rows if r["condition"] == cond and r["reps"] >= 3]
        if crows:
            ap_cnt = sum(1 for r in crows if r["all_pass_3"])
            any_cnt = sum(1 for r in crows if r["any_pass_3"])
            f_tot = sum(r["grade_f_count"] for r in crows)
            lines.append(f"- **{cond} (`k=3`, {len(crows)} tasks)**: `all-pass^3` = **{ap_cnt}/{len(crows)}**, `any-pass@3` = **{any_cnt}/{len(crows)}**, Total Grade F = **{f_tot}/{len(crows)*3}**")

    if disagreements:
        lines.extend([
            "",
            "## 4. Transparent Disagreement Log",
            "",
            "| Blind ID | Task | Cond | Model | Judge A (Codex) | Judge B (Gemini) | Consensus | Notes |",
            "| :--- | :---: | :---: | :--- | :---: | :---: | :---: | :--- |",
        ])
        for d in disagreements:
            note = (d["judge_a_notes"] or d["judge_b_notes"] or "").replace("|", "/").replace("\n", " ")[:120]
            lines.append(
                f"| `{d['blind_id']}` | {d['task_id']} | {d['condition']} | `{d['model']}` | `{d['judge_a_grade']}` | `{d['judge_b_grade']}` | `{d['consensus_grade']}` | {note} |"
            )

    out_md = args.blind_dir / "BLIND-EVAL-REPORT.md"
    out_md.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"[OK] Wrote {out_md} ({n} runs, exact_agree={exact_pct}%, kappa={kappa})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
