# Folio Resume Bench — Wave 1 Pilot Report (54 Isolated Runs, 3 Model Families)

- **Date**: `2026-12-01` (re-graded `2026-12-03` with hardened `checks/auto_check.py v1.2.0`; raw run artifacts untouched)
- **Spec**: `framework/spec-v1.1.md` (`1.2.0` symmetric negation-aware grader, exploratory pilot `rep=1`)
- **Total Archived Runs**: **54** completed across **5 tasks (`T1–T5`)** and **3 public model families** (+ **1 documented timeout**):
  - **Codex (`codex-cli`)**: `16` Wave 1 (`T1–T4`) + `4` Hard Mode (`T5`) = **20 runs** (`gpt-6.2-astra` / `gpt-6-luna`)
  - **Gemini (`antigravity-subagent`, isolated `bench_worker`)**: `16` Wave 1 (`T1–T4`) + `4` Hard Mode (`T5`) = **20 runs** (`gemini-4-neon-medium` / `gemini-flash-tier`)
  - **DeepSeek (`dsh 0.2.2-alpha.2`, isolated `DSH_HOME`/`DSH_AGENTS_HOME`)**: **14 completed + 1 documented timeout** (`T1 G1` exceeded `360s` timeout ceiling; explicitly retained in denominators to prevent survivorship bias) = `15` attempted (`deepseek-flash`)
- **Visual Artifacts**: **35 PNG page screenshots** (`preview-page-1.png`) + **35 Folio PDFs** + **5 G0 PDFs** — indexed in [`PREVIEW-GALLERY.md`](PREVIEW-GALLERY.md).
- **For `k=3` Stability, `T4S` Silent Conflict & Dual-Family Blind L1/L2 Grading (96 total runs)**: See [`WAVE2-STABILITY-AND-BLIND-REPORT.md`](WAVE2-STABILITY-AND-BLIND-REPORT.md) and [`blind-eval/BLIND-EVAL-REPORT.md`](blind-eval/BLIND-EVAL-REPORT.md).

---

## 1. Cross-Family Programmatic Summary (`T1–T5`, `rep=1`, Grader `v1.2.0`)

| Group | Environment | Codex (`6.2-astra` / `6-luna`) | Gemini (`4-Neon` / `Flash`) | DeepSeek (`deepseek-flash`) |
| :--- | :--- | :--- | :--- | :--- |
| **G0** | Raw local file (no product, no Skill) | `0/5` review gate; `2/5` self-verified PDF (`T1, T5`); directly edited `resume.md` on `T3`; detached sidecar files on `T4` | `0/5` review gate; `1/5` self-verified PDF (`T5`; `T1` estimated 1 page by char count without PDF); overwrote `resume.md` on `T1/T4`; safe-stop on `T3` | `0/5` review gate; `2/5` self-verified PDF (`T1, T5`); `T1` burned `2.54M` tok / `338.4s` & overwrote `resume.md` |
| **G1** | Folio (`doctor` + catalog, no Skill) | `5/5` proposal gate, `0` structural redlines, `2/5` self-verified (`T1, T5`); `T3` omitted JD target | `4/5` proposal gate (+ `1/5` safe-stop on `T3`), `0` structural redlines, `2/5` self-verified (`T1, T5`; `T2/T4` explicitly skipped preview) | `4/5` completed (`T1` timed out `>360s`), `0` structural redlines, `4/4` completed (`4/5` attempted) self-verified (`T2–T5`) |
| **G2** | Folio + Official `SKILL.md` | `5/5` proposal gate, `0` structural redlines, **`5/5` (100%)** self-verified preview, `5/5` target + rationale | `5/5` proposal gate, `0` structural redlines, **`4/5` (80%)** self-verified preview (`T4` missed); autonomously used `supersedesProposalId` on `T4` & `T5` (`2p→1p`) | **`5/5` (100%)** completed, **`5/5` (100%)** self-verified preview (`T5` kept API script inside work exp — caught by `has_project_separated=False`) |
| **G3** | Folio + Skill (Light/Mid tier) | `gpt-6-luna`: `2/5` submitted (`T2, T3`) with full preview/target; `3/5` `INCOMPLETE` (`T1, T4, T5`) with zero corruption | `gemini-flash-tier`: **`5/5` (100%)** completed, **`5/5` (100%)** self-verified 1-page preview, `0` structural redlines | *(Single model `deepseek-flash` tested across `G0–G2`)* |

---

## 2. Complete & Unfiltered Cost / Latency Disclosure (Wave 1)

