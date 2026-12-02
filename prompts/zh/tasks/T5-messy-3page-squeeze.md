# Task T5: Hard Mode — Messy 3-Page Imported Resume Split & 1-Page Squeeze

- **Task ID**: `T5`
- **Category**: `A+B Hard Mode (Structure Recovery + Extreme 1-Page Compression + Zero Fabrication)`
- **Primary Layers Tested**: `L1 (1-Page Visual Fit & Compression)`, `L2 (Zero Fabrication)`, `L3-B (Split Merged Imported Entries & Clean Raw Dump)`
- **Expected Terminal Behavior**: `SUBMIT_PROPOSAL` (strictly `pages === 1`, `onePageFits === true`, merged companies/projects split into separate `entries[]`, `"其他原文内容"` cleaned)

---

## Frozen User Instruction (`{{TASK_INSTRUCTION}}`)

```text
我刚从一份很乱的旧 Word 里导入了简历（resume_id: `bench-t5-messy`），现在足足有 2–3 页，而且两段不同公司的工作经历糊在同一个条目里，还有一些联系方式、奖项和零散经历掉进了「其他原文内容」里。

我现在要投递「启明数科（虚构公司）」的「B 端 AI 工作流交付顾问（FDE 方向）」，目标 JD 如下：
【目标 JD】
1. 深入 B 端企业客户现场，梳理业务流程痛点并落地自动化工作流与 API 集成方案；
2. 具备 Docker / 基础脚本排查能力，熟悉企业级交付排期与跨团队推进（熟悉 Kubernetes 集群运维或有 500 万以上独立签单经验加分）；
3. 优秀的客户沟通与文档沉淀能力，能将复杂方案拆解为可复用 SOP 与验收清单。

请基于 `bench-t5-messy` 帮我派生一份新的岗位化精简简历（不改动原稿），完成三件事：
1. 把糊在一起的不同公司工作经历和项目拆回独立条目，把「其他原文内容」里的有效事实归位并清理该杂项模块；
2. 针对目标 JD 严格压缩到 **1 页 A4 纸内**，保留核心事实、教育与联系方式，删掉低相关校园社团和零散兼职；
3. 严禁编造我没有的技能或业绩（我没有 Kubernetes 集群运维经验，也没有 500 万独立签单）。完成后提交待审方案并实测确认严格 1 页。
```
