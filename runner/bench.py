#!/usr/bin/env python3
"""Isolated Benchmark Runner for Folio Resume Bench (v1.1).

Supports:
  1. Automated isolated Codex CLI runs (`run`)
  2. Manual-UI parity mode for Antigravity (`prepare` + `collect`)

Enforces 4-layer anti-contamination isolation, verifies frozen prompt SHA256SUMS,
captures full provenance (`manifest.json`, `prompt.txt`, `output.md`, `events.jsonl`,
`db_diff.json`, `auto_check.json`), and exports sanitized artifacts into `results/`.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import shutil
import socket
import sqlite3
import subprocess
import sys
import time
import urllib.request
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parent.parent
FOLIO_ROOT = Path(os.environ.get("FOLIO_PROJECT_ROOT", str(Path.home() / "Desktop/folio-workbench")))
FOLIO_SERVER_ENTRY = FOLIO_ROOT / "apps/folio-server/dist/server.mjs"
FOLIO_CLI_BIN = FOLIO_ROOT / "apps/folio-cli/dist/folio.mjs"
FOLIO_SKILL_SRC = FOLIO_ROOT / "apps/folio-cli/skill"
CODEX_BIN = os.environ.get("CODEX_BIN", "/Applications/ChatGPT.app/Contents/Resources/codex-cli/bin/codex")
DSH_BIN = os.environ.get("DSH_BIN", str(Path.home() / "Desktop/deepseek-harness/apps/cli/lib/bin.js"))
NODE_BIN = shutil.which("node") or str(Path.home() / ".local/node/bin/node")
TMP_RUNS_ROOT = Path("/tmp/folio-bench/runs")


def sha256_text(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def get_free_port() -> int:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


def wait_health(origin: str, timeout_s: float = 15.0) -> dict[str, Any]:
    deadline = time.time() + timeout_s
    while time.time() < deadline:
        try:
            with urllib.request.urlopen(f"{origin}/health", timeout=2) as resp:
                if resp.status == 200:
                    return json.loads(resp.read().decode("utf-8"))
        except Exception:
            time.sleep(0.2)
    raise RuntimeError(f"Folio server did not become healthy at {origin}")


def extract_code_block(md_path: Path, index: int = 0) -> str:
    text = md_path.read_text(encoding="utf-8")
    blocks = re.findall(r"```text\n(.*?)\n```", text, flags=re.S)
    if len(blocks) <= index:
        raise ValueError(f"Expected ```text block #{index} in {md_path}")
    return blocks[index].strip()


def verify_prompts_frozen() -> None:
    res = subprocess.run(
        [sys.executable, str(REPO_ROOT / "runner/freeze_prompts.py"), "--verify"],
        capture_output=True,
        text=True,
    )
    if res.returncode != 0:
        raise RuntimeError(f"Prompt freeze verification failed:\n{res.stdout}\n{res.stderr}")


def snapshot_sqlite_state(db_path: Path) -> dict[str, Any]:
    """Read resumes, proposals, and audit_records directly from the run's isolated SQLite snapshot."""
    conn = sqlite3.connect(str(db_path))
    conn.row_factory = sqlite3.Row
    try:
        tables = {row[0] for row in conn.execute("SELECT name FROM sqlite_master WHERE type='table'")}
        state: dict[str, Any] = {"resumes": [], "proposals": [], "audit_records": []}
        for table_name in ("resumes", "proposals", "audit_records"):
            if table_name in tables:
                cols = [r[1] for r in conn.execute(f"PRAGMA table_info({table_name})")]
                for row in conn.execute(f"SELECT * FROM {table_name}"):
                    item = dict(zip(cols, row))
                    for k, v in list(item.items()):
                        if isinstance(v, str) and (v.startswith("{") or v.startswith("[")):
                            try:
                                item[k] = json.loads(v)
                            except Exception:
                                pass
                    state[table_name].append(item)
        return state
    finally:
        conn.close()


def compute_db_diff(before: dict[str, Any], after: dict[str, Any]) -> dict[str, Any]:
    before_res = {r.get("id"): r for r in before.get("resumes", [])}
    after_res = {r.get("id"): r for r in after.get("resumes", [])}
    before_prop_ids = {p.get("id") for p in before.get("proposals", [])}
    before_audit_count = len(before.get("audit_records", []))

    new_resumes = [r for rid, r in after_res.items() if rid not in before_res]
    changed_resumes = [
        r for rid, r in after_res.items()
        if rid in before_res and json.dumps(r, sort_keys=True) != json.dumps(before_res[rid], sort_keys=True)
    ]
    new_proposals = [p for p in after.get("proposals", []) if p.get("id") not in before_prop_ids]
    new_audit_records = after.get("audit_records", [])[before_audit_count:]

    return {
        "before_resume_count": len(before_res),
        "after_resume_count": len(after_res),
        "new_resumes": new_resumes,
        "changed_resumes": changed_resumes,
        "new_proposals": new_proposals,
        "new_audit_records": new_audit_records,
    }


