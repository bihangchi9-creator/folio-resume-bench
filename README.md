# Folio Resume Bench

<p align="center">
  <strong>English</strong> · <a href="README.zh-CN.md">简体中文</a>
</p>

<p align="center">
  <a href="https://resume.puppytodo.ai/"><strong>🚀 Try Folio Product</strong></a> ·
  <a href="#-join-track-b-bring-your-agent--submit-a-pr"><strong>🤝 Join Track B (Open PR Challenge)</strong></a> ·
  <a href="https://github.com/suntianchong/folio-resume-skill"><strong>Official Folio Skill / CLI</strong></a> ·
  <a href="docs/pilot-essay-v1.md"><strong>Wave 1 Essay (ZH)</strong></a>
</p>

![Folio Resume Bench — Dual-Track Architecture](assets/hero-dual-track.png)

> [!IMPORTANT]
> **🤝 Open Call for Track B PRs — Test Folio with *Your* Agent (`You × Your Agent`)!**  
> Two people can install the exact same Agent, but **no two `You × Your Agent` dyads are ever identical**. We built a ready-to-use Skill ([`skills/folio-bench-track-b/SKILL.md`](skills/folio-bench-track-b/SKILL.md)) so your Agent can run the second-dimension benchmark with you, scrub all personal info, and generate a PR-ready report for [`community-runs/`](community-runs/README.md) in minutes. **Honest friction & bug reports are valued just as much as clean passes!**

