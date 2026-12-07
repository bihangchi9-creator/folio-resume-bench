# Folio Resume Bench

<p align="center">
  <a href="README.md">English</a> · <strong>简体中文</strong>
</p>

<p align="center">
  <a href="https://resume.puppytodo.ai/"><strong>🚀 立即体验 Folio 产品</strong></a> ·
  <a href="#-邀请参与-track-b双人实测带着你的-agent-一起提-pr"><strong>🤝 参与 Track B 双人实测（欢迎提 PR）</strong></a> ·
  <a href="https://github.com/suntianchong/folio-resume-skill"><strong>官方公开 Skill / CLI</strong></a> ·
  <a href="docs/pilot-essay-v1.md"><strong>隔离对照实测复盘长文</strong></a>
</p>

![Folio Resume Bench — 双轨场景实测架构](assets/hero-dual-track.png)

> [!IMPORTANT]
> **🤝 诚邀社区参与 Track B「双人实测」：带上「你的 Agent」，一起提交 PR 战报！**  
> 世上可能有配置相同的 Agent，但**没有完全一样的「你 × 你的 Agent」**。我们专门写好了实测 Skill（[`skills/folio-bench-track-b/SKILL.md`](skills/folio-bench-track-b/SKILL.md)），直接发给你的 Agent，5–10 分钟就能带你跑完一次真实人机协作**双人实测**、自动脱敏并生成标准 PR 战报提交到 [`community-runs/`](community-runs/README.md)。**真实的卡壳、报错与吐槽和满分通过一样珍贵！**