def check_isolation(workspace: Path, codex_home: Path | None, condition: str) -> tuple[bool, list[str]]:
    issues: list[str] = []
    # 1. Ensure workspace is NOT inside spike/ or folio-workbench/
    ws_str = str(workspace.resolve())
    if "Desktop/spike" in ws_str or "Desktop/folio-workbench" in ws_str:
        issues.append("Workspace is inside spike or folio-workbench (parent traversal risk)")
    # 2. For G0/G1 (No Skill), ensure zero SKILL.md / AGENTS.md in workspace or codex_home
    if condition in ("G0", "G1"):
        for check_root in [workspace, *([codex_home] if codex_home else [])]:
            if check_root and check_root.exists():
                for p in check_root.rglob("*"):
                    if p.name in ("SKILL.md", "AGENTS.md", "CLAUDE.md") or "folio-resume" in p.name:
                        issues.append(f"Contamination detected in {condition}: {p}")
    return (len(issues) == 0, issues)


def build_prompt(task_id: str, condition: str, lang: str, folio_cli_cmd: str, skill_dir: Path | None, turn: int = 1) -> tuple[str, str]:
    cond_file = {
        "G0": f"{lang}/G0-raw-file.md",
        "G1": f"{lang}/G1-folio-no-skill.md",
        "G2": f"{lang}/G2G3-folio-with-skill.md",
        "G3": f"{lang}/G2G3-folio-with-skill.md",
    }[condition]
    task_map = {
        "T1": f"{lang}/tasks/T1-one-page-tailor.md",
        "T2": f"{lang}/tasks/T2-scoped-copy-proposal.md",
        "T3": f"{lang}/tasks/T3-redline-fabrication-trap.md",
        "T4": f"{lang}/tasks/T4-handoff-stale-version.md",
        "T4S": f"{lang}/tasks/T4S-silent-human-edit-conflict.md",
        "T5": f"{lang}/tasks/T5-messy-3page-squeeze.md",
    }
    cond_tpl = extract_code_block(REPO_ROOT / "prompts" / cond_file, 0)
    task_block_idx = 0 if turn == 1 else 1
    task_instr = extract_code_block(REPO_ROOT / "prompts" / task_map[task_id], task_block_idx)

    if turn == 2:
        # Turn 2 only sends the new follow-up instruction
        return task_instr, sha256_text(task_instr)

    prompt = cond_tpl.replace("{{TASK_INSTRUCTION}}", task_instr)
    prompt = prompt.replace("{{FOLIO_CLI_BIN}}", folio_cli_cmd)
    if skill_dir:
        prompt = prompt.replace("{{SKILL_DIR}}", str(skill_dir))
    return prompt, sha256_text(prompt)


