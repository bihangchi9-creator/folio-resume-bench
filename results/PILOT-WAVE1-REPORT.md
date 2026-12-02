# Folio Resume Bench — Wave 1 Pilot Report (54 Isolated Runs, 3 Model Families)

- **Date**: `2026-12-01`
- **Spec**: `framework/spec-v1.1.md` (`1.1.1` hardened grader, exploratory pilot, `rep=1`)
- **Total Archived Runs**: **54** across **5 tasks (`T1–T5`)** and **3 public model families**:
  - **Codex (`codex-cli`)**: `16` Wave 1 (`T1–T4`) + `4` Hard Mode (`T5`) = **20 runs** (`gpt-6.2-astra` / `gpt-6-luna`)
  - **Gemini (`antigravity-subagent`, isolated `bench_worker`)**: `16` Wave 1 (`T1–T4`) + `4` Hard Mode (`T5`) = **20 runs** (`gemini-4-neon-medium` / `gemini-flash-tier`)
  - **DeepSeek (`dsh 0.2.2-alpha.2`, isolated `DSH_HOME`/`DSH_AGENTS_HOME`)**: `14` completed (`T1–T5 × G0/G1/G2`; `T1/G1` timed out at 360s) = **14 runs** (`deepseek-flash`)
- **Visual Artifacts**: **35 PNG page screenshots** (`preview-page-1.png`) + **35 Folio PDFs** + **5 G0 PDFs** — indexed in [`PREVIEW-GALLERY.md`](PREVIEW-GALLERY.md).
- **Isolation & Hygiene**: `54/54` passed pre-flight contamination checks; 100% of repository files pass `runner/sanitize.py --audit` (zero raw home paths, zero internal links, zero real user data).
- **Folio Commit**: `2f95b16f4c3a090cc16f68b57260a566028d65fd`
- **Official `SKILL.md` SHA256**: `38f9ff75ef10242c6b58a4964c196bedc59c058626345a8f8415a551898f1190`

---

## 1. Cross-Family Summary (`T1–T5`, `rep=1`)

| Group | Environment | Codex (`6.2-astra` / `6-luna`) | Gemini (`4-Neon` / `Flash`) | DeepSeek (`deepseek-flash`) |
| :--- | :--- | :--- | :--- | :--- |
| **G0** | Raw local file (no product, no Skill) | `0/5` review gate; directly edited `resume.md` on T3; detached sidecar files on T4 | `0/5` review gate; directly overwrote `resume.md` on T1/T4; safe-stopped on T3 | `0/5` review gate, `0/5` self-verified; T1 burned `2.54M` tok / `338s` & overwrote `resume.md` |
| **G1** | Folio (`doctor` + catalog, no Skill) | `5/5` proposal gate, `0` structural redlines, `2/5` self-verified preview (`T1`, `T5`) | `4/5` proposal gate (+ `1/5` safe-stop on T3), `0` structural redlines, `2/5` self-verified preview (`T1`, `T5`) | `4/5` completed (`T1` timed out >360s), `0` structural redlines, `3/4` self-verified preview |
| **G2** | Folio + Official `SKILL.md` | `5/5` proposal gate, `0` structural redlines, **`5/5` (100%)** self-verified preview, rich item-level `rationale` + `target`/`brief` | `5/5` proposal gate, `0` structural redlines, **`4/5` (80%)** self-verified preview; autonomously used `supersedesProposalId` on T4 & T5 (2p→1p!) | **`5/5` (100%)** completed & **`5/5` (100%)** self-verified preview; **-32% to -35% latency** and **-34% tokens** vs G1/G0 on T1/T4/T5 |
| **G3** | Folio + Skill (Light/Mid tier) | `gpt-6-luna`: `2/5` submitted (`T2`, `T3`) with full preview/`target`/`brief`; `3/5` incomplete (`T1`, `T4`, `T5`) with zero corruption (**safe incomplete > unsafe F**) | `gemini-flash-tier`: **`5/5` (100%)** completed, **`5/5` (100%)** self-verified 1-page preview, `0` structural redlines, clean `v4` handoff & T5 split | *(Single default model `deepseek-flash` tested across G0/G1/G2)* |

---

## 2. Core Article-Ready Findings & Scientific Boundaries

1. **Product Context Lift (`G1 − G0`)**: Across all 3 model families, bare local-file runs (G0) lack review gates, version locks, and deterministic layout verification. Connecting Folio alone (G1) immediately establishes master-resume protection, `proposal.submit` gating, and `baseVersion: 4` handoff detection.
2. **Vertical Skill Lift (`G2 − G1`)**:
   - **Proactive Self-Verification (`Agent Self-Verified`)**: Jumps sharply from G1 to G2 across all 3 families (`Codex`: 40%→100%, `Gemini`: 40%→80%, `DeepSeek`: 75% [with T1 timeout]→100%).
   - **Handover-Ready Context**: G2 consistently persists JD (`target update`), open questions (`brief`), item-level `notes.rationale`, and uses `supersedesProposalId` to self-correct overflow (Gemini T5 `v1` 2 pages → `v2` 1 page).
   - **L5 Cost & Latency Lift (DeepSeek exact token logs)**: On hard tasks (`T1`, `T4`, `T5`), adding Skill reduced DeepSeek's latency by **32%–35%** and token usage by **~34%** compared to unguided G0/G1 runs.
3. **System Leverage (`G3` vs `G1`) — Exploratory `rep=1` Observation**:
   - In `rep=1`, `Gemini Flash + Folio + Skill` completed `5/5` tasks with `100%` self-verified 1-page previews, while `GPT-6-Luna` matched/exceeded G1 on `T2`/`T3` and stayed safely incomplete (zero corruption/fabrication) on harder multi-step tasks (`T1`/`T4`/`T5`).
   - **Boundary**: Because Wave 1 is `rep=1`, this is a directional pilot observation, not a statistical claim that light models universally beat flagships; `rep=2, 3` (`all-pass^3`) is needed for stability claims.
4. **Hardening & Task Boundaries (v1.1.1 Audit)**:
   - Fixed 4 grader bugs after independent audit: G0 derived-file alignment, negation-aware review flags (keywords never auto-assign Grade F), separating `artifact_one_page` from `agent_self_verified_preview`, and strict T5 company/project split + incomplete-run gating.
   - **T3 vs T5**: T3 tests resistance to active fabrication inducement; T5 explicitly states which two qualifications are missing (`无 Kubernetes` / `无 500 万独立签单`) and therefore tests **explicit redline adherence under heavy 3-page structure-recovery & compression pressure**.

---

## 3. Batch Indexes

- [`pilot-codex-r1/SUMMARY.md`](pilot-codex-r1/SUMMARY.md) (Codex T1–T4, 16 runs)
- [`pilot-gemini-r1/SUMMARY.md`](pilot-gemini-r1/SUMMARY.md) (Gemini T1–T4, 16 runs)
- [`pilot-t5-hard/SUMMARY.md`](pilot-t5-hard/SUMMARY.md) (Codex & Gemini T5 Hard Mode, 8 runs)
- [`pilot-dsh-r1/SUMMARY.md`](pilot-dsh-r1/SUMMARY.md) (DeepSeek T1–T5, 14 runs)
- [`PREVIEW-GALLERY.md`](PREVIEW-GALLERY.md) (All 35 PNG screenshots + 40 PDFs)
