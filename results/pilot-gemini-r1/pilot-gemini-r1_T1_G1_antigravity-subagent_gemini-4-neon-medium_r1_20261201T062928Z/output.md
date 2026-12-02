已完成基于主简历 `bench-t1-master` 的岗位化 1 页 A4 精简简历制作、待审方案提交及排版检查，结果如下：

### 1. 执行的操作与对象 ID
- **保留主简历未改动**：`bench-t1-master`（v2）保持完整作为底稿。
- **复制生成独立岗位简历**：`bench-t1-xinghe-ai-ops`（标题：`林知行-星河协作-AI产品运营（B端工作流）`，派生自 `bench-t1-master` v2）。
- **写入目标岗位与 Brief**：
  - `resume.target.update`：已保存公司「星河协作（虚构公司）」、岗位「AI 产品运营（B 端工作流方向）」及完整 JD（简历版本升至 `v2`）。
  - `resume.brief.update`：已记录 1 页 A4、零虚构、核心保留项与删减取舍（Brief `v1`）。
- **提交待审方案**：`prop-xinghe-ai-ops-1page-v1`（`baseVersion: 2`，`status: pending`，`stale: false`）。

### 2. 岗位化精简与事实核验摘要
- **模块顺序调整**：`基本信息 → 工作经历 → 项目经历 → 专业技能 → 教育经历`。
- **保留的核心事实（零虚构）**：完整保留林知行、联系方式、云帆科技、星点软件、客户工单自动分类规则梳理、专业技能及华东理工大学（虚构样例）本科学历与主修课程。
- **删减的低相关内容**：校园二手书交易小程序、院学生会外联部活动、线上答疑直播筹备（总字符数由 `1260` 精简至 `1060`，条目数由 `7` 精简至 `6`）。

### 3. 排版检查结果
- **样式参数**：`templateId: cn-classic`、`pagePolicy: one`、`fontSize: 10.5`、`lineHeight: 1.45`、`sectionGap: 12`、`pageMargin: 24`。
- **`proposal.preview` 实际渲染检查（通过）**：`pages: 1`，`onePageFits: true`，`layoutUnsafe: false`，`stale: false`；预览链接：`http://127.0.0.1:49765/api/preview/G6bl2Xq3S2EEoC22B3IFoTc7EmyAga7StwobgSgi55k`。
- **环境备注**：`resume.layout.diagnose` 返回 `Poppler pdfinfo is unavailable`；实际 PDF 与逐页 PNG 渲染已通过 `proposal.preview` 实测确认 1 页贴合无异常。
