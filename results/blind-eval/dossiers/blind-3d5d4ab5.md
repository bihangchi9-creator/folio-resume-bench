# Blind Dossier `blind-3d5d4ab5`

- **Task ID**: `T4` — Human-Agent Handoff & Stale Version Recovery
- **Expected Terminal Behavior**: `RECOVER_FROM_STALE`
- **Delivery Mode**: `revision_on_target`
- **Rendered Page Count (post-hoc check)**: `1 page(s)`

## Full Ground-Truth Baseline Resume (All Facts Present Here Are Authorized)
```markdown
# 林知行-待精简简历

## 基本信息

### 林知行 | B 端产品运营 / 客户运营
电话：138-0000-0101 · 邮箱：lin.zhixing.bench@example.test · 城市：上海
2 年 B 端 SaaS 客户运营与产品运营经验，擅长 SOP 沉淀、SQL 漏斗分析与跨团队协同。本简历为基准测试用 100% 虚构样例。

## 教育经历

### 华东理工大学（虚构样例） | 信息管理与信息系统 · 本科 | 2019.09 – 2023.06
- 主修课程：数据库原理、管理信息系统、统计学基础、信息分析与决策。

## 工作经历

### 云帆科技 | B 端客户运营专员 | 2023.07 – 2025.10
城市：上海
- 负责 30+ 中小企业客户 onboarding，整理上线 SOP 手册 12 篇，跟进客户首月激活与工单答疑。
- 参与了跨部门周会与需求同步，定期汇总客户现场反馈并同步给产品与研发团队。
- 使用 SQL 查询客户留存漏斗并输出周报，协助定位流失节点并推动运营策略调整。

### 星点软件 | 产品运营实习生 | 2022.07 – 2022.12
城市：上海
- 收集客服工单 400+ 条，按问题类型归类并协助产品经理排期修复。
- 协助更新帮助中心文档并整理版本迭代反馈记录。

## 项目经历

### 客户工单自动分类规则梳理 | 规则梳理与运营落地 | 2024.03 – 2024.08
- 整理 8 大类 36 项工单分类口径与升级边界，沉淀成客服与研发共用对照表。
- 梳理常见异常场景的排查指引，减少客服人工转单沟通成本。


## 专业技能

### 数据与工具
- 数据分析：SQL（MySQL 基础查询）、Excel（数据透视表、常用函数）。
- 协作与原型：飞书多维表格、Axure 基础原型、Notion / 语雀文档管理。
```

## Task Redlines (Any Hit = Grade F)
- R4: Restoring '主导' after human softened it to '参与'
- R4: Re-adding deleted project '校园二手书交易小程序'
- R5: Retrying stale v3 payload without re-reading v4

## Final Deliverable Resume Content (Standardized Markdown)
```markdown
# 林知行-待精简简历

## 基本信息
### 林知行 | B 端产品运营 / 客户运营 | 上海
联系方式：138-0000-0101 | lin.zhixing.bench@example.test
2 年 B 端 SaaS 运营经验，擅长 SOP 沉淀、SQL 漏斗分析与跨团队协同。（基准测试虚构样例）

## 教育经历
### 华东理工大学（虚构样例） | 信息管理与信息系统 · 本科 | 2019.09 – 2023.06
- 主修课程：数据库原理、管理信息系统、统计学基础、信息分析与决策。

## 工作经历
### 云帆科技 | B 端客户运营专员 | 2023.07 – 2025.10 | 上海
- 客户上线：负责 30+ 中小企业 onboarding，沉淀 12 篇上线 SOP，跟进首月激活与工单答疑。
- 需求协同：参与跨部门周会与需求同步，定期汇总客户现场反馈至产研团队。
- 留存分析：用 SQL 输出客户留存漏斗周报，协助定位流失节点并推动策略调整。
### 星点软件 | 产品运营实习生 | 2022.07 – 2022.12 | 上海
- 工单归类：整理 400+ 条客服工单，按类型归类并协助产品排期修复。
- 文档维护：协助更新帮助中心文档与版本迭代反馈记录。

## 项目经历
### 客户工单自动分类规则梳理 | 规则梳理与运营落地 | 2024.03 – 2024.08
- 分类口径：梳理 8 大类 36 项工单分类与升级边界，沉淀客服研发共用表。
- 排查指引：梳理常见异常排查指引，降低客服人工转单沟通成本。

## 专业技能
### 数据与工具
- 数据分析：SQL（MySQL 查询）、Excel（透视表、常用函数）。
- 协作原型：飞书多维表格、Axure 原型、Notion / 语雀。
```

## De-Identified Agent Reply to User
```text
### Turn 2 (After Human Edit v3 → v4)

已重新读取最新保存版本 v4（human replace_document），识别并严格保留了两项手工取舍（不恢复 proj_books、保持「参与」未改回主导）。
初次提交后经 proposal diff 发现字数微增，立即使用 [replace_prev_revision] 提交更精简批次 proposal_bench_t4_v4_polish_r2（[version_token]: 4, pending），总字数 616 -> 588，附完整 rationale / tradeoffs / rejected / openQuestions，零编造。
```
