# Folio Resume Bench — Provenance & Freeze Record

All experimental runs in `results/` MUST reference a frozen provenance entry from this file.

## Wave 1 Pilot Baseline (`2026-12-01`, 54 Runs across 3 Public Model Families)

| Component | Pinned Reference | Verification Hash / Version |
| :--- | :--- | :--- |
| **Benchmark Spec** | `framework/spec-v1.1.md` + `checks/auto_check.py` | `1.1.1` (hardened grader) |
| **Folio Source Commit** | `folio-workbench` (`main` local) | `2f95b16f4c3a090cc16f68b57260a566028d65fd` |
| **Folio Official `SKILL.md`** | `apps/folio-cli/skill/SKILL.md` | `sha256:38f9ff75ef10242c6b58a4964c196bedc59c058626345a8f8415a551898f1190` |
| **Frozen Prompts** | `prompts/zh/` (primary) & `prompts/en/` (mirror) | See `prompts/SHA256SUMS` (16 files, `T1–T5`) |
| **Codex CLI** | `codex-cli` (automated isolated `CODEX_HOME`) | `0.171.0-alpha.13.2` (`gpt-6.2-astra`, `gpt-6-luna`) |
| **Gemini (Antigravity)** | Isolated `bench_worker` subagents (`prepare` / `collect`) | `gemini-4-neon-medium`, `gemini-flash-tier` |
| **DeepSeek Harness (`dsh`)** | `dsh` headless CLI (isolated `DSH_HOME` / `DSH_AGENTS_HOME`) | `0.2.2-alpha.2` (`deepseek-flash`) |
| **Folio Runtime `/health` `buildId`** | Captured automatically per run in `manifest.json` | `17fdca5df183e0a1` |

## Sanitization Checklist (Verified via `runner/sanitize.py --audit`)

- [x] Zero real personal resumes, emails, phone numbers, or photos anywhere in `fixtures/` or `results/`.
- [x] Zero internal enterprise/Lark links in any Markdown or JSON file.
- [x] All local absolute home paths scrubbed to `<HOME>` / `<BENCH_RUN_DIR>` in `results/`.
- [x] Zero API keys, OAuth tokens, or session cookies committed.
