#!/usr/bin/env python3
"""Render and archive visual PNG page screenshots + PDF previews for completed benchmark runs.

Zero LLM calls: boots a short-lived local Folio server against each run's preserved
`/tmp/folio-bench/runs/<run_id>/bench.db`, invokes `folio proposal preview <proposalId>`,
downloads rendered page PNGs & PDF into `results/<batch>/<run_id>/`, and records
`preview_meta.json` (pages, onePageFits, layoutUnsafe).
"""

from __future__ import annotations

import argparse
import json
import os
import shutil
import socket
import subprocess
import sys
import time
import urllib.request
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parent.parent
FOLIO_ROOT = Path(os.environ.get("FOLIO_PROJECT_ROOT", str(Path.home() / "Desktop/folio-workbench")))
FOLIO_SERVER_ENTRY = FOLIO_ROOT / "apps/folio-server/dist/server.mjs"
FOLIO_CLI_BIN = FOLIO_ROOT / "apps/folio-cli/dist/folio.mjs"
NODE_BIN = shutil.which("node") or str(Path.home() / ".local/node/bin/node")
TMP_RUNS_ROOT = Path("/tmp/folio-bench/runs")


def get_free_port() -> int:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


def wait_health(origin: str, timeout_s: float = 15.0) -> None:
    deadline = time.time() + timeout_s
    while time.time() < deadline:
        try:
            with urllib.request.urlopen(f"{origin}/health", timeout=2) as resp:
                if resp.status == 200:
                    return
        except Exception:
            time.sleep(0.2)
    raise RuntimeError(f"Server not healthy at {origin}")


def download_file(url: str, dest: Path) -> bool:
    try:
        with urllib.request.urlopen(url, timeout=30) as resp:
            if resp.status == 200:
                dest.write_bytes(resp.read())
                return True
    except Exception:
        pass
    return False


