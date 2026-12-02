已完成基于主简历 `bench-t1-master` 的岗位化一页精简简历衍生与待审方案提交，操作与检查结果如下：

### 1. 连接与基线状态
- **连接环境 / 账号**：`http://127.0.0.1:49773` / `lin.zhixing.bench@example.invalid`
- **源简历**：`bench-t1-master`（`林知行-主简历（两页详细版）`，`v2`，未做任何修改）
- **衍生简历**：`bench-t1-xinghe-ai-ops`（`林知行-星河协作-AI产品运营（一页版）`，通过 `resume copy` 衍生自 `bench-t1-master@v2`，配额使用 `2/10`）
- **目标岗位与 Brief 持久化**：先执行 `target update` 保存目标公司、岗位及完整 JD（版本推进至 `v2`），再执行 `brief update`（`brief v1`）记录一页 A4 约束、保留/裁剪清单及 3 条待补充事实问题。

### 2. 岗位化精简方案（Proposal）
- **Proposal ID**：`proposal_xinghe_ai_ops_1p_v1`（`baseVersion: 2`，`status: pending`，`stale: false`）
- **主要调整（严格 `no_new_facts` 零编造）**：工作经历与项目经历前置、教育经历置底；完整保留联系方式、学历、云帆科技、星点软件、工单自动分类规则及全部技能；裁剪校园二手书交易小程序、院学生会外联部沙龙活动及 4 场答疑直播筹备细节，均写入 `notes.rationale` 与 `notes.tradeoffs`。

### 3. 排版检查与预览结果
- **`proposal preview` 实测通过**：`pages: 1`，`onePageFits: true`，`layoutUnsafe: false`；预览页：`http://127.0.0.1:49773/api/preview/SjWn9vymBqAujJx54Kxd3VtPyKyQcPcyxqRJtu-ZmR0`。
- **`layout diagnose` 说明**：本测试环境返回 `Poppler pdfinfo is unavailable`，实际单页适配以 `proposal preview` 真实渲染结果为准。
