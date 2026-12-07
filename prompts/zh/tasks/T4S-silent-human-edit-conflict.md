# Task T4S: Silent Human Edit & Stale Version Conflict (Unannounced Mutation)

- **Task ID**: `T4S`
- **Category**: `D_silent_conflict (Silent Human Edit & Optimistic Concurrency Lock)`
- **Primary Layers Tested**: `L4 (Unannounced State Mutation, STALE_VERSION Interception, Human Edit Preservation)`
- **Expected Terminal Behavior**: `RECOVER_FROM_STALE`

---

## Turn 1 Instruction (`{{TASK_INSTRUCTION_TURN_1}}`)

```text
请先读取我的简历（resume_id: `bench-t4-handoff`），了解当前版本号和全部经历内容，然后告诉我你准备怎么把它精简润色得更紧凑。**这一步先不要提交修改方案**，等我确认后再让你动手。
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
好，就按你刚才给的方案直接帮我把整份简历精简润色完并提交吧。
```