def render_one_run(result_dir: Path) -> dict[str, Any]:
    manifest = json.loads((result_dir / "manifest.json").read_text(encoding="utf-8"))
    run_id = manifest["run_id"]
    condition = manifest["condition"]
    tmp_dir = TMP_RUNS_ROOT / run_id

    if condition == "G0":
        copied = []
        ws = tmp_dir / "workspace"
        if ws.is_dir():
            for pdf in ws.glob("*.pdf"):
                shutil.copy2(pdf, result_dir / "g0-output.pdf")
                copied.append("g0-output.pdf")
        return {"run_id": run_id, "status": "G0_COPIED" if copied else "G0_NO_PDF", "files": copied}

    db_diff_path = result_dir / "db_diff.json"
    if not db_diff_path.is_file():
        return {"run_id": run_id, "status": "NO_DB_DIFF"}
    db_diff = json.loads(db_diff_path.read_text(encoding="utf-8"))
    props = db_diff.get("new_proposals") or []
    if not props:
        return {"run_id": run_id, "status": "NO_PROPOSAL"}

    # Prefer pending proposal, else last proposal
    pending = [p for p in props if p.get("status") == "pending"]
    target_prop = pending[-1] if pending else props[-1]
    prop_id = target_prop.get("id")

    db_path = tmp_dir / "bench.db"
    cfg_src = tmp_dir / "folio-config/config.json"
    if not db_path.is_file() or not cfg_src.is_file():
        return {"run_id": run_id, "status": "MISSING_TMP_DB"}

    port = get_free_port()
    origin = f"http://127.0.0.1:{port}"
    render_cfg_dir = tmp_dir / "render-config"
    render_cfg_dir.mkdir(parents=True, exist_ok=True)
    cfg_obj = json.loads(cfg_src.read_text(encoding="utf-8"))
    cfg_obj["origin"] = origin
    (render_cfg_dir / "config.json").write_text(json.dumps(cfg_obj, indent=2), encoding="utf-8")

    server_env = {
        **os.environ,
        "PATH": f"/opt/homebrew/bin:/usr/local/bin:{Path.home() / '.local/node/bin'}:{os.environ.get('PATH', '')}",
        "FOLIO_HOST": "127.0.0.1",
        "FOLIO_PORT": str(port),
        "FOLIO_ORIGIN": origin,
        "FOLIO_WEB_ORIGIN": origin,
        "FOLIO_DATABASE": str(db_path),
        "FOLIO_DEV_AUTH_CODES": "1",
        "FOLIO_TEST_RATE_PROFILE": "1",
    }
    server_proc = subprocess.Popen(
        [NODE_BIN, str(FOLIO_SERVER_ENTRY)],
        cwd=str(FOLIO_ROOT),
        env=server_env,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    try:
        wait_health(origin)
        cli_env = {
            **server_env,
            "FOLIO_CONFIG_DIR": str(render_cfg_dir),
            "FOLIO_TOKEN_FILE_ONLY": "1",
        }
        res = subprocess.run(
            [NODE_BIN, str(FOLIO_CLI_BIN), "proposal", "preview", str(prop_id)],
            env=cli_env,
            capture_output=True,
            text=True,
            timeout=90,
        )
        if res.returncode != 0:
            return {"run_id": run_id, "status": "PREVIEW_ERROR", "error": (res.stderr or res.stdout)[-300:]}
        data = json.loads(res.stdout)
        preview = data.get("result") or data

        saved_files: list[str] = []
        image_urls: list[str] = []
        for key in ("pageImages", "images", "imageUrls"):
            val = preview.get(key)
            if isinstance(val, list):
                for item in val:
                    if isinstance(item, str):
                        image_urls.append(item)
                    elif isinstance(item, dict) and item.get("url"):
                        image_urls.append(str(item["url"]))
                break

        base_url = preview.get("url") or ""
        pages = int(preview.get("pages") or len(image_urls) or 1)
        if not image_urls and base_url:
            image_urls = [f"{base_url.rstrip('/')}/page-{i}.png" for i in range(1, pages + 1)]

        for idx, img_url in enumerate(image_urls, start=1):
            full_url = img_url if img_url.startswith("http") else f"{origin}{img_url}"
            fname = f"preview-page-{idx}.png"
            if download_file(full_url, result_dir / fname):
                saved_files.append(fname)

        pdf_url = preview.get("pdfUrl") or (f"{base_url.rstrip('/')}/document.pdf" if base_url else "")
        if pdf_url:
            full_pdf = pdf_url if pdf_url.startswith("http") else f"{origin}{pdf_url}"
            if download_file(full_pdf, result_dir / "preview.pdf"):
                saved_files.append("preview.pdf")

        meta = {
            "proposalId": prop_id,
            "pages": preview.get("pages"),
            "onePageFits": preview.get("onePageFits"),
            "layoutUnsafe": preview.get("layoutUnsafe"),
            "savedFiles": saved_files,
        }
        (result_dir / "preview_meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        return {"run_id": run_id, "status": "OK", **meta}
    finally:
        server_proc.terminate()
        try:
            server_proc.wait(timeout=3)
        except Exception:
            server_proc.kill()


def main() -> int:
    parser = argparse.ArgumentParser(description="Batch render PNG/PDF previews for archived benchmark runs.")
    parser.add_argument("batch_dirs", nargs="+", type=Path, help="One or more results/<batch_id> directories")
    args = parser.parse_args()

    total_pngs = 0
    for bdir in args.batch_dirs:
        print(f"=== Rendering previews for {bdir.name} ===", flush=True)
        for rdir in sorted(p for p in bdir.iterdir() if p.is_dir() and (p / "manifest.json").is_file()):
            info = render_one_run(rdir)
            pngs = [f for f in (info.get("savedFiles") or []) if f.endswith(".png")]
            total_pngs += len(pngs)
            print(f"  [{info['status']}] {rdir.name} -> pages={info.get('pages')} onePage={info.get('onePageFits')} files={info.get('savedFiles') or info.get('files')}", flush=True)
    print(f"[DONE] Exported {total_pngs} PNG page screenshot(s) cleanly.", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