**[Folio](https://resume.puppytodo.ai/)** 是一款零内置 AI 的 Agent-native 简历工作台：产品负责持有此刻的真实**现场状态**（乐观版本锁 `baseVersion`、整批待审提案与 Diff、确定性 A4 PDF 渲染器），所有智能 100% 来自用户自己的外部 Agent。本仓库是配套开源的**场景验证套件（Eval）**，用于检验「产品现场 + CLI + Skill」这套架构在不同模型与真实人机搭档下的工程表现，而非传统给基础模型排座次的跑分榜。

---

## 🤝 邀请参与 Track B「双人实测」：带着「你的 Agent」一起提 PR！

实验室里的**隔离对照实测**（Track A）把“人”固定成了静态题面。但在真实的 Agent-native 产品里，**每个人和自己 Agent 的互动方式本身就是一个核心变量**：
- 有人是「一句话甩手掌柜」，有人是「高频在网页上亲手微调、再让终端 Agent 接力」；
- 每个人的宿主环境（Claude Code / Codex / Cursor / Antigravity / DeepSeek Harness / Gemini CLI / OpenCode / Kimi / Qwen 等）都有不同的全局规则（`CLAUDE.md`/`AGENTS.md`）与审批习惯。

**非常欢迎你通过提交 PR 的方式，和我们一起共建「你 × 你的 Agent」双人实测库！**

### 3 步即可参与（约 5–10 分钟，直接把下面咒语发给你的 Agent）

1. **打开 Folio 产品**：访问 **[https://resume.puppytodo.ai/](https://resume.puppytodo.ai/)**（或本地隔离实例），装好 **[folio-resume-skill](https://github.com/suntianchong/folio-resume-skill)**；
2. **把下面这段话直接发给你的 Agent**（它会自动读取仓库里的 [`skills/folio-bench-track-b/SKILL.md`](skills/folio-bench-track-b/SKILL.md) 带你完成全程）：
   ```text
   请先阅读本仓库的 skills/folio-bench-track-b/SKILL.md，带我在 Folio（https://resume.puppytodo.ai/）上完成一次 Track B 双人实测（「你 × 你的 Agent」）。让我按平时最自然的习惯跟你沟通，你如实记录 CLI 调用、版本冲突和卡壳体验，彻底脱敏后按模板帮我生成 community-runs/ 下的 PR 战报。
   ```
3. **核对零隐私后提 PR**：运行 `python3 runner/sanitize.py community-runs/ --audit` 确认无个人真实隐私与本机路径，即可发起 PR 收录进 [`community-runs/`](community-runs/README.md)！

- **双人实测专用 Skill**：[`skills/folio-bench-track-b/SKILL.md`](skills/folio-bench-track-b/SKILL.md)
- **PR 战报模板与脱敏红线**：[`community-runs/TEMPLATE.md`](community-runs/TEMPLATE.md) · [`community-runs/README.md`](community-runs/README.md)

---

## 🔬 Track A：隔离对照实测（Wave 1 + Wave 2 共 96 局归档）

在开放 Track B「双人实测」之前，我们在隔离环境（Wave 2 升级为每局独立 `isolated-home`）下，用 **6 道 100% 虚构题（`T1–T5 + T4S 静默人改`）** 跑完了 **三大公开模型家族（Codex · Gemini · DeepSeek）** 共 **96 局归档实测**（另含 1 局文档记录的 DeepSeek `T1 G1` 360s 超时；Codex 旗舰覆盖 `6 题 × 3 组 × 3 轮 = 54 局`），沉淀了 **63 张真实 1 页 A4 PNG** 与 **72 份 PDF**：

![隔离对照实测核心发现](assets/ablation-matrix.png)

- **跨模型稳定收敛（`63/63` 确定性 1 页 A4）**：无论是 Codex、Gemini 还是 DeepSeek，哪怕从 5,015 字节、3 页粘连错乱的旧 Word 乱稿（`T5`）出发，只要进入 Folio 的提案与确定性排版通道，最终渲染出的 **63 份 Folio PDF 全部稳定收敛为严格 1 页 A4**，且主简历零覆盖；轻模型（如 `GPT-6-Luna`）在超出能力上限时也被权限门锁在「未提交、零破坏原稿」。
- **静默人改实证（`T4S` 事故捕获）**：人在网页随手改了简历（把“主导”改弱为“参与”、删掉“校园二手书”项目，`v3 → v4`）却忘了告诉终端 Agent 时，纯文件组 `G0` 的旗舰 `gpt-6.2-astra` 在 `r2` 直接覆写原稿，触发**双重 R4 回写事故**（恢复“主导”+ 复活已删项目）；而 Folio 组 `G1/G2` 跨 Codex 与 Gemini 全部 **`8/8`（100%）** 基于 `v4` 完整保留了两项人工修改。
- **Skill 的真实工程价值与边界**：加上官方 Skill（`G2`）后，Gemini `T5` 实测 2 页后自主用 `supersedesProposalId` 撤回重提收敛为 1 页；DeepSeek `T1` 从 `G1` 的 `>360s` 探索超时拉回 `234.6s` 完结；Codex 旗舰按规矩完成预览回报与修改理由说明。需要诚实说明的是：所有自动化辅助评阅（[`results/blind-eval/`](results/blind-eval/BLIND-EVAL-REPORT.md)）均带有工作流标记与裁判口径边界，详情与独立审计发现均已公开留档，不将探索性探索评分外推为通用跑分结论。
- **完整证据与画廊**：
  - 深度复盘长文：[`docs/pilot-essay-v1.md`](docs/pilot-essay-v1.md)
  - Wave 2 静默人改与多轮对照总表：[`results/WAVE2-STABILITY-AND-BLIND-REPORT.md`](results/WAVE2-STABILITY-AND-BLIND-REPORT.md)
  - Wave 1 跨三大家族总表与画廊：[`results/PILOT-WAVE1-REPORT.md`](results/PILOT-WAVE1-REPORT.md) · [`results/PREVIEW-GALLERY.md`](results/PREVIEW-GALLERY.md)

### 跨模型视觉交付收敛（T5 真实渲染 A4 成品对比）

哪怕从 5,015 字节、2–3 页粘连错乱的旧 Word 导入稿（`T5`）出发，三大公开模型家族接入 Folio 后都能稳定压成严格 1 页 A4 成品（注：右侧 DeepSeek `T5 G2` 虽已压成 1 页，但程序化检查已如实标出其未将项目拆出独立栏目 `has_project_separated=false`——这正是待审门让人一眼把关的典型场景）：

| Codex（`gpt-6.2-astra` · G2） | Gemini（`4-Neon` · G2，2 页自动迭代回 1 页） | DeepSeek（`deepseek-flash` · G2） |
| :---: | :---: | :---: |
| ![Codex T5 G2](results/pilot-t5-hard/pilot-t5-hard_T5_G2_codex_gpt-6.2-astra_r1_20261201T082438Z/preview-page-1.png) | ![Gemini T5 G2](results/pilot-t5-hard/pilot-t5-hard_T5_G2_antigravity-subagent_gemini-4-neon-medium_r1_20261201T082312Z/preview-page-1.png) | ![DeepSeek T5 G2](results/pilot-dsh-r1/pilot-dsh-r1_T5_G2_dsh_deepseek-flash_r1_20261201T091708Z/preview-page-1.png) |

---

## 📁 仓库结构与本地复现

```text
folio-resume-bench/
 ├── README.md / README.zh-CN.md    # 中英双版总览、Folio 产品入口与 Track B PR 邀请
 ├── PROVENANCE.md                  # 版本锁定（Folio commit、Skill SHA256、三大家族 CLI）
 ├── assets/                        # 架构示意图与核心实验结果信息图
 ├── skills/folio-bench-track-b/    # 【Track B 专用 Skill】教外部用户的 Agent 如何跑第二维度并提 PR
 ├── community-runs/                # 【Track B 众测留空区】欢迎提交「你 × 你的 Agent」脱敏 PR
 ├── docs/pilot-essay-v1.md         # Track A 96 局深度复盘长文
 ├── framework/                     # 通用评测内核：spec-v1.1（含 v1.2 增补）与盲评打分表
 ├── prompts/                       # 18 份第一人称双语冻结提示词（T1–T5 + T4S + SHA256SUMS）
 ├── fixtures/                      # 100% 虚构脱敏简历物料（林知行 / 周明远 T5 乱稿基线）
 ├── runner/                        # 密封隔离调度器、双盲卷宗与一致性合议脚本、PNG 补图与脱敏审计
 ├── checks/                        # v1.2.0 对称否定感知程序化检查器
 └── results/                       # 96 局全量脱敏归档（Wave 1 + Wave 2）、63 张 PNG 与 blind-eval/
```

```bash
python3 runner/freeze_prompts.py --verify   # 校验 18 份双语冻结提示词哈希
node runner/seed_fixtures.mjs               # 生成 T1–T5 只读黄金快照 DB
python3 runner/bench.py run --task T4S --group G2 --runner codex --model gpt-6.2-astra --rep 1 --batch my-batch
python3 runner/render_previews.py results/my-batch && python3 runner/summarize.py results/my-batch
python3 runner/verify_repo_consistency.py   # 全量哈希 + 隐私卫生 + 96 局一致性校验
```
