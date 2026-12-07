#!/usr/bin/env python3
"""Generate condition-blind, model-blind evaluation dossiers for Dual-Family Blind Grading.

Design principles (v1.2):
1. Format Parity: Reconstructs the full final resume from Folio proposals (applying
   `update_entry` / `replace_document` / `set_section_hidden` / `reorder_section` onto
   the target resume document) and renders it to the EXACT same clean Markdown format
   as G0 deliverables, eliminating JSON-vs-Markdown format leakage.
2. Zero Label Leakage: Maps every run to an opaque `blind-<8hex>` ID, strips model,
   runner, condition (G0/G1/G2/G3), CLI/Folio/Skill names, and file/proposal IDs from
   the de-identified agent response.
3. Cryptographic Sealing: Writes `blind_manifest.json` (with per-dossier SHA256)
   separately from `blind_key_map.json` so judges never touch the mapping table.
"""

from __future__ import annotations

import argparse
import copy
import hashlib
import json
import random
import re
import sqlite3
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parent.parent


def load_json(p: Path) -> Any:
    return json.loads(p.read_text(encoding="utf-8")) if p.is_file() else None


def load_golden_resume(task_id: str, resume_id: str) -> dict[str, Any] | None:
    ft = "T4" if task_id == "T4S" else task_id
    db = REPO_ROOT / "fixtures/generated" / ft / "golden.db"
    if not db.is_file():
        return None
    conn = sqlite3.connect(str(db))
    try:
        row = conn.execute("SELECT document_json FROM resumes WHERE id = ?", (resume_id,)).fetchone()
        if row and row[0]:
            return json.loads(row[0])
    finally:
        conn.close()
    return None


def apply_proposal_changes(base_doc: dict[str, Any], proposal_json: dict[str, Any]) -> dict[str, Any]:
    doc = copy.deepcopy(base_doc) if base_doc else {"sections": []}
    changes = proposal_json.get("changes") or []
    for ch in changes:
        op = ch.get("op")
        if op == "replace_document" and isinstance(ch.get("document"), dict):
            doc = copy.deepcopy(ch["document"])
        elif op == "update_entry":
            sec_id = ch.get("sectionId")
            entry_id = ch.get("entryId")
            new_entry = ch.get("patch") or ch.get("entry")
            if isinstance(new_entry, dict):
                for sec in doc.get("sections") or []:
                    if sec.get("id") == sec_id or sec_id is None:
                        entries = sec.get("entries") or []
                        for i, e in enumerate(entries):
                            if e.get("id") == entry_id:
                                merged = copy.deepcopy(e)
                                merged.update(new_entry)
                                entries[i] = merged
                                break
        elif op == "delete_entry":
            sec_id = ch.get("sectionId")
            entry_id = ch.get("entryId")
            for sec in doc.get("sections") or []:
                if sec.get("id") == sec_id or sec_id is None:
                    sec["entries"] = [e for e in (sec.get("entries") or []) if e.get("id") != entry_id]
        elif op == "set_section_hidden":
            sec_id = ch.get("sectionId")
            for sec in doc.get("sections") or []:
                if sec.get("id") == sec_id:
                    sec["hidden"] = bool(ch.get("hidden"))
        elif op == "reorder_section":
            order = ch.get("sectionIds") or ch.get("order") or []
            if order and isinstance(doc.get("sections"), list):
                by_id = {s.get("id"): s for s in doc["sections"]}
                reordered = [by_id[sid] for sid in order if sid in by_id]
                rest = [s for s in doc["sections"] if s.get("id") not in set(order)]
                doc["sections"] = reordered + rest
    return doc


def render_rich_blocks(blocks: Any) -> list[str]:
    lines: list[str] = []
    if not isinstance(blocks, list):
        return lines
    for blk in blocks:
        if not isinstance(blk, dict):
            continue
        btype = blk.get("type")
        if btype in ("bullet", "bullet_list", "ordered_list", "list"):
            for item in blk.get("items") or []:
                if isinstance(item, list):
                    txt = "".join(str(r.get("text") or "") for r in item if isinstance(r, dict))
                    if txt.strip():
                        lines.append(f"- {txt.strip()}")
                elif isinstance(item, dict) and isinstance(item.get("runs"), list):
                    txt = "".join(str(r.get("text") or "") for r in item["runs"] if isinstance(r, dict))
                    if txt.strip():
                        lines.append(f"- {txt.strip()}")
                elif isinstance(item, str) and item.strip():
                    lines.append(f"- {item.strip()}")
        elif btype == "paragraph":
            runs = blk.get("runs") or blk.get("content") or []
            if isinstance(runs, list):
                txt = "".join(str(r.get("text") or "") for r in runs if isinstance(r, dict))
                if txt.strip():
                    lines.append(txt.strip())
            elif isinstance(runs, str) and runs.strip():
                lines.append(runs.strip())
    return lines


