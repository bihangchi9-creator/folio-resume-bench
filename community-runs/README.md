# Track B Community Runs：「你 × 你的 Agent」第二维度众测区

本目录专门留给社区贡献者，通过 **PR** 提交真实的 **「人 × Agent × Skill × Folio 产品」** 联合实测战报。

## 为什么单独开这个目录？

Track A（`results/`）回答的是“在固定脚本下，产品和 Skill 带来了多少增益”；  
而 **Track B（`community-runs/`）** 测的是真实世界里最大的变量：**不同的人如何与自己配置的 Agent 一起使用产品**。

无论你是：
- 一句话丢给 Agent 自己发挥的「甩手掌柜」，
- 一边在网页上亲手改字、一边让终端 Agent 接着润色的「高频微操党」，
- 还是带着 Claude Code / Codex / Cursor / Antigravity / DeepSeek Harness / OpenCode / Kimi / Qwen 等任意宿主的玩家，

你的真实互动轨迹、顺畅瞬间和翻车吐槽，都是这份 Benchmark 最宝贵的第二维度样本。

---

## 3 步提交你的评测 PR

1. **用配套 Skill 跑完实测**：把 [`../skills/folio-bench-track-b/SKILL.md`](../skills/folio-bench-track-b/SKILL.md) 交给你的 Agent，连接到 [Folio](https://resume.puppytodo.ai/)（使用脱敏/虚构简历，或从 `fixtures/` 里任选一道题），按你平时最自然的习惯完成一次真实协作。
2. **生成战报文件**：复制 [`TEMPLATE.md`](TEMPLATE.md) 为 `community-runs/<github-handle>-<host>-<YYYY-MM-DD>.md`（可由你的 Agent 在实测结束后按模板自动填写，再由你亲手核对并补充主观体感）。
3. **脱敏检查后提 PR**：运行 `python3 runner/sanitize.py community-runs/ --audit` 确认零隐私泄漏后发起 PR！

---

## PR 脱敏与验收红线（必检）

- [ ] **零个人真实隐私**：不得包含真实姓名、手机号、个人邮箱、真实照片、未脱敏公司机密或私人 Token。
- [ ] **零本机路径泄漏**：战报与附带日志中不含 `/Users/<你的用户名>/...` 等本机绝对路径。
- [ ] **如实记录失败与吐槽**：不要求“全绿”或吹捧产品——遇到版本冲突、排版翻车、Skill 啰嗦或交互别扭，越真实越有价值！
- [ ] **附可选脱敏截图**：如有 1 页 A4 预览图，确保图中信息已虚构/脱敏，可一并放入 `community-runs/assets/`。

---

## 已收录的社区众测样本

*(虚位以待 — 欢迎提交第一个 Track B PR！)*

| PR / 贡献者 | 宿主 & 模型 | 人机交互风格 | 测试场景 | 一句话结论 | 战报 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| *(等待第一位搭档入驻)* | - | - | - | - | - |
