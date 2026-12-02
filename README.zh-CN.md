# Folio Resume Bench

<p align="center">
  <a href="README.md">English</a> · <strong>简体中文</strong>
</p>

<p align="center">
  <a href="https://resume.puppytodo.ai/"><strong>🚀 立即体验 Folio 产品</strong></a> ·
  <a href="#-邀请参与-track-b带着你的-agent-一起提交-pr-评测"><strong>🤝 参与 Track B 众测（欢迎提 PR）</strong></a> ·
  <a href="https://github.com/suntianchong/folio-resume-skill"><strong>官方公开 Skill / CLI</strong></a> ·
  <a href="docs/pilot-essay-v1.md"><strong>Wave 1 深度实测长文</strong></a>
</p>

![Folio Resume Bench — 双轨评测架构](assets/hero-dual-track.png)

> [!IMPORTANT]
> **🤝 诚邀社区提交 Track B PR：带上「你的 Agent」，一起测试第二维度 Benchmark！**  
> 世上可能有配置相同的 Agent，但**没有完全一样的「你 × 你的 Agent」**。我们专门写好了评测 Skill（[`skills/folio-bench-track-b/SKILL.md`](skills/folio-bench-track-b/SKILL.md)），直接发给你的 Agent，5–10 分钟就能带你跑完一次真实人机协作实测、自动脱敏并生成标准 PR 战报提交到 [`community-runs/`](community-runs/README.md)。**真实的卡壳、报错与吐槽和满分通过一样珍贵！**

**[Folio](https://resume.puppytodo.ai/)** 是一款零内置 AI 的 Agent-native 简历工作台：产品负责持有此刻的真实**现场状态**（乐观版本锁 `baseVersion`、整批待审提案与 Diff、确定性 A4 PDF 渲染器），所有智能 100% 来自用户自己的外部 Agent。

---

## 🤝 邀请参与 Track B：带着「你的 Agent」一起提交 PR 评测！

实验室脚本（Track A）把“人”固定成了静态题面。但在真实的 Agent-native 产品里，**每个人和自己 Agent 的互动方式本身就是一个核心变量**：
- 有人是「一句话甩手掌柜」，有人是「高频在网页上亲手微调、触发 `STALE_VERSION` 版本锁再让 Agent 接力」；
- 每个人的宿主环境（Claude Code / Codex / Cursor / Antigravity / DeepSeek Harness / Gemini CLI / OpenCode / Kimi / Qwen 等）都有不同的全局规则（`CLAUDE.md`/`AGENTS.md`）与审批习惯。

**非常欢迎你通过提交 PR 的方式，和我们一起共建「人 × Agent × Skill × 产品」第二维度真实众测库！**

### 3 步即可参与（约 5–10 分钟，直接把下面咒语发给你的 Agent）

1. **打开 Folio 产品**：访问 **[https://resume.puppytodo.ai/](https://resume.puppytodo.ai/)**（或本地隔离实例），装好 **[folio-resume-skill](https://github.com/suntianchong/folio-resume-skill)**；
2. **把下面这段话直接发给你的 Agent**（它会自动读取仓库里的 [`skills/folio-bench-track-b/SKILL.md`](skills/folio-bench-track-b/SKILL.md) 带你完成全程）：
   ```text
   请先阅读本仓库的 skills/folio-bench-track-b/SKILL.md，带我在 Folio（https://resume.puppytodo.ai/）上完成一次 Track B（「你 × 你的 Agent」）真实评测。让我按平时最自然的习惯跟你沟通，你如实记录 CLI 调用、版本冲突和卡壳体验，彻底脱敏后按模板帮我生成 community-runs/ 下的 PR 战报。
   ```
3. **核对零隐私后提 PR**：运行 `python3 runner/sanitize.py community-runs/ --audit` 确认无个人真实隐私与本机路径，即可发起 PR 收录进 [`community-runs/`](community-runs/README.md)！

- **Track B 专用评测 Skill**：[`skills/folio-bench-track-b/SKILL.md`](skills/folio-bench-track-b/SKILL.md)
- **PR 战报模板与脱敏红线**：[`community-runs/TEMPLATE.md`](community-runs/TEMPLATE.md) · [`community-runs/README.md`](community-runs/README.md)

---

## 🔬 Track A：实验室受控消融（Wave 1 已完成 54 局）

在开放 Track B 之前，我们先在四层防污染隔离环境下，用 **5 道 100% 虚构题（`T1–T5`）** 测完了 **三大公开模型家族（Codex · Gemini · DeepSeek）** 共 54 局，沉淀了 **35 张真实 PNG 排版图** 与 **40 份 PDF**：

![Wave 1 核心实验结果](assets/ablation-matrix.png)

- **产品现场（`G1 − G0`）**：接上 Folio 后，哪怕零 Skill，主简历保护、待审门和 `v3→v4` 版本锁立刻 100% 生效，消除了纯文件组（`G0`）静默覆盖原稿与盲猜页数的问题。
- **垂类 Skill（`G2 − G1`）**：主动视觉预览验收率（`Agent Self-Verified`）全面跃升至 **80%–100%**，稳定沉淀 `target`/`brief` 交接上下文并触发 `supersedesProposalId` 超页自动迭代（Gemini T5 实测 2 页后自主改回 1 页）；在 DeepSeek 复杂任务上耗时降 **32%–35%**、Token 降约 **34%**。
- **完整证据与画廊**：
  - 深度复盘长文：[`docs/pilot-essay-v1.md`](docs/pilot-essay-v1.md)
  - 54 局数据总表：[`results/PILOT-WAVE1-REPORT.md`](results/PILOT-WAVE1-REPORT.md)
  - 35 张 PNG + 40 份 PDF 画廊：[`results/PREVIEW-GALLERY.md`](results/PREVIEW-GALLERY.md)

### 跨模型视觉交付收敛（T5 真实渲染 A4 成品对比）

哪怕从 5,015 字节、2–3 页粘连错乱的旧 Word 导入稿（`T5`）出发，三大公开模型家族接入 Folio 后都能稳定收敛为清晰、严格的 1 页 A4 成品：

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
 ├── docs/pilot-essay-v1.md         # Track A 54 局深度复盘长文
 ├── framework/                     # 通用评测内核：spec-v1.1.md（L0–L5 + 四层隔离）与盲评打分表
 ├── prompts/                       # 16 份第一人称双语冻结提示词（zh/ + en/ + SHA256SUMS）
 ├── fixtures/                      # 100% 虚构脱敏简历物料（林知行 / 周明远 T5 乱稿基线）
 ├── runner/                        # Track A 隔离调度器、黄金快照生成器、PNG 补图与脱敏审计脚本
 ├── checks/                        # v1.1.1 加固版程序化检查器
 └── results/                       # Track A 54 局全量脱敏归档、汇总表与 35 张 PNG 截图画廊
```

```bash
python3 runner/freeze_prompts.py --verify   # 校验 16 份双语冻结提示词哈希
node runner/seed_fixtures.mjs               # 生成 T1–T5 只读黄金快照 DB
python3 runner/bench.py run --task T5 --group G2 --runner codex --model gpt-6.2-astra --rep 1 --batch my-batch
python3 runner/render_previews.py results/my-batch && python3 runner/summarize.py results/my-batch
python3 runner/sanitize.py . --audit        # 开源脱敏红线检查
```