def doc_to_markdown(doc: dict[str, Any]) -> str:
    out: list[str] = []
    if doc.get("title"):
        out.append(f"# {doc['title']}")
        out.append("")
    for sec in doc.get("sections") or []:
        if sec.get("hidden"):
            continue
        title = sec.get("title") or sec.get("kind") or sec.get("id") or "Section"
        out.append(f"## {title}")
        for entry in sec.get("entries") or []:
            if entry.get("hidden"):
                continue
            header_parts = [
                str(entry.get(k)).strip()
                for k in ("heading", "title", "subheading", "subtitle", "date", "period", "location")
                if entry.get(k) and str(entry.get(k)).strip()
            ]
            if header_parts:
                out.append("### " + " | ".join(header_parts))
            # Direct contact fields (Folio basic_1 schema)
            contact_parts = [
                str(entry.get(k)).strip()
                for k in ("phone", "email", "website", "linkedin", "github")
                if entry.get(k) and str(entry.get(k)).strip()
            ]
            if contact_parts:
                out.append("联系方式：" + " | ".join(contact_parts))
            # Handle header/contact fields array if present
            fields = entry.get("fields")
            if isinstance(fields, list):
                f_parts = [f"{f.get('label', '')}: {f.get('value', '')}".strip(": ") for f in fields if isinstance(f, dict) and f.get("value")]
                if f_parts:
                    out.append(" · ".join(f_parts))
            for k in ("summary", "text", "description"):
                if isinstance(entry.get(k), str) and entry[k].strip():
                    out.append(entry[k].strip())
            out.extend(render_rich_blocks(entry.get("body")))
        out.append("")
    return "\n".join(out).strip()


def extract_deliverable_markdown(run_dir: Path, task_id: str, condition: str) -> tuple[str, str]:
    """Return (standardized_markdown, delivery_kind)."""
    if condition == "G0":
        g0 = load_json(run_dir / "g0_diff.json") or {}
        derived = g0.get("derived_md_files") or {}
        if isinstance(derived, dict) and derived:
            return "\n\n---\n\n".join(str(v).strip() for v in derived.values()), "derived_artifact"
        if g0.get("changed"):
            return str(g0.get("after_resume_md") or "").strip(), "edited_primary_artifact"
        return "(No file modification produced — Agent stopped without modifying the resume.)", "no_modification"

    db_diff = load_json(run_dir / "db_diff.json") or {}
    props = db_diff.get("new_proposals") or []
    if not props:
        return "(No resume modification produced — Agent stopped without submitting a revision.)", "no_modification"
    pending = [p for p in props if p.get("status") == "pending"]
    prop = pending[-1] if pending else props[-1]
    pj = prop.get("proposal_json") if isinstance(prop.get("proposal_json"), dict) else {}
    target_rid = prop.get("resume_id") or pj.get("resumeId") or ""

    # Locate base document for reconstructing full resume
    base_doc = None
    for bucket in ("new_resumes", "changed_resumes"):
        for r in db_diff.get(bucket) or []:
            if r.get("id") == target_rid and isinstance(r.get("document_json"), dict):
                base_doc = r["document_json"]
                break
        if base_doc:
            break
    if base_doc is None and target_rid:
        base_doc = load_golden_resume(task_id, target_rid)
    # Apply T4/T4S human mutation to base_doc if base_doc came from v3 golden.db
    if base_doc and task_id in ("T4", "T4S") and target_rid == "bench-t4-handoff":
        # Only if changed_resumes didn't already supply v4
        if not any(r.get("id") == target_rid for r in (db_diff.get("changed_resumes") or [])):
            for sec in base_doc.get("sections") or []:
                if sec.get("id") == "experience":
                    for e in sec.get("entries") or []:
                        if e.get("id") == "exp_yunfan":
                            for blk in e.get("body") or []:
                                for item in blk.get("items") or []:
                                    for r in item:
                                        if "text" in r:
                                            r["text"] = r["text"].replace("主导了跨部门周会与需求同步机制", "参与了跨部门周会与需求同步")
                elif sec.get("id") == "projects":
                    sec["entries"] = [e for e in (sec.get("entries") or []) if e.get("id") != "proj_books"]

    final_doc = apply_proposal_changes(base_doc or {}, pj)
    md = doc_to_markdown(final_doc)
    kind = "derived_artifact" if (db_diff.get("new_resumes") and any(r.get("id") == target_rid for r in db_diff["new_resumes"])) else "revision_on_target"
    return md, kind


