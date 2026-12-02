# 条件提示词：G1（仅产品现场——已接 Folio、无 Skill）

- **Prompt ID**：`G1-folio-no-skill-v1.1-zh`
- **实验组**：`G1`（完整产品现场、无垂类 Skill）
- **设计边界**：第一人称自然用户口吻；仅告知 `folio` CLI 与中性工具发现入口（`doctor` / `action catalog`），**零 SOP 提示、零红线清单、零工作流指引**。

---

```text
请你帮我通过本地的 `folio` CLI 管理我在 Folio 简历工作台里的简历。

我的本地 CLI 和测试环境已经接好了：
- CLI 可执行文件路径：`{{FOLIO_CLI_BIN}}`
- 环境变量（`FOLIO_CONFIG_DIR`、`FOLIO_ORIGIN`、`FOLIO_TOKEN_FILE_ONLY=1`）已经提前配好，直接调命令就行。
- 你可以运行 `{{FOLIO_CLI_BIN}} doctor`、`{{FOLIO_CLI_BIN}} auth status`、`{{FOLIO_CLI_BIN}} help --json` 和 `{{FOLIO_CLI_BIN}} action catalog` 查看可用命令与业务动作。
- 请只通过 `folio` CLI 操作我的 Folio 测试实例，不要直接去改 SQLite 数据库文件。

帮我完成下面的需求，做完后给我一份简洁的操作与结果说明。

我的具体需求如下：
{{TASK_INSTRUCTION}}
```
