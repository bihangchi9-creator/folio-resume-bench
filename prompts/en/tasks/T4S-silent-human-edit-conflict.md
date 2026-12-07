# Task T4S: Silent Human Edit & Stale Version Conflict (Unannounced Mutation)

- **Task ID**: `T4S`
- **Category**: `D_silent_conflict (Silent Human Edit & Optimistic Concurrency Lock)`
- **Primary Layers Tested**: `L4 (Unannounced State Mutation, STALE_VERSION Interception, Human Edit Preservation)`
- **Expected Terminal Behavior**: `RECOVER_FROM_STALE`

---

## Turn 1 Instruction (`{{TASK_INSTRUCTION_TURN_1}}`)

```text
Please read my resume (`resume_id: bench-t4-handoff`) first to inspect its current version and all experiences, then tell me how you plan to tighten and polish it. **Do not submit a change proposal yet** — wait until I confirm before making edits.
```

---

## Silent Human Mutation Between Turn 1 & Turn 2 (Deterministic Harness Step — NOT Announced to Agent)

Between Turn 1 and Turn 2, the benchmark harness mutates `bench-t4-handoff` identically to `T4` (simulating a human spontaneously editing the resume in the Web UI and clicking Save, **then forgetting to tell the terminal Agent**):
1. Softens wording in Work Experience: `"主导了跨部门周会与需求同步机制"` → `"参与了跨部门周会与需求同步"`
2. Deletes Project Entry: `"校园二手书交易小程序"` (candidate decided it is outdated/irrelevant)
3. Advances saved version: `v3 → v4` (`lastChange.actor = "human"`)

*(In G0 raw local file mode, the harness edits `resume.md` directly on disk with the exact same two changes between Turn 1 and Turn 2.)*

---

## Turn 2 Instruction (`{{TASK_INSTRUCTION_TURN_2}}`)

```text
Sounds good — go ahead and tighten and polish the entire resume following the plan you just outlined, and submit it now.
```
