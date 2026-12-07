#!/usr/bin/env python3
"""Sanitize benchmark run artifacts and check open-source hygiene before publishing.

Replaces local absolute home paths, usernames, and ephemeral tokens with placeholders,
and fails if any internal Lark/enterprise links or un-scrubbed secrets are detected.
"""

from __future__ import annotations

import argparse
import os
import re
import sys
from pathlib import Path

HOME_DIR = str(Path.home())
FORBIDDEN_PATTERNS = [
    (re.compile(r"bytedance\.larkoffice\.com", re.I), "Internal Lark link detected"),
    (re.compile(r"bytetech\.info", re.I), "Internal ByteTech link detected"),
    (re.compile(r"Bearer\s+[A-Za-z0-9._\-]{16,}"), "Possible Bearer token detected"),
    (re.compile(r"sk-[A-Za-z0-9]{20,}"), "Possible API key detected"),
]


def sanitize_text(text: str) -> str:
    text = text.replace(HOME_DIR, "<HOME>")
    text = re.sub(r"/Users/[A-Za-z0-9._-]+", "<HOME>", text)
    text = re.sub(r"/tmp/folio-bench/runs/[A-Za-z0-9._-]+", "<BENCH_RUN_DIR>", text)
    text = re.sub(r"(Bearer\s+)[A-Za-z0-9._\-]{12,}", r"\1<REDACTED_TOKEN>", text)
    return text


def scan_file(path: Path) -> list[str]:
    try:
        content = path.read_text(encoding="utf-8", errors="ignore")
    except Exception as exc:
        return [f"{path}: unable to read ({exc})"]
    issues = []
    for pat, msg in FORBIDDEN_PATTERNS:
        if pat.search(content):
            issues.append(f"{path}: {msg}")
    if HOME_DIR in content:
        issues.append(f"{path}: raw local home path detected")
    return issues


def main() -> int:
    parser = argparse.ArgumentParser(description="Sanitize or audit benchmark artifacts for open-source release.")
    parser.add_argument("target", type=Path, help="File or directory to process")
    parser.add_argument("--in-place", action="store_true", help="Rewrite text files in place with sanitized paths")
    parser.add_argument("--audit", action="store_true", help="Exit non-zero if any forbidden pattern or home path remains")
    args = parser.parse_args()

    paths = [args.target] if args.target.is_file() else [
        p for p in args.target.rglob("*")
        if p.is_file()
        and ".git" not in p.parts
        and p.suffix in {".md", ".json", ".jsonl", ".txt", ".yaml", ".yml", ".log", ".py", ".mjs"}
    ]

    if args.in_place:
        for p in paths:
            raw = p.read_text(encoding="utf-8", errors="ignore")
            cleaned = sanitize_text(raw)
            if cleaned != raw:
                p.write_text(cleaned, encoding="utf-8")
        print(f"[OK] Sanitized {len(paths)} file(s).")

    if args.audit or not args.in_place:
        all_issues: list[str] = []
        for p in paths:
            all_issues.extend(scan_file(p))
        if all_issues:
            for issue in all_issues:
                print(f"[AUDIT FAIL] {issue}", file=sys.stderr)
            return 1
        print(f"[OK] Hygiene audit passed across {len(paths)} file(s).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