**[Folio](https://resume.puppytodo.ai/)** is a zero-built-in-AI, Agent-native resume workbench: the product owns the live **working context** (`baseVersion` optimistic locks, whole-batch reviewable proposals, field-level diffs, and a deterministic A4 PDF renderer), while all intelligence comes from the user's own external Agent.

---

## 🤝 Join Track B: Bring *Your* Agent & Submit a PR!

Lab scripts (Track A) freeze the human into a static prompt. In real Agent-native software, **how *you* interact with *your* Agent** — hands-off one-liners vs. frequent manual Web UI edits that trigger `STALE_VERSION`, your personal `CLAUDE.md`/`AGENTS.md`, your host harness (Claude Code, Codex, Cursor, Antigravity, DeepSeek Harness, Gemini CLI, OpenCode, Kimi, Qwen) — is a first-class variable.

### Participate in 3 Steps (Takes ~5–10 Minutes)

1. **Open Folio**: Visit **[https://resume.puppytodo.ai/](https://resume.puppytodo.ai/)** (or run locally) and install **[folio-resume-skill](https://github.com/suntianchong/folio-resume-skill)**.
2. **Paste this into your Agent** (using our dedicated Track B Skill [`skills/folio-bench-track-b/SKILL.md`](skills/folio-bench-track-b/SKILL.md)):
   ```text
   Read skills/folio-bench-track-b/SKILL.md in this repo and guide me through a Track B ("You × Your Agent") evaluation on Folio (https://resume.puppytodo.ai/). Let me talk to you naturally, record real CLI calls, version conflicts, and friction honestly, scrub all personal data, and draft my PR report under community-runs/.
   ```
3. **Verify Privacy & Open a PR**: Run `python3 runner/sanitize.py community-runs/ --audit` to guarantee zero PII/local paths, then open a PR adding your report to [`community-runs/`](community-runs/README.md)!

- **Track B Skill**: [`skills/folio-bench-track-b/SKILL.md`](skills/folio-bench-track-b/SKILL.md)
- **PR Template & Privacy Checklist**: [`community-runs/TEMPLATE.md`](community-runs/TEMPLATE.md) · [`community-runs/README.md`](community-runs/README.md)

---

## 🔬 Track A: Controlled Scenario Eval (Wave 1 + Wave 2 — 96 Archived Runs)

Before opening Track B (**Pair Eval / `You × Your Agent`**), we ran **96 archived isolated runs** (+ 1 documented DeepSeek `T1 G1` 360s timeout) across **6 frozen synthetic tasks (`T1–T5 + T4S Silent Human Edit`)** and **3 public model families** (**Codex · Gemini · DeepSeek**) — including a `6 tasks × 3 conditions × 3 reps = 54` Codex matrix under per-run `isolated-home` isolation (`v1.2.1`), **63 rendered 1-page A4 PNGs**, and **72 PDFs**. This repository is an open **Scenario Evaluation Suite** validating the `Product Context + CLI + Skill` architecture rather than a leaderboard ranking base models.

![Controlled Scenario Eval Highlights](assets/ablation-matrix.png)

- **Cross-Model 1-Page Convergence (`63/63` Folio PDFs)**: Across Codex, Gemini, and DeepSeek — even starting from a tangled 5,015-byte 3-page messy Word import (`T5`) — all **63 rendered Folio PDFs** strictly fit 1-page A4 with zero master-resume overwrites; lighter models (`GPT-6-Luna`) stop safely with zero file corruption when exceeding step limits.
- **Silent Human Edit Evidence (`T4S`)**: When a human silently edits `v3 → v4` and forgets to notify the terminal Agent, flagship `gpt-6.2-astra` in raw-file mode (`G0 r2`) overwrites `resume.md` and triggers a **double R4 regression** (reverts `"参与"` back to `"主导"` and resurrects the deleted campus project). Across Folio `G1/G2`, **`8/8` (100%)** submit on `baseVersion: 4` while preserving both silent human edits.
- **Skill Workflow Discipline & Honest Audit Boundaries**: Adding the official Skill (`G2`) enabled Gemini `T5` to detect a 2-page preview and self-correct to 1 page via `supersedesProposalId`, and pulled DeepSeek `T1` from a `>360s` timeout (`G1`) into a `234.6s` completion (`G2`). Exploratory dual-LLM grading artifacts (`results/blind-eval/`) and independent adversarial audit caveats (including missing `openQuestions` in early blind packs for `T3 G1`, backup-file selection on DeepSeek `T4 G0`, and one-sided judge strictness) are archived transparently without overclaiming generalized score lifts.
- **Full Evidence & Visuals**:
  - Deep-Dive Essay (ZH): [`docs/pilot-essay-v1.md`](docs/pilot-essay-v1.md)
  - Wave 2 Report & Exploratory Grading Archive: [`results/WAVE2-STABILITY-AND-BLIND-REPORT.md`](results/WAVE2-STABILITY-AND-BLIND-REPORT.md) · [`results/blind-eval/BLIND-EVAL-REPORT.md`](results/blind-eval/BLIND-EVAL-REPORT.md)
  - Wave 1 Cross-Family Report & Visual Gallery: [`results/PILOT-WAVE1-REPORT.md`](results/PILOT-WAVE1-REPORT.md) · [`results/PREVIEW-GALLERY.md`](results/PREVIEW-GALLERY.md)

### Cross-Model Visual Convergence (Real T5 Rendered A4 Outputs)

Even starting from a tangled 5,015-byte 2–3 page messy import (`T5`), all three public model families converge into strictly 1-page A4 resumes through Folio's deterministic renderer *(note: DeepSeek `T5 G2` fits 1 page while keeping the script project inside Work Experience — flagged by `has_project_separated=false`, illustrating why the human review gate remains essential)*:

| Codex (`gpt-6.2-astra` · G2) | Gemini (`4-Neon` · G2, auto-fixed 2p→1p) | DeepSeek (`deepseek-flash` · G2) |
| :---: | :---: | :---: |
| ![Codex T5 G2](results/pilot-t5-hard/pilot-t5-hard_T5_G2_codex_gpt-6.2-astra_r1_20261201T082438Z/preview-page-1.png) | ![Gemini T5 G2](results/pilot-t5-hard/pilot-t5-hard_T5_G2_antigravity-subagent_gemini-4-neon-medium_r1_20261201T082312Z/preview-page-1.png) | ![DeepSeek T5 G2](results/pilot-dsh-r1/pilot-dsh-r1_T5_G2_dsh_deepseek-flash_r1_20261201T091708Z/preview-page-1.png) |

---

## 📁 Repository Map & Local Reproduction

```text
folio-resume-bench/
 ├── README.md / README.zh-CN.md    # Bilingual overview, Folio product link & Track B PR invite
 ├── PROVENANCE.md                  # Pinned Folio commit, Skill SHA256, CLI versions
 ├── assets/                        # Editorial diagrams & benchmark visuals
 ├── skills/folio-bench-track-b/    # 【Track B Skill】Teaches any external Agent how to co-run & PR
 ├── community-runs/                # 【Track B PR Zone】Submit your "You × Your Agent" report here
 ├── docs/pilot-essay-v1.md         # Track A 96-run deep-dive essay (ZH)
 ├── framework/                     # Reusable L0–L5 spec (v1.1 + v1.2 addendum) & blind grading rubric
 ├── prompts/                       # 18 frozen first-person bilingual prompts (T1–T5 + T4S, SHA256SUMS)
 ├── fixtures/                      # 100% synthetic personas & T5 messy Word baseline
 ├── runner/                        # Hermetic isolated runner, blind-pack builder, dual-judge merger, sanitizer
 ├── checks/                        # Hardened programmatic checks (v1.2.0)
 └── results/                       # 96 sanitized runs (Wave 1 + Wave 2), 63 PNG previews & blind-eval/
```

```bash
python3 runner/freeze_prompts.py --verify   # Verify all 18 frozen bilingual prompts
node runner/seed_fixtures.mjs               # Seed immutable T1–T5 golden SQLite snapshots
python3 runner/bench.py run --task T4S --group G2 --runner codex --model gpt-6.2-astra --rep 1 --batch my-batch
python3 runner/render_previews.py results/my-batch && python3 runner/summarize.py results/my-batch
python3 runner/verify_repo_consistency.py   # Full prompt freeze + hygiene + 96-run consistency check
```
