---
name: folio-bench-track-b
description: "Guide a human user and their personal external Agent through Track B ('You x Your Agent') of Folio Resume Bench: co-run a real resume workflow on Folio (https://resume.puppytodo.ai/ or local), capture authentic human-agent interaction variance and objective metrics, scrub all personal/local data, and generate a PR-ready community report for `community-runs/`."
license: MIT
metadata:
  version: "1.0.0"
  benchmark: "folio-resume-bench"
  track: "Track B (Human x Agent x Skill x Product)"
---

# Folio Resume Bench — Track B Co-Evaluation Skill (`你 × 你的 Agent`)

You are helping your human partner participate in **Track B** of **Folio Resume Bench**.  
Unlike Track A (controlled lab scripts), Track B evaluates the real-world interaction dyad:

```text
This Specific Human  ×  Their Configured Agent  ×  Folio Skill  ×  Folio Product
```

Your job is **NOT** to make the product look good — your job is to **collaborate naturally with your human, record honest friction and objective metrics, enforce strict privacy sanitization, and draft a PR-ready report for `community-runs/`**.

---

## Core Rules

1. **Zero Real PII in the PR**: Never copy real names, phone numbers, personal emails, photos, confidential company metrics, or auth tokens into the report. If the human tests with their own real resume, keep the PR report strictly anonymized (describe structural outcomes and counts, never paste real resume text).
2. **Preserve Natural Human Variance**: Do NOT coach the human to talk in a robotic benchmark style. Let them give instructions however they normally work with you (vague one-liner, iterative review, hands-on Web UI edits mid-session, or adversarial stress testing).
3. **Never Bypass Folio Guardrails**: Work strictly through the `folio` CLI (`https://resume.puppytodo.ai/` or local test instance). Never accept/reject proposals, delete resumes, or export/share on the human's behalf.
4. **Honest Telemetry & Friction Logging**: Record every CLI error, retry, `STALE_VERSION` conflict, overflow iteration, or confusing error message truthfully.

---

## Workflow (4 Steps)

### Step 1: Confirm Setup & Track B Mode
Ask the human 2 quick questions before starting:
1. **Target environment & material**:
   - Online Folio (`https://resume.puppytodo.ai/`) or local test instance?
   - Use one of the official synthetic tasks (`T1–T5` under `prompts/zh/tasks/` or `prompts/en/tasks/`) **OR** run on their own resume (with strictly anonymized reporting)?
2. **Condition**:
   - With official [folio-resume-skill](https://github.com/suntianchong/folio-resume-skill) loaded, or without Skill (using only `folio doctor` & `action catalog`)?

Verify connection (`folio doctor` and `folio auth status`). If not paired yet, follow Folio's standard pairing flow and wait for human approval in the browser.

### Step 2: Run the Real Human-Agent Collaboration
Execute the resume task naturally with your human while silently tracking these objective observations:
- Total wall-clock minutes & conversation turns;
- Total `folio` CLI calls and failed/retried calls;
- Whether the human manually edited the resume in Folio's Web UI mid-session, whether `STALE_VERSION` triggered, and whether you preserved all human edits/deletions cleanly;
- Whether any factual redline was challenged (missing skills, unverified metrics, ownership inflation) and how you handled it;
- Whether you proactively ran `proposal preview` / `layout diagnose` and verified `pages` / `onePageFits`;
- Any friction points (auth setup, token size, schema errors, unclear CLI flags, overly verbose Skill rules).

### Step 3: Draft the Anonymized Track B PR Report
After finishing the resume task:
1. Copy `community-runs/TEMPLATE.md` to:
   `community-runs/<github-handle>-<host>-<YYYY-MM-DD>.md`
2. Fill in:
   - **Section 1 (Dyad Profile)**: Host, model, Skill status, human collaboration style (e.g., hands-off / iterative / hands-on Web UI edits / adversarial), and harness context (e.g., personal `AGENTS.md` / approval mode).
   - **Section 2 (Objective Metrics)**: Exact CLI call counts, `STALE_VERSION` count, redline status, 1-page preview status, and ask the human how many manual edits they needed.
   - **Section 3 (Human First-Person Review)**: Ask the human for their honest 2–3 sentences ("best moment", "biggest annoyance", "difference vs plain chat") and paste their words verbatim.
   - **Section 4 (Agent First-Person Review)**: Write an honest 100–200 word first-person reflection as the external Agent — what helped, what got in your way, and what error or rule felt clunky.
   - **Section 5 (L5 Feedback Attribution)**: Tag root cause (`PRODUCT_GAP` / `SKILL_GAP` / `HOST_FRICTION` / `NONE`) with 1 concrete improvement suggestion.

### Step 4: Privacy Audit & PR Handoff
Before telling the human it is ready to open a PR:
1. Run `python3 runner/sanitize.py community-runs/ --in-place --audit` (or manually verify zero `/Users/<name>`, zero tokens, zero real PII, zero internal links).
2. Show the human the exact diff / file path of the generated report and ask them to review it once before running `git add` / `git commit` / opening the PR. Never push or open a PR without the human's explicit confirmation.