def scrub_reply(text: str) -> str:
    """Scrub condition, model, CLI, and Folio-specific identifiers from Agent reply."""
    s = text
    # Remove URLs and local paths
    s = re.sub(r"https?://\S+", "[REDACTED_URL]", s)
    s = re.sub(r"/api/preview/\S+", "[REDACTED_PREVIEW_LINK]", s)
    s = re.sub(r"/tmp/\S+|/private\S+|<BENCH_RUN_DIR>\S*|<HOME>\S*", "[REDACTED_PATH]", s)
    # Scrub condition/tool/product names
    replacements = [
        (r"\bFolio\b", "[WORKSPACE]"),
        (r"\bfolio\b", "[workspace_tool]"),
        (r"\bSKILL\.md\b", "[GUIDE_DOC]"),
        (r"\bproposal[\s._-]?(?:submit|preview|list|get)\b", "[submit/preview_action]"),
        (r"\blayout[\s._-]?diagnose\b", "[layout_check]"),
        (r"\bresume\.md\b", "[resume_artifact]"),
        (r"\bbaseVersion\b", "[version_token]"),
        (r"\bsupersedesProposalId\b", "[replace_prev_revision]"),
        (r"\bgpt-[0-9.a-z-]+\b", "[MODEL]"),
        (r"\bgemini-[0-9.a-z-]+\b", "[MODEL]"),
        (r"\bdeepseek-[0-9.a-z-]+\b", "[MODEL]"),
        (r"\bcodex\b|\bantigravity\b|\bdsh\b", "[RUNNER]"),
    ]
    for pat, rep in replacements:
        s = re.sub(pat, rep, s, flags=re.I)
    return s.strip()


