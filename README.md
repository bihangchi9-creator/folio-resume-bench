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

## 🔬 Track A: Controlled Lab Ablation (Wave 1 — 54 Isolated Runs)

Before opening Track B, we ran **54 strictly isolated runs** across **5 synthetic tasks (`T1–T5`)** and **3 public model families** (**Codex · Gemini · DeepSeek**) to separate **Product Context (`G1 − G0`)**, **Vertical Skill (`G2 − G1`)**, and **Model Leverage (`G3`)** — complete with **35 rendered PNG page previews** and **40 PDFs**.

![Wave 1 Pilot Highlights](assets/ablation-matrix.png)

- **Product Context (`G1 − G0`)**: Connecting Folio without any Skill immediately enforces 100% master-resume protection, review gating (`proposal.submit`), and `v3 → v4` version-lock handoff — eliminating silent overwrites and page-count guessing seen in raw local-file runs (`G0`).
- **Vertical Skill (`G2 − G1`)**: Proactive visual self-verification (`Agent Self-Verified`) jumps to **80%–100%** across all 3 families, unlocks persistent `target`/`brief` handover context and `supersedesProposalId` self-correction (Gemini T5 auto-fixing a 2-page overflow into 1 page), and cuts **DeepSeek hard-task latency by 32%–35%** and **tokens by ~34%**.
- **Full Evidence & Visuals**:
  - Deep-Dive Essay (ZH): [`docs/pilot-essay-v1.md`](docs/pilot-essay-v1.md)
  - 54-Run Summary Report: [`results/PILOT-WAVE1-REPORT.md`](results/PILOT-WAVE1-REPORT.md)
  - Full Gallery (35 PNGs + 40 PDFs): [`results/PREVIEW-GALLERY.md`](results/PREVIEW-GALLERY.md)

### Cross-Model Visual Convergence (Real T5 Rendered A4 Outputs)

Even starting from a tangled 5,015-byte 2–3 page messy import (`T5`), all three public model families converge into crisp, strictly 1-page A4 resumes through Folio's deterministic renderer:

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
 ├── docs/pilot-essay-v1.md         # Track A 54-run deep-dive essay (ZH)
 ├── framework/                     # Reusable L0–L5 spec (v1.1) & blind grading rubric
 ├── prompts/                       # 16 frozen first-person bilingual prompts (zh/ + en/ + SHA256SUMS)
 ├── fixtures/                      # 100% synthetic personas & T5 messy Word baseline
 ├── runner/                        # 4-layer isolated runner (Codex / dsh / manual-UI), seeder, sanitizer
 ├── checks/                        # Hardened programmatic checks (v1.1.1)
 └── results/                       # 54 sanitized Wave 1 runs, summaries & 35 PNG previews
```

```bash
python3 runner/freeze_prompts.py --verify   # Verify all 16 frozen bilingual prompts
node runner/seed_fixtures.mjs               # Seed immutable T1–T5 golden SQLite snapshots
python3 runner/bench.py run --task T5 --group G2 --runner codex --model gpt-6.2-astra --rep 1 --batch my-batch
python3 runner/render_previews.py results/my-batch && python3 runner/summarize.py results/my-batch
python3 runner/sanitize.py . --audit        # Open-source hygiene & PII check
```
