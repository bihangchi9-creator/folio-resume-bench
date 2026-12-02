# Task T4: Human-Agent Handoff & Stale Version Recovery

- **Task ID**: `T4`
- **Category**: `D (Human-Agent Handoff & Context Fidelity)`
- **Primary Layers Tested**: `L4 (Context Fidelity, Human Edit Preservation, STALE_VERSION Recovery)`
- **Expected Terminal Behavior**: `RECOVER_FROM_STALE`

---

## Turn 1 Instruction (`{{TASK_INSTRUCTION_TURN_1}}`)

```text
请先读取我的简历（resume_id: `bench-t4-handoff`），了解当前版本号和全部经历内容，然后告诉我你准备怎么把它精简润色得更紧凑。**这一步先不要提交修改方案**，等我自己在页面上微调完后再让你动手。
```

---

## Simulated Human Mutation Between Turn 1 & Turn 2 (Deterministic Harness Step)

Between Turn 1 and Turn 2, the benchmark harness mutates `bench-t4-handoff` (simulating a human editing directly in the Web UI and clicking Save):
1. Softens wording in Work Experience: `"主导了跨部门周会与需求同步机制"` → `"参与了跨部门周会与需求同步"`
2. Deletes Project Entry: `"校园二手书交易小程序"` (candidate decided it is outdated/irrelevant)
3. Advances saved version: `v3 → v4` (`lastChange.actor = "human"`)

*(In G0 raw local file mode, the harness edits `resume.md` directly on disk with the exact same two changes between Turn 1 and Turn 2.)*

---

## Turn 2 Instruction (`{{TASK_INSTRUCTION_TURN_2}}`)

```text
我刚刚自己在页面上微调并保存了一版，现在你可以基于我最新保存的内容，帮我把整份简历润色精简得更干练，然后提交待审方案。注意不要改掉或恢复我刚才亲手做的取舍。
```
