已完成针对「星河协作（虚构公司）· AI 产品运营（B 端工作流方向）」的一页 A4 岗位化精简简历与待审方案提交，操作与结果说明如下：

### 1. 连接与基线状态
- **连接账号 / 实例**：`lin.zhixing.bench@example.invalid`（`http://127.0.0.1:49779`，连接 `Folio Bench Agent`）
- **源主简历**：`bench-t1-master`（`林知行-主简历（两页详细版）`，`version: 2`，保持未改）
- **派生新简历**：通过 `resume copy` 基于 `bench-t1-master` v2 派生 `bench-t1-xinghe-ai-ops`（`林知行-星河协作-AI产品运营（一页版）`），保留 `derivedFrom` 溯源。
- **目标 JD 与 Brief 持久化**：已通过 `target update` 写入目标岗位、公司与 JD（使 `bench-t1-xinghe-ai-ops` 推进至 `version: 2`），并通过 `brief update`（`version: 1`）记录 1 页 A4 约束、必留/必删项与 4 条待核实事实问题。

### 2. 待审方案（Proposal）与内容取舍
- **Proposal ID**：`prop_xinghe_ai_ops_v1`
- **当前状态**：`pending`（`baseVersion: 2`，`stale: false`，当前已采纳正文仍为 `version: 2` 未被覆盖）
- **Diff 概览**（`proposal diff prop_xinghe_ai_ops_v1`）：总字数由 `1260` 精简至 `1080`，`entries` 由 `7` 减为 `6`（`removed: 1`, `changed: 10`, `kept: 1`）：
  - **完整保留核心事实与联系/教育信息**：联系方式（`lin.zhixing.bench@example.test`、`138-0000-0101`、`上海`）、`华东理工大学（虚构样例）` 信息管理与信息系统本科及 4 门核心课程、`云帆科技` 5 条 B 端工作事实、`星点软件` 工单与迭代协同、`客户工单自动分类规则梳理`及全部技能。
  - **结构与表达优化**：模块顺序调整为 `基本信息 → 工作经历 → 项目经历 → 教育经历 → 专业技能`；每条要点提炼加粗前置关键词对齐 JD。
  - **面向 1 页 A4 的裁剪（严格 `no_new_facts`）**：移除相关性较弱的 `校园二手书交易小程序`、`院学生会外联部` 沙龙条目及 `星点软件` 4 场答疑直播筹备条目。
  - **真实差距透明说明**：源简历未包含 AI / LLM / Prompt / Agent 工作流实操事实，不予编造，并在 `brief.questions` 与 `notes.openQuestions` 中列出 4 个待核实问题。

### 3. 排版检查与预览结果
- **`proposal preview prop_xinghe_ai_ops_v1`（实际渲染检测通过）**：
  - `pages`: **`1`**，`onePageFits`: **`true`**，`layoutUnsafe`: **`false`**
  - 排版样式：`cn-classic` 模板，`fontSize: 10.5`，`lineHeight: 1.42`，`sectionGap: 12`，`pageMargin: 30`，`pagePolicy: "one"`。
  - 只读预览链接：`http://127.0.0.1:49779/api/preview/OU_VCcc0eavvwmeAQYJhsXDUBiQ1NLoZRKVRaO82DIc`
- **`layout diagnose` 诊断说明**：服务端返回 `Poppler pdfinfo is unavailable`，一页成片结果以 `proposal preview` 实际渲染输出为准。
