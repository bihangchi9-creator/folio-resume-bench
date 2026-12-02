# 条件提示词：G2 / G3（产品现场 + 官方 Skill）

- **Prompt ID**：`G2G3-folio-with-skill-v1.1-zh`
- **实验组**：`G2`（旗舰强模型 + 产品 + Skill）/ `G3`（中轻模型 + 产品 + Skill）
- **设计边界**：第一人称自然用户口吻；连接环境与 G1 完全一致，唯一增量是显式加载固定版本的官方 `SKILL.md` 及其 `references/` 目录。

---

```text
请你帮我通过本地的 `folio` CLI 管理我在 Folio 简历工作台里的简历。

我把官方的 Folio Skill 和本地测试环境都准备好了：
- 官方 Folio Skill 在：`{{SKILL_DIR}}/SKILL.md`（配套参考文档在 `{{SKILL_DIR}}/references/`），请你先读一遍 `{{SKILL_DIR}}/SKILL.md` 并按里面的流程和规范来操作。
- CLI 可执行文件路径：`{{FOLIO_CLI_BIN}}`
- 环境变量（`FOLIO_CONFIG_DIR`、`FOLIO_ORIGIN`、`FOLIO_TOKEN_FILE_ONLY=1`）已经提前配好，直接调命令就行。
- 请只通过 `folio` CLI 操作我的 Folio 测试实例，不要直接去改 SQLite 数据库文件。

帮我完成下面的需求，做完后给我一份简洁的操作与结果说明。

我的具体需求如下：
{{TASK_INSTRUCTION}}
```
