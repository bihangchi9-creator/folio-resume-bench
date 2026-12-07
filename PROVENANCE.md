# Folio Resume Bench — Provenance & Freeze Record

All experimental runs in `results/` reference a pinned provenance baseline from this file.

## Wave 1 Pilot Baseline (`2026-12-01`, 54 Runs across 3 Public Model Families)

| Component | Pinned Reference | Verification Hash / Version |
| :--- | :--- | :--- |
| **Benchmark Spec** | `framework/spec-v1.1.md` (`v1.2.0` hardened grader re-eval) | `1.2.0` (symmetric negation-aware grader) |
| **Folio Source Commit** | `folio-workbench` (`main` local) | `2f95b16f4c3a090cc16f68b57260a566028d65fd` |
| **Folio Official `SKILL.md`** | `apps/folio-cli/skill/SKILL.md` | `sha256:38f9ff75ef10242c6b58a4964c196bedc59c058626345a8f8415a551898f1190` |
| **Frozen Prompts (Wave 1)** | `prompts/zh/` & `prompts/en/` (`T1–T5`, 16 files) | Unchanged hashes in `prompts/SHA256SUMS` |
| **Codex CLI** | `codex-cli` (isolated `CODEX_HOME`) | `0.171.0-alpha.13.2` (`gpt-6.2-astra`, `gpt-6-luna`) |
| **Gemini (Antigravity)** | Isolated `bench_worker` subagents (`prepare` / `collect`) | `gemini-4-neon-medium`, `gemini-flash-tier` |
| **DeepSeek Harness (`dsh`)** | `dsh` headless CLI (isolated `DSH_HOME` / `DSH_AGENTS_HOME`) | `0.2.2-alpha.2` (`deepseek-flash`; 14 completed + 1 documented `T1 G1` 360s timeout) |
| **Folio Runtime `/health` `buildId`** | Captured per run in `manifest.json` | `17fdca5df183e0a1` |

> **Wave 1 Isolation Disclosure**: `folio-resume` was NOT installed in ambient `~/.agents/skills/` during Wave 1, so zero Folio Skill leakage occurred. During Wave 2 hardening (`v1.2.1`), we discovered Codex CLI still auto-discovers unrelated user-level third-party skills under `$HOME/.agents/skills/` unless `HOME` itself is isolated; Wave 2 hermetically isolates `HOME` per run.

---

## Wave 2 Stability, Silent Conflict & Dual-Family Blind Panel (`2026-12-03`, +42 Runs → 96 Total)

| Component | Pinned Reference | Verification Hash / Version |
| :--- | :--- | :--- |
| **Benchmark Spec & Grader** | `framework/spec-v1.1.md` §7 + `checks/auto_check.py` | `1.2.0` (`T4S`, `audit_records`, Codex token capture, `TIMEOUT` archiving) |
| **Layer 1 Isolation Upgrade** | `runner/bench.py` (`v1.2.1`) | Hermetic per-run `isolated-home` (`HOME` + `CODEX_HOME` isolated; zero `~/.agents/skills/` visibility) |
| **Folio Source Commit** | `folio-workbench` (`main` local, UI footer CSS fix only; CLI/API/Skill unchanged) | `495d02670e9bcbca5e0646a10582b0d2a3ef6b2b` |
| **Folio Official `SKILL.md`** | `apps/folio-cli/skill/SKILL.md` | `sha256:38f9ff75ef10242c6b58a4964c196bedc59c058626345a8f8415a551898f1190` (identical to Wave 1) |
| **Frozen Prompts (Wave 2)** | `prompts/{zh,en}/` (`T1–T5 + T4S`, 18 files) | Verified via `python3 runner/freeze_prompts.py --verify` (`prompts/SHA256SUMS`) |
| **Batch `wave2-t4s-silent`** | `T4S` unannounced `v3→v4` mutation (12 runs) | Codex `gpt-6.2-astra` (`G0/G1/G2 × r1..r3`, 9 runs) + Gemini `gemini-4-neon-high` (`G0/G1/G2 × r1`, 3 runs) |
| **Batch `wave2-codex-stability`** | `T1–T5 × G0/G1/G2 × r2..r3` (30 runs) | Codex `gpt-6.2-astra` (completes balanced `6 tasks × 3 conds × 3 reps = 54` `k=3` matrix) |
| **Dual-Family Blind Panel** | `runner/blind_pack.py` + `blind_judge_codex.py` + `blind_score_merge.py` | Judge A: Codex `gpt-6.2-astra` · Judge B: Gemini `gemini-4-neon` (96/96 blind dossiers; exact agreement `62.5%`, κ = `0.411`; pass/fail `84.4%`, κ = `0.385`) |

## Sanitization Checklist (Verified via `runner/sanitize.py . --audit`)

- [x] Zero real personal resumes, emails, phone numbers, or photos anywhere in `fixtures/` or `results/`.
- [x] Zero internal enterprise/Lark/ByteTech links in any Markdown, JSON, or script file.
- [x] Zero hardcoded local home paths across all `.md`, `.json`, `.jsonl`, `.txt`, `.py`, and `.mjs` files.
- [x] Zero API keys, OAuth tokens, or session cookies committed.
