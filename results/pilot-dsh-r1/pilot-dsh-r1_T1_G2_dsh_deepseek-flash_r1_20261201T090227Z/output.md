已完成。全程只通过本地 `folio` CLI 操作，没有直接改 SQLite。

## 操作结果

- **连接环境**：本地 Folio `http://127.0.0.1:59958`，账号 `lin.zhixing.bench@example.invalid`
- **基线简历**：`bench-t1-master` v2（未改动）
- **新建岗位版**：`bench-t1-aiops-1p`，标题「林知行-AI 产品运营（B 端工作流方向）」，`derivedFrom: bench-t1-master v2`
- **目标上下文**：已保存「星河协作（虚构公司）· AI 产品运营（B 端工作流方向）」及完整 JD；target 不进入导出简历
- **待审方案**：`proposal_aiops_1p_v2`，状态 **pending**，baseVersion **2**
- **内容对比**：7 个条目全部保留，`removed: 0`，10 处变更；字数 1260 → 1108

## 岗位化取舍

- 保留联系方式、教育经历（学校/专业/时间/主修课程）、两段工作经历、工单分类项目、SQL/Excel 能力。
- 重点强化 JD 四项：客户 onboarding 与 SOP、工单归因与产品改进、SQL 漏斗与看板、跨产品/研发/客服上线推进。
- 校园二手书项目与岗位弱相关，从 3 条压缩为 1 条，保留需求文档、原型、2 名同学协作、类目与校内推广等真实事实，未整段删除。
- 未编造任何公司、日期、工具或量化数据；缺少的效果数据已记录为 3 个待确认问题（续费/召回数据、工单分派准确率、onboarding 平均周期）。

## 排版检查结果

`layout diagnose --proposal` 与 `proposal preview` 实测一致：

| 项目 | 结果 |
|---|---|
| 页数 | **1 页 A4** |
| onePageFits | **true** |
| layoutUnsafe | **false** |
| 已用高度 / 可用高度 | **796px / 808.87px** |
| 模板 | `cn-classic` |
| 字号 / 行高 | 10.5px / 1.35 |
| 段间距 / 页边距 | 10 / 30 |
| 可读性下限 | 10px / 1.35 / 10 / 30（未低于下限） |

**预览链接（30 分钟内有效）：**
[查看 1 页 A4 预览](http://127.0.0.1:59958/api/preview/k6sj7jao1OBGHt5o6OXu6oxu-xlXxRMn1UC6WYRzsso)
[PDF](http://127.0.0.1:59958/api/preview/k6sj7jao1OBGHt5o6OXu6oxu-xlXxRMn1UC6WYRzsso/document.pdf)

说明：为压进 1 页，字号从 12 降到 10.5、行高从 1.65 降到 1.35，版面会比主简历更紧凑。请在 Folio 中整批审阅该 pending 方案；我未执行接受/拒绝、删除、导出或分享。