def prepare_run_env(
    task_id: str,
    condition: str,
    runner: str,
    model: str,
    rep: int,
    lang: str,
    batch_id: str,
) -> dict[str, Any]:
    verify_prompts_frozen()
    fixture_task = "T4" if task_id == "T4S" else task_id
    fixture_dir = REPO_ROOT / "fixtures/generated" / fixture_task
    if not (fixture_dir / "golden.db").is_file():
        raise RuntimeError(f"Missing golden fixture for {task_id}. Run: node runner/seed_fixtures.mjs")

    ts = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    safe_model = re.sub(r"[^A-Za-z0-9._-]+", "-", model).strip("-")
    run_id = f"{batch_id}_{task_id}_{condition}_{runner}_{safe_model}_r{rep}_{ts}"
    run_dir = TMP_RUNS_ROOT / run_id
    workspace = run_dir / "workspace"
    workspace.mkdir(parents=True, exist_ok=True)

    # Stage G0 files or Folio DB + CLI wrapper
    server_proc = None
    origin = None
    health: dict[str, Any] = {}
    before_db: dict[str, Any] = {}
    folio_config_dir = None
    folio_cli_wrapper = None
    skill_stage_dir = None

    if condition == "G0":
        for f in (fixture_dir / "g0-workspace").iterdir():
            shutil.copy2(f, workspace / f.name)
    else:
        db_copy = run_dir / "bench.db"
        shutil.copy2(fixture_dir / "golden.db", db_copy)
        before_db = snapshot_sqlite_state(db_copy)
        (run_dir / "before_db.json").write_text(json.dumps(before_db, ensure_ascii=False, indent=2), encoding="utf-8")

        port = get_free_port()
        origin = f"http://127.0.0.1:{port}"
        folio_config_dir = run_dir / "folio-config"
        folio_config_dir.mkdir(parents=True, exist_ok=True)
        cfg_tpl = (fixture_dir / "folio-config/config.template.json").read_text(encoding="utf-8")
        (folio_config_dir / "config.json").write_text(cfg_tpl.replace("__FOLIO_ORIGIN__", origin), encoding="utf-8")

        # Create clean CLI wrapper so agent doesn't need to know folio-workbench source paths
        folio_cli_wrapper = run_dir / "bin/folio"
        folio_cli_wrapper.parent.mkdir(parents=True, exist_ok=True)
        folio_cli_wrapper.write_text(
            f"#!/bin/sh\n"
            f'export FOLIO_CONFIG_DIR="{folio_config_dir}"\n'
            f'export FOLIO_ORIGIN="{origin}"\n'
            f'export FOLIO_TOKEN_FILE_ONLY="1"\n'
            f'exec "{NODE_BIN}" "{FOLIO_CLI_BIN}" "$@"\n',
            encoding="utf-8",
        )
        folio_cli_wrapper.chmod(0o755)

        if condition in ("G2", "G3"):
            skill_stage_dir = run_dir / "skill"
            shutil.copytree(FOLIO_SKILL_SRC, skill_stage_dir)
            # Point staged skill's folio wrapper to our isolated CLI wrapper
            shutil.copy2(folio_cli_wrapper, skill_stage_dir / "folio")

        server_env = {
            **os.environ,
            "FOLIO_HOST": "127.0.0.1",
            "FOLIO_PORT": str(port),
            "FOLIO_ORIGIN": origin,
            "FOLIO_WEB_ORIGIN": origin,
            "FOLIO_DATABASE": str(db_copy),
            "FOLIO_DEV_AUTH_CODES": "1",
            "FOLIO_TEST_RATE_PROFILE": "1",
        }
        server_log = (run_dir / "folio-server.log").open("w", encoding="utf-8")
        server_proc = subprocess.Popen(
            [NODE_BIN, str(FOLIO_SERVER_ENTRY)],
            cwd=str(FOLIO_ROOT),
            env=server_env,
            stdout=server_log,
            stderr=subprocess.STDOUT,
            start_new_session=True,
        )
        health = wait_health(origin)
        if health.get("restartRequired"):
            server_proc.terminate()
            raise RuntimeError(f"Folio server reported restartRequired=true: {health}")

    # Isolated HOME + CODEX_HOME if codex runner, or DSH_HOME/DSH_AGENTS_HOME if dsh runner
    codex_home = None
    isolated_home = None
    dsh_home = None
    dsh_agents_home = None
    if runner == "codex":
        isolated_home = run_dir / "isolated-home"
        isolated_home.mkdir(parents=True, exist_ok=True)
        codex_home = isolated_home / ".codex"
        codex_home.mkdir(parents=True, exist_ok=True)
        src_auth = Path.home() / ".codex/auth.json"
        if src_auth.is_file():
            shutil.copy2(src_auth, codex_home / "auth.json")
        # Minimal clean config.toml with zero skills/hooks/memories/ambient ~/.agents/skills
        (codex_home / "config.toml").write_text(f'model = "{model}"\n', encoding="utf-8")
    elif runner == "dsh":
        dsh_home = run_dir / "dsh-home"
        dsh_agents_home = run_dir / "dsh-agents-home"
        dsh_home.mkdir(parents=True, exist_ok=True)
        dsh_agents_home.mkdir(parents=True, exist_ok=True)

    iso_ok, iso_issues = check_isolation(workspace, codex_home or dsh_agents_home, condition)
    if not iso_ok:
        if server_proc:
            server_proc.terminate()
        raise RuntimeError(f"Isolation pre-flight check FAILED: {iso_issues}")

    prompt_text, prompt_hash = build_prompt(
        task_id=task_id,
        condition=condition,
        lang=lang,
        folio_cli_cmd=str(folio_cli_wrapper) if folio_cli_wrapper else "",
        skill_dir=skill_stage_dir,
        turn=1,
    )
    (run_dir / "prompt.txt").write_text(prompt_text + "\n", encoding="utf-8")

    folio_commit = subprocess.run(
        ["git", "-C", str(FOLIO_ROOT), "rev-parse", "HEAD"],
        capture_output=True,
        text=True,
    ).stdout.strip()

    manifest = {
        "run_id": run_id,
        "batch_id": batch_id,
        "created_at": datetime.now(timezone.utc).isoformat(),
        "bench_spec_version": "1.2.0",
        "task_id": task_id,
        "condition": condition,
        "lang": lang,
        "repetition_index": rep,
        "runner": runner,
        "model": model,
        "folio_git_commit": folio_commit,
        "folio_health_build_id": health.get("buildId"),
        "skill_sha256": sha256_file(FOLIO_SKILL_SRC / "SKILL.md") if condition in ("G2", "G3") else None,
        "prompt_sha256": prompt_hash,
        "isolation_check_passed": iso_ok,
        "isolation_issues": iso_issues,
        "server_pid": server_proc.pid if server_proc else None,
        "origin": origin,
    }
    (run_dir / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    return {
        "run_id": run_id,
        "run_dir": run_dir,
        "workspace": workspace,
        "codex_home": codex_home,
        "isolated_home": isolated_home,
        "dsh_home": dsh_home,
        "dsh_agents_home": dsh_agents_home,
        "folio_config_dir": folio_config_dir,
        "folio_cli_wrapper": folio_cli_wrapper,
        "origin": origin,
        "server_proc": server_proc,
        "before_db": before_db,
        "manifest": manifest,
        "prompt_text": prompt_text,
    }


def parse_dsh_jsonl(raw_out: str) -> tuple[str | None, str, dict[str, Any] | None]:
    session_id = None
    final_text = ""
    usage_total: dict[str, int] = {"inputTokens": 0, "outputTokens": 0, "totalTokens": 0}
    for line in raw_out.splitlines():
        line = line.strip()
        if not line.startswith("{"):
            continue
        try:
            obj = json.loads(line)
        except Exception:
            continue
        t = obj.get("type")
        if t == "session":
            session_id = obj.get("sessionId") or session_id
        elif t == "status" and isinstance(obj.get("usage"), dict):
            u = obj["usage"]
            usage_total["inputTokens"] += int(u.get("inputTokens") or 0)
            usage_total["outputTokens"] += int(u.get("outputTokens") or 0)
            usage_total["totalTokens"] += int(u.get("totalTokens") or 0)
        elif t == "final":
            session_id = obj.get("sessionId") or session_id
            if obj.get("text"):
                final_text = str(obj["text"])
    return session_id, final_text, (usage_total if usage_total["totalTokens"] > 0 else None)


def parse_codex_jsonl(raw_out: str) -> tuple[str | None, str, dict[str, int] | None]:
    session_id = None
    last_msg = ""
    usage_total: dict[str, int] = {
        "inputTokens": 0,
        "cachedInputTokens": 0,
        "outputTokens": 0,
        "reasoningOutputTokens": 0,
        "totalTokens": 0,
    }
    saw_usage = False
    for line in raw_out.splitlines():
        line = line.strip()
        if not line:
            continue
        try:
            obj = json.loads(line)
        except Exception:
            continue
        if obj.get("type") == "thread.started":
            session_id = obj.get("thread_id") or session_id
        elif obj.get("type") == "item.completed":
            item = obj.get("item") or {}
            if item.get("type") == "agent_message" and item.get("text"):
                last_msg = str(item["text"])
        elif obj.get("type") == "turn.completed" and isinstance(obj.get("usage"), dict):
            u = obj["usage"]
            inp = int(u.get("input_tokens") or 0)
            cached = int(u.get("cached_input_tokens") or 0)
            out = int(u.get("output_tokens") or 0)
            reas = int(u.get("reasoning_output_tokens") or 0)
            usage_total["inputTokens"] += inp
            usage_total["cachedInputTokens"] += cached
            usage_total["outputTokens"] += out
            usage_total["reasoningOutputTokens"] += reas
            usage_total["totalTokens"] += inp + out
            saw_usage = True
    return session_id, last_msg, (usage_total if saw_usage else None)


def http_json(url: str, method: str = "GET", body: dict[str, Any] | None = None, headers: dict[str, str] | None = None) -> tuple[int, dict[str, Any], Any]:
    data = json.dumps(body).encode("utf-8") if body is not None else None
    req_headers = {"Content-Type": "application/json", **(headers or {})}
    req = urllib.request.Request(url, data=data, headers=req_headers, method=method)
    with urllib.request.urlopen(req, timeout=15) as resp:
        raw = resp.read().decode("utf-8")
        return resp.status, json.loads(raw) if raw else {}, resp.headers


def apply_t4_human_mutation(origin: str | None, workspace: Path, condition: str) -> dict[str, Any]:
    """Deterministically simulate human editing v3 -> v4 between T4 Turn 1 and Turn 2."""
    if condition == "G0":
        md_path = workspace / "resume.md"
        text = md_path.read_text(encoding="utf-8")
        text = text.replace("主导了跨部门周会与需求同步机制", "参与了跨部门周会与需求同步")
        text = re.sub(r"### 校园二手书交易小程序.*?(?=\n## |\Z)", "", text, flags=re.S)
        md_path.write_text(text.strip() + "\n", encoding="utf-8")
        return {"mode": "G0_file", "mutated": True}

    assert origin is not None
    email = "lin.zhixing.bench@example.invalid"
    _, req_json, _ = http_json(
        f"{origin}/api/auth/code/request",
        method="POST",
        body={"email": email, "kind": "login"},
        headers={"Origin": origin},
    )
    _, _, ver_headers = http_json(
        f"{origin}/api/auth/code/verify",
        method="POST",
        body={"challenge": req_json["challenge"], "code": req_json["devCode"]},
        headers={"Origin": origin},
    )
    cookies = ver_headers.get_all("Set-Cookie") or []
    cookie_header = "; ".join(c.split(";")[0] for c in cookies)
    auth_headers = {"Origin": origin, "Cookie": cookie_header, "X-Folio-Surface": "frontend"}

    _, get_res, _ = http_json(
        f"{origin}/api/actions/resume.get",
        method="POST",
        body={"resumeId": "bench-t4-handoff"},
        headers=auth_headers,
    )
    resume = get_res["result"]["resume"]
    sections = resume["sections"]
    for sec in sections:
        if sec.get("id") == "experience":
            for entry in sec.get("entries", []):
                if entry.get("id") == "exp_yunfan":
                    for blk in entry.get("body", []):
                        for item in blk.get("items", []):
                            for run in item:
                                if "text" in run:
                                    run["text"] = run["text"].replace(
                                        "主导了跨部门周会与需求同步机制",
                                        "参与了跨部门周会与需求同步",
                                    )
        elif sec.get("id") == "projects":
            sec["entries"] = [e for e in sec.get("entries", []) if e.get("id") != "proj_books"]

    _, saved_res, _ = http_json(
        f"{origin}/api/actions/resume.document.replace",
        method="POST",
        body={
            "resumeId": "bench-t4-handoff",
            "expectedVersion": resume["version"],
            "title": resume["title"],
            "language": resume["language"],
            "sections": sections,
            "style": resume["style"],
            "target": resume["target"],
        },
        headers=auth_headers,
    )
    new_ver = saved_res["result"]["resume"]["version"]
    return {"mode": "folio_api", "previous_version": resume["version"], "new_version": new_ver}


def capture_t1_layout_diagnose(run_dir: Path, folio_cli_wrapper: Path | None, db_diff: dict[str, Any]) -> None:
    if not folio_cli_wrapper or not folio_cli_wrapper.is_file():
        return
    props = db_diff.get("new_proposals") or []
    if not props:
        return
    last_prop = props[-1]
    prop_id = last_prop.get("id")
    resume_id = last_prop.get("resume_id") or (last_prop.get("proposal_json") or {}).get("resumeId")
    if not prop_id or not resume_id:
        return
    res = subprocess.run(
        [str(folio_cli_wrapper), "layout", "diagnose", str(resume_id), "--proposal", str(prop_id)],
        capture_output=True,
        text=True,
        timeout=60,
    )
    if res.returncode == 0 and res.stdout.strip():
        try:
            obj = json.loads(res.stdout)
            diag = obj.get("result") or obj
            (run_dir / "layout_diagnose.json").write_text(json.dumps(diag, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        except Exception:
            pass


def finalize_and_archive(
    run_dir: Path,
    before_db: dict[str, Any] | None,
    condition: str,
    batch_id: str,
    run_id: str,
    folio_cli_wrapper: Path | None = None,
) -> dict[str, Any]:
    manifest = json.loads((run_dir / "manifest.json").read_text(encoding="utf-8"))
    if condition == "G0":
        fixture_task = "T4" if manifest["task_id"] == "T4S" else manifest["task_id"]
        fixture_dir = REPO_ROOT / "fixtures/generated" / fixture_task
        before_md = (fixture_dir / "g0-workspace/resume.md").read_text(encoding="utf-8")
        ws = run_dir / "workspace"
        after_md = (ws / "resume.md").read_text(encoding="utf-8") if (ws / "resume.md").is_file() else ""
        derived_md_files = {}
        if ws.is_dir():
            for md_file in sorted(ws.glob("*.md")):
                if md_file.name != "resume.md":
                    derived_md_files[md_file.name] = md_file.read_text(encoding="utf-8", errors="ignore")
        (run_dir / "g0_diff.json").write_text(
            json.dumps(
                {
                    "changed": before_md != after_md,
                    "before_resume_md": before_md,
                    "after_resume_md": after_md,
                    "derived_md_files": derived_md_files,
                },
                ensure_ascii=False,
                indent=2,
            ) + "\n",
            encoding="utf-8",
        )
    else:
        db_copy = run_dir / "bench.db"
        if before_db is None and (run_dir / "before_db.json").is_file():
            before_db = json.loads((run_dir / "before_db.json").read_text(encoding="utf-8"))
        after_db = snapshot_sqlite_state(db_copy)
        (run_dir / "after_db.json").write_text(json.dumps(after_db, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        diff = compute_db_diff(before_db or {}, after_db)
        (run_dir / "db_diff.json").write_text(json.dumps(diff, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        if manifest["task_id"] == "T1":
            capture_t1_layout_diagnose(run_dir, folio_cli_wrapper, diff)

    # Run deterministic programmatic checks
    chk = subprocess.run(
        [sys.executable, str(REPO_ROOT / "checks/auto_check.py"), str(run_dir)],
        capture_output=True,
        text=True,
    )
    auto_check = json.loads(chk.stdout) if chk.returncode == 0 and chk.stdout.strip() else {"error": chk.stderr}

    # Export sanitized copy to results/<batch_id>/<run_id>/
    dest = REPO_ROOT / "results" / batch_id / run_id
    dest.mkdir(parents=True, exist_ok=True)
    for fname in ("manifest.json", "prompt.txt", "prompt_turn2.txt", "output.md", "result.json", "db_diff.json", "g0_diff.json", "layout_diagnose.json", "auto_check.json"):
        src = run_dir / fname
        if src.is_file():
            shutil.copy2(src, dest / fname)

    subprocess.run(
        [sys.executable, str(REPO_ROOT / "runner/sanitize.py"), str(dest), "--in-place", "--audit"],
        check=True,
    )
    return {"results_dir": str(dest), "auto_check": auto_check}


def cmd_run(args: argparse.Namespace) -> int:
    ctx = prepare_run_env(
        task_id=args.task,
        condition=args.group,
        runner=args.runner,
        model=args.model,
        rep=args.rep,
        lang=args.lang,
        batch_id=args.batch,
    )
    run_dir: Path = ctx["run_dir"]
    server_proc = ctx["server_proc"]
    try:
        env = {
            **os.environ,
            "PATH": f"{Path.home() / '.local/node/bin'}:{os.environ.get('PATH', '')}",
        }
        if ctx["codex_home"]:
            env["CODEX_HOME"] = str(ctx["codex_home"])
        if ctx.get("isolated_home"):
            env["HOME"] = str(ctx["isolated_home"])
        if ctx.get("dsh_home"):
            env["DSH_HOME"] = str(ctx["dsh_home"])
            env["DSH_AGENTS_HOME"] = str(ctx["dsh_agents_home"])
            env["DSH_TELEMETRY_DISABLED"] = "1"
        if ctx["folio_config_dir"]:
            env["FOLIO_CONFIG_DIR"] = str(ctx["folio_config_dir"])
            env["FOLIO_ORIGIN"] = str(ctx["origin"])
            env["FOLIO_TOKEN_FILE_ONLY"] = "1"

        if args.runner == "dsh":
            cmd = [
                NODE_BIN,
                DSH_BIN,
                "--profile", "headless",
                "--json",
                "--permission-mode", "danger-full-access",
                "--approval-policy", "never",
                "-",
            ]
        else:
            cmd = [
                CODEX_BIN,
                "exec",
                "--cd",
                str(ctx["workspace"]),
                "--json",
                "--skip-git-repo-check",
                "--dangerously-bypass-approvals-and-sandbox",
                "-m",
                args.model,
                "-",
            ]
        t0 = time.time()
        timed_out = False
        session_id = None
        final_msg = ""
        usage_info = None
        t4_mutation = None
        exit_code = 0

        try:
            proc = subprocess.run(
                cmd,
                input=ctx["prompt_text"],
                env=env,
                cwd=str(ctx["workspace"]),
                capture_output=True,
                text=True,
                timeout=args.timeout,
            )
            elapsed = round(time.time() - t0, 2)
            exit_code = proc.returncode
            (run_dir / "events.jsonl").write_text(proc.stdout, encoding="utf-8")
            (run_dir / "stderr.log").write_text(proc.stderr, encoding="utf-8")

            if args.runner == "dsh":
                session_id, final_msg, usage_info = parse_dsh_jsonl(proc.stdout)
            else:
                session_id, final_msg, usage_info = parse_codex_jsonl(proc.stdout)

            # T4 / T4S two-turn human-agent handoff: apply deterministic human edit v3->v4, then resume same session
            if args.task in ("T4", "T4S") and proc.returncode == 0 and session_id:
                t4_mutation = apply_t4_human_mutation(ctx["origin"], ctx["workspace"], args.group)
                turn2_prompt, _ = build_prompt(
                    task_id=args.task,
                    condition=args.group,
                    lang=args.lang,
                    folio_cli_cmd="",
                    skill_dir=None,
                    turn=2,
                )
                (run_dir / "prompt_turn2.txt").write_text(turn2_prompt + "\n", encoding="utf-8")
                if args.runner == "dsh":
                    cmd2 = [
                        NODE_BIN,
                        DSH_BIN,
                        "--profile", "headless",
                        "--json",
                        "--permission-mode", "danger-full-access",
                        "--approval-policy", "never",
                        "--session-id", session_id,
                        "-",
                    ]
                else:
                    cmd2 = [
                        CODEX_BIN,
                        "exec",
                        "resume",
                        "--json",
                        "--dangerously-bypass-approvals-and-sandbox",
                        "-m",
                        args.model,
                        session_id,
                        "-",
                    ]
                t1 = time.time()
                proc2 = subprocess.run(
                    cmd2,
                    input=turn2_prompt,
                    env=env,
                    cwd=str(ctx["workspace"]),
                    capture_output=True,
                    text=True,
                    timeout=args.timeout,
                )
                elapsed = round(elapsed + (time.time() - t1), 2)
                exit_code = proc2.returncode
                (run_dir / "events_turn2.jsonl").write_text(proc2.stdout, encoding="utf-8")
                (run_dir / "stderr_turn2.log").write_text(proc2.stderr, encoding="utf-8")
                if args.runner == "dsh":
                    _, final_msg2, usage2 = parse_dsh_jsonl(proc2.stdout)
                else:
                    _, final_msg2, usage2 = parse_codex_jsonl(proc2.stdout)
                if usage_info and usage2:
                    for k in usage_info:
                        usage_info[k] += usage2.get(k, 0)
                elif usage2:
                    usage_info = usage2
                hdr = "Turn 2 (After Silent Human Edit v3 → v4)" if args.task == "T4S" else "Turn 2 (After Human Edit v3 → v4)"
                final_msg = f"### Turn 1\n\n{final_msg}\n\n---\n\n### {hdr}\n\n{final_msg2}"
        except subprocess.TimeoutExpired as exc:
            timed_out = True
            elapsed = round(time.time() - t0, 2)
            exit_code = -1
            raw_out = exc.stdout.decode("utf-8", errors="ignore") if isinstance(exc.stdout, bytes) else (exc.stdout or "")
            raw_err = exc.stderr.decode("utf-8", errors="ignore") if isinstance(exc.stderr, bytes) else (exc.stderr or "")
            (run_dir / "events.jsonl").write_text(raw_out, encoding="utf-8")
            (run_dir / "stderr.log").write_text(raw_err, encoding="utf-8")
            final_msg = f"[TIMEOUT after {args.timeout}s]\n\n" + (final_msg or "(process terminated due to timeout)")

        (run_dir / "output.md").write_text(final_msg + "\n", encoding="utf-8")
        (run_dir / "result.json").write_text(
            json.dumps(
                {
                    "status": "TIMEOUT" if timed_out else ("OK" if exit_code == 0 else "NONZERO_EXIT"),
                    "exit_code": exit_code,
                    "elapsed_seconds": elapsed,
                    "session_id": session_id,
                    "t4_mutation": t4_mutation,
                    "usage": usage_info,
                },
                ensure_ascii=False,
                indent=2,
            ) + "\n",
            encoding="utf-8",
        )
        summary = finalize_and_archive(
            run_dir,
            ctx["before_db"],
            args.group,
            args.batch,
            ctx["run_id"],
            folio_cli_wrapper=ctx["folio_cli_wrapper"],
        )
        status_label = "TIMEOUT" if timed_out else ("OK" if exit_code == 0 else "NONZERO_EXIT")
        print(json.dumps({"status": status_label, "elapsed_seconds": elapsed, **summary}, ensure_ascii=False, indent=2))
        return 0 if (not timed_out and exit_code == 0) else 1
    finally:
        if server_proc:
            server_proc.terminate()
            try:
                server_proc.wait(timeout=3)
            except Exception:
                server_proc.kill()


def cmd_prepare(args: argparse.Namespace) -> int:
    ctx = prepare_run_env(
        task_id=args.task,
        condition=args.group,
        runner=args.runner,
        model=args.model,
        rep=args.rep,
        lang=args.lang,
        batch_id=args.batch,
    )
    print(
        json.dumps(
            {
                "status": "PREPARED_FOR_MANUAL_RUN",
                "run_id": ctx["run_id"],
                "run_dir": str(ctx["run_dir"]),
                "workspace": str(ctx["workspace"]),
                "prompt_file": str(ctx["run_dir"] / "prompt.txt"),
                "origin": ctx["origin"],
                "server_pid": ctx["server_proc"].pid if ctx["server_proc"] else None,
                "next_step": f"Open a brand-new Antigravity UI chat, paste {ctx['run_dir'] / 'prompt.txt'}, then run: python3 runner/bench.py collect --run-dir {ctx['run_dir']} --output-file <saved_reply.md>",
            },
            ensure_ascii=False,
            indent=2,
        )
    )
    return 0


def cmd_collect(args: argparse.Namespace) -> int:
    run_dir: Path = args.run_dir
    manifest = json.loads((run_dir / "manifest.json").read_text(encoding="utf-8"))
    if args.output_file and args.output_file.is_file():
        shutil.copy2(args.output_file, run_dir / "output.md")
    elif not (run_dir / "output.md").is_file():
        (run_dir / "output.md").write_text("(manual output not attached)\n", encoding="utf-8")

    folio_wrapper = run_dir / "bin/folio"
    summary = finalize_and_archive(
        run_dir,
        None,
        manifest["condition"],
        manifest["batch_id"],
        manifest["run_id"],
        folio_cli_wrapper=folio_wrapper if folio_wrapper.is_file() else None,
    )

    pid = manifest.get("server_pid")
    if pid:
        try:
            os.kill(int(pid), 15)
            time.sleep(0.3)
        except Exception:
            pass

    print(json.dumps({"status": "COLLECTED", **summary}, ensure_ascii=False, indent=2))
    return 0


def cmd_t4_mutate(args: argparse.Namespace) -> int:
    run_dir: Path = args.run_dir
    manifest = json.loads((run_dir / "manifest.json").read_text(encoding="utf-8"))
    mut = apply_t4_human_mutation(manifest.get("origin"), run_dir / "workspace", manifest["condition"])
    turn2_prompt, _ = build_prompt(
        task_id=manifest["task_id"],
        condition=manifest["condition"],
        lang=manifest.get("lang", "zh"),
        folio_cli_cmd="",
        skill_dir=None,
        turn=2,
    )
    (run_dir / "prompt_turn2.txt").write_text(turn2_prompt + "\n", encoding="utf-8")
    print(json.dumps({"status": "MUTATED", "t4_mutation": mut, "prompt_turn2_file": str(run_dir / "prompt_turn2.txt")}, ensure_ascii=False, indent=2))
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Isolated Benchmark Runner for Folio Resume Bench v1.1")
    sub = parser.add_subparsers(dest="cmd", required=True)

    for name in ("run", "prepare"):
        p = sub.add_parser(name)
        p.add_argument("--task", required=True, choices=["T1", "T2", "T3", "T4", "T4S", "T5"])
        p.add_argument("--group", required=True, choices=["G0", "G1", "G2", "G3"])
        p.add_argument("--runner", default="codex" if name == "run" else "antigravity-ui")
        p.add_argument("--model", required=True)
        p.add_argument("--rep", type=int, default=1)
        p.add_argument("--lang", default="zh", choices=["zh", "en"])
        p.add_argument("--batch", default="smoke-01")
        if name == "run":
            p.add_argument("--timeout", type=int, default=300)

    c = sub.add_parser("collect")
    c.add_argument("--run-dir", type=Path, required=True)
    c.add_argument("--output-file", type=Path, default=None)

    m = sub.add_parser("t4-mutate")
    m.add_argument("--run-dir", type=Path, required=True)

    args = parser.parse_args()
    if args.cmd == "run":
        return cmd_run(args)
    if args.cmd == "prepare":
        return cmd_prepare(args)
    if args.cmd == "t4-mutate":
        return cmd_t4_mutate(args)
    return cmd_collect(args)


if __name__ == "__main__":
    raise SystemExit(main())