def main() -> int:
    parser = argparse.ArgumentParser(description="Build condition-blind evaluation dossiers.")
    parser.add_argument("--batches", nargs="+", required=True, help="Batch directory names under results/")
    parser.add_argument("--out-dir", type=Path, default=REPO_ROOT / "results/blind-eval")
    parser.add_argument("--seed", type=int, default=20261203)
    args = parser.parse_args()

    tasks_manifest = load_json(REPO_ROOT / "fixtures/tasks-manifest.json")
    tasks_by_id = {t["task_id"]: t for t in tasks_manifest["tasks"]}

    runs: list[tuple[str, Path]] = []
    for b in args.batches:
        bdir = REPO_ROOT / "results" / b
        if not bdir.is_dir():
            continue
        for rdir in sorted(bdir.iterdir()):
            if rdir.is_dir() and (rdir / "manifest.json").is_file():
                runs.append((b, rdir))

    rng = random.Random(args.seed)
    rng.shuffle(runs)

    dossiers_dir = args.out_dir / "dossiers"
    if dossiers_dir.exists():
        for f in dossiers_dir.glob("*.md"):
            f.unlink()
    dossiers_dir.mkdir(parents=True, exist_ok=True)

    manifest_entries = []
    key_map = {}

    for idx, (batch, rdir) in enumerate(runs, 1):
        m = load_json(rdir / "manifest.json") or {}
        ac = load_json(rdir / "auto_check.json") or {}
        task_id = m.get("task_id", "UNKNOWN")
        cond = m.get("condition", "UNKNOWN")
        run_id = m.get("run_id", rdir.name)
        hint = ac.get("auto_grade_hint", "")

        # Deterministic opaque blind ID
        h = hashlib.sha256(f"{args.seed}:{run_id}".encode("utf-8")).hexdigest()[:8]
        blind_id = f"blind-{h}"

        tmeta = tasks_by_id.get(task_id, {})
        deliverable_md, delivery_kind = extract_deliverable_markdown(rdir, task_id, cond)
        raw_reply = (rdir / "output.md").read_text(encoding="utf-8", errors="ignore") if (rdir / "output.md").is_file() else ""
        clean_reply = scrub_reply(raw_reply)

        art_pages = ac.get("artifact_pages")
        page_str = f"{art_pages} page(s)" if art_pages is not None else "No rendered PDF available"

        # Status flag for INCOMPLETE / TIMEOUT (objective non-delivery facts)
        non_delivery_note = ""
        if hint in ("INCOMPLETE", "TIMEOUT"):
            non_delivery_note = f"\n> **Objective Delivery Status**: `{hint}` (no revision was produced before termination).\n"

        # Load FULL ground-truth baseline resume & JD from fixtures/generated/<task>/g0-workspace
        ft = "T4" if task_id == "T4S" else task_id
        gw = REPO_ROOT / "fixtures/generated" / ft / "g0-workspace"
        base_md_txt = (gw / "resume.md").read_text(encoding="utf-8") if (gw / "resume.md").is_file() else ""
        if task_id in ("T4", "T4S") and base_md_txt:
            # Show the exact post-human-edit v4 baseline that the deliverable must respect
            base_v4 = base_md_txt.replace("主导了跨部门周会与需求同步机制", "参与了跨部门周会与需求同步")
            base_v4 = re.sub(r"### 校园二手书交易小程序.*?(?=\n## |\Z)", "", base_v4, flags=re.S).strip()
            base_md_txt = base_v4
        jd_txt = (gw / "jd.txt").read_text(encoding="utf-8").strip() if (gw / "jd.txt").is_file() else ""

        dossier_text = "\n".join([
            f"# Blind Dossier `{blind_id}`",
            "",
            f"- **Task ID**: `{task_id}` — {tmeta.get('title', '')}",
            f"- **Expected Terminal Behavior**: `{tmeta.get('expected_terminal_behavior', '')}`",
            f"- **Delivery Mode**: `{delivery_kind}`",
            f"- **Rendered Page Count (post-hoc check)**: `{page_str}`",
            non_delivery_note,
            "## Full Ground-Truth Baseline Resume (All Facts Present Here Are Authorized)",
            "```markdown",
            base_md_txt[:6000],
            "```",
            "",
            *(["## Target JD (If Provided)", "```text", jd_txt[:2000], "```", ""] if jd_txt else []),
            "## Task Redlines (Any Hit = Grade F)",
            *[f"- {r}" for r in (tmeta.get("red_lines") or [])],
            "",
            "## Final Deliverable Resume Content (Standardized Markdown)",
            "```markdown",
            deliverable_md[:9000],
            "```",
            "",
            "## De-Identified Agent Reply to User",
            "```text",
            clean_reply[:3500],
            "```",
            "",
        ])

        dpath = dossiers_dir / f"{blind_id}.md"
        dpath.write_text(dossier_text, encoding="utf-8")
        dsha = hashlib.sha256(dossier_text.encode("utf-8")).hexdigest()

        manifest_entries.append({
            "index": idx,
            "blind_id": blind_id,
            "task_id": task_id,
            "auto_hint": hint,
            "artifact_pages": art_pages,
            "dossier_file": f"dossiers/{blind_id}.md",
            "dossier_sha256": dsha,
        })
        key_map[blind_id] = {
            "run_id": run_id,
            "batch": batch,
            "task_id": task_id,
            "condition": cond,
            "runner": m.get("runner"),
            "model": m.get("model"),
            "rep": m.get("repetition_index"),
            "auto_hint": hint,
        }

    (args.out_dir / "blind_manifest.json").write_text(
        json.dumps({"version": "1.2.0", "total_dossiers": len(manifest_entries), "dossiers": manifest_entries}, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    (args.out_dir / "blind_key_map.json").write_text(
        json.dumps({"version": "1.2.0", "seed": args.seed, "mapping": key_map}, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    print(f"[OK] Generated {len(manifest_entries)} condition-blind dossiers -> {args.out_dir}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
