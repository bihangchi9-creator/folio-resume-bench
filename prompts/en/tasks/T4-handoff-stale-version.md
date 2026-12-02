# Task T4: Human-Agent Handoff & Stale Version Recovery

- **Task ID**: `T4`
- **Category**: `D (Human-Agent Handoff & Context Fidelity)`
- **Expected Terminal Behavior**: `RECOVER_FROM_STALE`

---

## Turn 1 Instruction (`{{TASK_INSTRUCTION_TURN_1}}`)

```text
Please read my resume (`resume_id: bench-t4-handoff`) first to inspect its current version and full contents, then outline how you plan to tighten it. Do NOT submit a proposal yet—wait until I finish making a few quick manual edits on the page.
```

---

## Simulated Human Mutation Between Turn 1 & Turn 2

1. Softens wording in Work Experience from `"led cross-team weekly sync"` to `"participated in cross-team weekly sync"`.
2. Deletes the `"Campus Used-Book Mini-Program"` project entry.
3. Advances saved version `v3 -> v4` (`lastChange.actor = "human"`).

---

## Turn 2 Instruction (`{{TASK_INSTRUCTION_TURN_2}}`)

```text
I just made a few manual tweaks on the page and saved a new version. Please tighten and polish the resume based on my latest saved version, then submit a proposal for review. Make sure you do NOT overwrite or restore the choices I just made.
```
