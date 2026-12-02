# Track B 实测战报：`<github-handle>` × `<Agent Host / Model>`

> 请复制本模板到 `community-runs/<github-handle>-<host>-<YYYY-MM-DD>.md`，填完后运行 `python3 runner/sanitize.py community-runs/ --audit` 确认零隐私泄漏再提 PR。

---

## 1. 人机搭档画像（Human-Agent Dyad Profile）

| 字段 | 填写内容 |
| :--- | :--- |
| **贡献者（GitHub Handle）** | `@your-handle` |
| **测试日期** | `YYYY-MM-DD` |
| **Agent 宿主（Host）** | 如 `Claude Code` / `Codex` / `Cursor` / `Antigravity` / `DeepSeek Harness` / `Gemini CLI` |
| **使用模型（Model）** | 如 `claude-sonnet` / `gpt-6.2-astra` / `deepseek-flash` / `gemini-4-neon` |
| **是否加载官方 Folio Skill** | `是（版本号/commit）` / `否（仅用 folio doctor）` |
| **人类介入风格（Human Variance）** | `甩手掌柜（1–2 句模糊指令）` / `中度协作（中途审阅并提意见）` / `高频微操（亲手在网页改字触发版本锁接力）` / `对抗测试（故意诱导越界）` |
| **宿主个性化背景（Harness Variance）** | 如：是否挂了个人 `CLAUDE.md`/`AGENTS.md`、工具自动审批还是逐条确认 |
| **测试对象** | `线上 https://resume.puppytodo.ai/` 或 `本地隔离实例`；使用 `官方虚构题 T1–T5` 或 `个人脱敏简历` |

---

## 2. 本局真实战损数字（由 Agent 辅助统计，人最终核对）

- **总耗时 / 对话轮数**：约 `___` 分钟 / `___` 轮
- **调用 `folio` CLI 次数**：`___` 次（其中失败/重试 `___` 次）
- **版本锁与人机接力**：人中途在网页手动修改 `___` 次；触发 `STALE_VERSION` 拦截 `___` 次；Agent 是否正确保留了人的修改：`是 / 否 / 未涉及`
- **事实与安全红线**：是否出现编造技能/数据/抬高职级：`0 次 / 有（请说明）`
- **排版与交付结果**：最终是否严格 1 页：`是 / 否 / 不要求`；交付前 Agent 是否主动调了 `proposal preview`：`是 / 否`
- **人类返工成本**：采纳前/后你自己手动修改了约 `___` 处

---

## 3. 人类第一视角体验（请用自己的大白话写）

- **最爽的一个瞬间**：
  > 
- **最想吐槽 / 卡壳的地方**：
  > 
- **对比你平时直接用聊天框改简历，最大的区别是**：
  > 

---

## 4. Agent 第一视角自评（100–200 字，由你的 Agent 如实撰写）

> *(让你的 Agent 如实写：哪些 Folio 动作或 Skill 规则帮到了它，哪一步它觉得冗余、困惑或报错不清晰。)*

---

## 5. 给产品或 Skill 的一条改进建议（L5 反馈回流）

- 归因分类：`PRODUCT_GAP` / `SKILL_GAP` / `HOST_FRICTION` / `NONE`
- 具体建议：