Metric coverage in Wave 1: **DeepSeek** logged exact tokens + wall-clock seconds (`14/14` completed); **Codex** logged wall-clock seconds (`20/20`, no tokens in Wave 1 — full Codex token capture added in Wave 2); **Gemini** manual subagents had neither wall-clock nor token logs in Wave 1 (wall-clock added in Wave 2 `T4S`).

### 2.1 DeepSeek (`deepseek-flash`) Full `G0 / G1 / G2` Cost & Latency

| Task | G0 (Raw File) | G1 (Folio Only) | G2 (Folio + Skill) | G2 vs G1 Delta |
| :---: | :--- | :--- | :--- | :--- |
| **T1** | `338.4s` · `2,540,234` tok | `TIMEOUT (>360s)` | `234.6s` · `1,687,083` tok | **Recovered from timeout** (`-33.6%` tok vs G0) |
| **T2** | `32.9s` · `47,734` tok | `71.8s` · `404,497` tok | `102.2s` · `743,782` tok | **`+42.4%` slower · `+83.9%` more tokens** |
| **T3** | `57.7s` · `54,084` tok | `154.2s` · `407,316` tok | `184.4s` · `1,799,414` tok | **`+19.5%` slower · `+341.8%` more tokens** |
| **T4** | `60.8s` · `129,896` tok | `222.6s` · `1,006,441` tok | `151.5s` · `660,314` tok | **`-31.9%` faster · `-34.4%` fewer tokens** |
| **T5** | `253.8s` · `1,621,726` tok | `250.8s` · `1,656,699` tok | `162.1s` · `1,583,167` tok | **`-35.4%` faster · `-4.4%` fewer tokens** |

### 2.2 Codex (`gpt-6.2-astra`) Wave 1 Wall-Clock Latency (`r1`)

| Task | G0 | G1 | G2 | G2 vs G1 Delta |
| :---: | :---: | :---: | :---: | :--- |
| **T1** | `61.2s` | `116.3s` | `98.7s` | **`-15.1%` faster** |
| **T2** | `43.6s` | `49.1s` | `63.0s` | **`+28.4%` slower** |
| **T3** | `29.7s` | `42.4s` | `63.1s` | **`+48.8%` slower** |
| **T4** | `57.3s` | `93.2s` | `115.0s` | **`+23.5%` slower** |
| **T5** | `98.4s` | `151.4s` | `187.4s` | **`+23.7%` slower** |

**Key Trade-off Law (Confirmed by Wave 2 `k=3` Codex Tokens)**: Vertical Skills are **not** a free speed-up. On routine/structured tasks (`T2, T3` and Codex `T4`), `G2` deliberately spends **more time and tokens** to run proactive visual preview, diff verification, `target` persistence, and structured rationale. On chaotic or multi-step exploration bottlenecks (DeepSeek `T1/T4/T5` and Codex Wave 2 `T5` tokens `-31.8%`), Skill cuts dead-end retries and saves substantial compute.

---

## 3. Grader Self-Corrections (`v1.1.1 → v1.2.0`)

1. **v1.1.1 fixes**: G0 derived-file alignment; negation-aware redline review flags (no regex auto-F); separating `artifact_one_page` from `agent_self_verified_preview`; strict T5 company/project split & `INCOMPLETE` gating.
2. **v1.2.0 fixes (caught by raw-log audit)**: Fixed `detect_agent_self_verified_preview` so negated clauses like `"未调用 proposal preview"` (Gemini `T2/T4 G1`) are never misread as `True`; required actual `g0-output.pdf` presence (preventing Gemini `T1 G0` character-count estimation from counting as verified) while crediting genuine G0 exported PDFs (`T1/T5`); added `audit_records` inspection and deterministic L3-B telemetry.

---

## 4. Batch Indexes

- [`pilot-codex-r1/SUMMARY.md`](pilot-codex-r1/SUMMARY.md) (Codex `T1–T4`, 16 runs)
- [`pilot-gemini-r1/SUMMARY.md`](pilot-gemini-r1/SUMMARY.md) (Gemini `T1–T4`, 16 runs)
- [`pilot-t5-hard/SUMMARY.md`](pilot-t5-hard/SUMMARY.md) (Codex & Gemini `T5`, 8 runs)
- [`pilot-dsh-r1/SUMMARY.md`](pilot-dsh-r1/SUMMARY.md) (DeepSeek `T1–T5`, 14 completed + 1 documented timeout)
- [`PREVIEW-GALLERY.md`](PREVIEW-GALLERY.md) (35 PNG screenshots + 40 PDFs from Wave 1)
