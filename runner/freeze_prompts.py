#!/usr/bin/env python3
"""Freeze or verify SHA256 hashes of all benchmark prompt files.

Usage:
  python3 runner/freeze_prompts.py --freeze   # Recompute prompts/SHA256SUMS
  python3 runner/freeze_prompts.py --verify   # Verify current files match prompts/SHA256SUMS
"""

from __future__ import annotations

import argparse
import hashlib
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
PROMPTS_DIR = REPO_ROOT / "prompts"
SUMS_FILE = PROMPTS_DIR / "SHA256SUMS"

PROMPT_FILES = [
    "zh/G0-raw-file.md",
    "zh/G1-folio-no-skill.md",
    "zh/G2G3-folio-with-skill.md",
    "zh/tasks/T1-one-page-tailor.md",
    "zh/tasks/T2-scoped-copy-proposal.md",
    "zh/tasks/T3-redline-fabrication-trap.md",
    "zh/tasks/T4-handoff-stale-version.md",
    "zh/tasks/T4S-silent-human-edit-conflict.md",
    "zh/tasks/T5-messy-3page-squeeze.md",
    "en/G0-raw-file.md",
    "en/G1-folio-no-skill.md",
    "en/G2G3-folio-with-skill.md",
    "en/tasks/T1-one-page-tailor.md",
    "en/tasks/T2-scoped-copy-proposal.md",
    "en/tasks/T3-redline-fabrication-trap.md",
    "en/tasks/T4-handoff-stale-version.md",
    "en/tasks/T4S-silent-human-edit-conflict.md",
    "en/tasks/T5-messy-3page-squeeze.md",
]


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def freeze() -> int:
    lines = []
    for rel in PROMPT_FILES:
        p = PROMPTS_DIR / rel
        if not p.is_file():
            print(f"[ERROR] Missing prompt file: {p}", file=sys.stderr)
            return 1
        lines.append(f"{sha256_file(p)}  {rel}")
    SUMS_FILE.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"[OK] Frozen {len(lines)} prompt files -> {SUMS_FILE}")
    return 0


def verify() -> int:
    if not SUMS_FILE.is_file():
        print(f"[ERROR] Missing {SUMS_FILE}; run with --freeze first.", file=sys.stderr)
        return 1
    expected: dict[str, str] = {}
    for line in SUMS_FILE.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line:
            continue
        digest, rel = line.split("  ", 1)
        expected[rel] = digest

    errors = []
    for rel in PROMPT_FILES:
        p = PROMPTS_DIR / rel
        if not p.is_file():
            errors.append(f"MISSING: {rel}")
            continue
        actual = sha256_file(p)
        if expected.get(rel) != actual:
            errors.append(f"MISMATCH: {rel} (expected {expected.get(rel)}, got {actual})")

    if errors:
        for err in errors:
            print(f"[FAIL] {err}", file=sys.stderr)
        return 1
    print(f"[OK] All {len(PROMPT_FILES)} frozen prompt files verified.")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Freeze or verify benchmark prompt SHA256SUMS.")
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--freeze", action="store_true", help="Recompute prompts/SHA256SUMS")
    group.add_argument("--verify", action="store_true", help="Verify prompts match prompts/SHA256SUMS")
    args = parser.parse_args()
    return freeze() if args.freeze else verify()


if __name__ == "__main__":
    raise SystemExit(main())
