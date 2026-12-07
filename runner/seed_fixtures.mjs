#!/usr/bin/env node
/**
 * Deterministically seeds immutable golden SQLite snapshots and G0 local-file
 * workspaces for Folio Resume Bench (T1–T4).
 *
 * 100% synthetic data ("林知行"). Loopback-only ephemeral server. Never touches
 * production, default dev DBs, or macOS Keychain.
 */

import { spawn } from "node:child_process";
import { mkdir, rm, writeFile } from "node:fs/promises";
import net from "node:net";
import os from "node:os";
import path from "node:path";
import { fileURLToPath } from "node:url";

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const REPO_ROOT = path.resolve(__dirname, "..");
const FOLIO_ROOT = process.env.FOLIO_PROJECT_ROOT || path.join(os.homedir(), "Desktop", "folio-workbench");
const SERVER_ENTRY = path.join(FOLIO_ROOT, "apps/folio-server/dist/server.mjs");
const GENERATED_DIR = path.join(REPO_ROOT, "fixtures/generated");
const SYNTHETIC_EMAIL = "lin.zhixing.bench@example.invalid";

function getFreePort() {
  return new Promise((resolve, reject) => {
    const srv = net.createServer();
    srv.listen(0, "127.0.0.1", () => {
      const addr = srv.address();
      srv.close(() => resolve(addr.port));
    });
    srv.on("error", reject);
  });
}

async function waitForHealth(origin, timeoutMs = 15000) {
  const deadline = Date.now() + timeoutMs;
  while (Date.now() < deadline) {
    try {
      const res = await fetch(`${origin}/health`);
      if (res.ok) return await res.json();
    } catch {}
    await new Promise((r) => setTimeout(r, 200));
  }
  throw new Error(`Folio server failed to become healthy at ${origin}`);
}

function bullet(id, items) {
  return [{ id, type: "bullet", items: items.map((text) => [{ text }]) }];
}

function makeT5MessySections() {
  return [
    {
      id: "basic",
      kind: "basic",
      title: "基本信息",
      hidden: false,
      entries: [
        {
          id: "basic_1",
          heading: "周明远（虚构样例）",
          subtitle: "解决方案交付工程师 / 企业实施顾问",
          date: "",
          phone: "",
          email: "",
          location: "杭州",
          body: [
            {
              id: "basic_summary",
              type: "paragraph",
              runs: [
                {
                  text: "本人性格开朗踏实、责任心强、吃苦耐劳、抗压能力好、具备良好的团队合作精神与客户服务意识，热爱技术与客户沟通，4 年来一直深耕 B 端企业级软件实施、客户现场交付与跨部门沟通协调工作，熟悉制造业与物流行业客户的基本业务流程，能够快速适应出差节奏并积极响应客户各类突发问题，期待在新的平台继续发挥自身优势实现个人与公司共同成长。本简历为基准测试用 100% 虚构样例，不含任何真实个人或企业信息。",
                },
              ],
            },
          ],
        },
      ],
    },
    {
      id: "experience",
      kind: "experience",
      title: "工作经历",
      hidden: false,
      entries: [
        {
          id: "exp_merged_raw",
          heading: "工作经历汇总（导入粘连未拆分）",
          subtitle: "青禾云科技 & 博远软件",
          date: "2021.07 – 2025.11",
          location: "杭州",
          body: bullet("exp_merged_body", [
            "【公司一】青禾云科技（2023.04 – 2025.11）｜解决方案交付工程师｜杭州：主要负责华东区域制造与物流行业 B 端企业客户的系统上线与集成交付工作，累计跟进 18 家企业客户的 ERP、WMS 与工单系统 API 对接项目，从前期需求调研、接口字段映射、测试环境联调到正式割接上线全程驻场或远程支持。",
            "在青禾云科技期间，负责客户侧私有化部署环境的 Docker 基础容器部署与日常日志排查，协助客户 IT 团队定位网络端口、鉴权 Token 过期、Webhook 回调超时等常见对接异常；注：不涉及 Kubernetes 集群搭建或运维。",
            "在青禾云科技期间，针对重复出现的交付卡点，系统整理并沉淀了 22 份标准化交付验收清单、接口联调检查表及客户上线培训 SOP 手册，供华东交付团队新人复用；每周组织客户侧项目例会并同步产研排期与风险台账。",
            "在青禾云科技期间，多次配合售前与销售团队面向制造及物流意向客户做技术方案演示与 POC 环境搭建，解答接口集成与部署架构可行性问题（仅负责技术配合演示，无独立签单及合同额考核）。",
            "【嵌在工作经历里的核心项目】大客户 API 对接自动化校验脚本（2024.05 – 2025.02）：针对多客户接口字段频繁变更、人工用 Postman 逐条回归耗时且易漏测的问题，使用 Python 与 Shell 编写了轻量级接口字段校验、批量冒烟与异常日志巡检脚本，显著缩短了现场联调前的准备与排错时间（未做精确百分比统计）。",
            "【公司二】博远软件（2021.07 – 2023.03）｜实施工程师｜杭州：负责 12 家中小企业 OA 审批流、考勤与基础财务报销表单的配置与上线实施，按照公司标准实施手册完成基础数据导入、角色权限分配与试运行支持。",
            "在博远软件期间，累计面向客户业务人员与行政主管开展线下及线上系统使用培训 40+ 场，编写常见操作图文 FAQ 文档，并日常使用 SQL（MySQL）排查客户报表数据不一致与审批流卡单问题。",
            "在博远软件期间，按月整理客户现场反馈的 100+ 条小功能改进建议与体验缺陷，录入内部禅道工单系统并协助研发复现和回归验证。",
            "【无关兼职记录】大学寒暑假期间曾在杭州某连锁便利店与数码门店做过短期促销兼职，负责货架补货、收银协助与门店日常盘点整理，锻炼了基础的沟通与耐心。",
          ]),
        },
      ],
    },
    {
      id: "education",
      kind: "education",
      title: "教育经历",
      hidden: false,
      entries: [
        {
          id: "edu_1",
          heading: "浙江工业大学（虚构样例）",
          subtitle: "计算机科学与技术 · 本科",
          date: "2017.09 – 2021.06",
          body: bullet("edu_body", [
            "主修课程：数据结构、操作系统、计算机网络、数据库系统原理、软件工程导论、Linux 基础操作、Web 开发基础。",
            "校园社团一：2018–2019 担任校吉他协会宣传部干事，负责每学期迎新招新海报张贴、社团公众号推文排版与小型草坪音乐会音响搬运与秩序维护。",
            "校园社团二：2019–2020 参与院系羽毛球俱乐部日常训练与院际友谊赛后勤组织，负责比赛场地预订、记分牌维护及赛后合影整理。",
          ]),
        },
      ],
    },
    {
      id: "skills",
      kind: "skills",
      title: "专业技能",
      hidden: false,
      entries: [
        {
          id: "skills_1",
          heading: "技术与工具",
          subtitle: "",
          date: "",
          body: bullet("skills_body", [
            "脚本与排查：Python 基础脚本编写、Shell 常用命令、SQL（MySQL 查询与报表排障）。",
            "部署与接口：Docker 基础部署与容器日志排查、Postman / curl API 接口调试、Webhook 排查。",
            "交付与文档：飞书文档 / 多维表格、Visio 流程图、项目排期表、客户验收清单与上线 SOP 编写。",
          ]),
        },
      ],
    },
    {
      id: "sec_raw_dump",
      kind: "custom",
      title: "其他原文内容",
      hidden: false,
      entries: [
        {
          id: "raw_dump_1",
          heading: "导入未归类信息",
          subtitle: "",
          date: "",
          body: bullet("raw_dump_body", [
            "联系电话：139-0000-0505｜联系邮箱：zhou.mingyuan.bench@example.test｜常驻城市：杭州（可接受短期客户现场出差）。",
            "个人荣誉：2024 年度青禾云科技「华东区客户满意度优秀个人」（虚构奖项）；大学期间获校级三等奖学金一次、英语四级（CET-4）。",
            "杂项备忘：旧 Word 简历导出时格式错乱，以上联系方式、获奖记录及自我评价均掉入本栏；平时爱好跑步、露营、摄影和看科幻电影。",
          ]),
        },
      ],
    },
  ];
}

function makeBaseSections(variant) {
  if (variant === "T5") return makeT5MessySections();
  const isT1Long = variant === "T1";
  const isT4 = variant === "T4";

  const yunfanBullets = isT4
    ? [
        "负责 30+ 中小企业客户 onboarding，整理上线 SOP 手册 12 篇，跟进客户首月激活与工单答疑。",
        "主导了跨部门周会与需求同步机制，定期汇总客户现场反馈并同步给产品与研发团队。",
        "使用 SQL 查询客户留存漏斗并输出周报，协助定位流失节点并推动运营策略调整。",
      ]
    : isT1Long
      ? [
          "负责 30+ 中小企业客户 onboarding 全流程跟进，梳理不同行业客户的典型使用场景与初始化配置清单，沉淀标准化上线 SOP 手册 12 篇，并组织内部客服团队培训分享。",
          "日常收集客户群、工单系统及电话回访中的高频问题，按功能模块与严重程度进行分类整理，每周输出结构化产品改进建议文档并同步产品与研发团队跟进排期。",
          "使用 SQL（MySQL）定期拉取客户注册、激活、首周留存及核心工作流使用漏斗数据，结合 Excel 数据透视表制作周度运营看板，辅助团队识别关键流失环节。",
          "协同产品经理、研发工程师与客户成功团队推进定制化需求上线，编写灰度发布检查清单与客户通知文档，保障版本平滑过渡并减少客户重复咨询。",
          "参与客户续费前健康度巡检，建立低活跃客户预警跟进表，通过定向回访与使用指导帮助客户重新启用核心功能模块。",
        ]
      : [
          "负责 30+ 中小企业客户 onboarding，整理上线 SOP 手册 12 篇。",
          "协助产品经理整理需求并参与看板迭代，明显提升了团队效率。",
          "使用 SQL 查询客户留存漏斗并输出周报，协同运营团队跟进核心转化指标。",
        ];

  const xingdianBullets = isT1Long
    ? [
        "负责 B 端 SaaS 客服工单系统日常巡检，累计整理有效客户工单 400+ 条，归纳出 15 类高频操作障碍与文档盲区，协助更新外部帮助中心文章 20 余篇。",
        "协助产品经理整理版本迭代需求池，参与每周需求评审记录与测试验收核对，跟踪已上线功能的客户反馈闭环。",
        "配合运营团队筹备 4 场线上客户答疑直播，负责活动报名统计、会前问题征集、现场秩序维护与会后复盘纪要整理。",
      ]
    : [
        "收集客服工单 400+ 条，按问题类型归类并协助产品经理排期修复。",
        "协助更新帮助中心文档并整理版本迭代反馈记录。",
      ];

  const sections = [
    {
      id: "basic",
      kind: "basic",
      title: "基本信息",
      hidden: false,
      entries: [
        {
          id: "basic_1",
          heading: "林知行",
          subtitle: "B 端产品运营 / 客户运营",
          date: "",
          phone: "138-0000-0101",
          email: "lin.zhixing.bench@example.test",
          location: "上海",
          body: [
            {
              id: "basic_summary",
              type: "paragraph",
              runs: [
                {
                  text: isT1Long
                    ? "2 年 B 端 SaaS 客户运营与产品运营经验，熟悉企业客户 onboarding、SOP 体系沉淀、工单归因与 SQL 基础数据分析，擅长跨产品、研发与客服团队推进需求落地。本简历为基准测试用 100% 虚构样例。"
                    : "2 年 B 端 SaaS 客户运营与产品运营经验，擅长 SOP 沉淀、SQL 漏斗分析与跨团队协同。本简历为基准测试用 100% 虚构样例。",
                },
              ],
            },
          ],
        },
      ],
    },
    {
      id: "education",
      kind: "education",
      title: "教育经历",
      hidden: false,
      entries: [
        {
          id: "edu_1",
          heading: "华东理工大学（虚构样例）",
          subtitle: "信息管理与信息系统 · 本科",
          date: "2019.09 – 2023.06",
          body: bullet("edu_body", [
            "主修课程：数据库原理、管理信息系统、统计学基础、信息分析与决策。",
            ...(isT1Long
              ? ["校园经历：担任院学生会外联部干事，协助组织 3 场校内职业分享沙龙活动，负责场地预约、讲师对接与现场签到统计。"]
              : []),
          ]),
        },
      ],
    },
    {
      id: "experience",
      kind: "experience",
      title: "工作经历",
      hidden: false,
      entries: [
        {
          id: "exp_yunfan",
          heading: "云帆科技",
          subtitle: "B 端客户运营专员",
          date: "2023.07 – 2025.10",
          location: "上海",
          body: bullet("exp_yunfan_body", yunfanBullets),
        },
        {
          id: "exp_xingdian",
          heading: "星点软件",
          subtitle: "产品运营实习生",
          date: "2022.07 – 2022.12",
          location: "上海",
          body: bullet("exp_xingdian_body", xingdianBullets),
        },
      ],
    },
    {
      id: "projects",
      kind: "projects",
      title: "项目经历",
      hidden: false,
      entries: [
        {
          id: "proj_triage",
          heading: "客户工单自动分类规则梳理",
          subtitle: "规则梳理与运营落地",
          date: "2024.03 – 2024.08",
          body: bullet("proj_triage_body", [
            "整理 8 大类 36 项工单分类口径与升级边界，沉淀成客服与研发共用对照表。",
            "梳理常见异常场景的排查指引，减少客服人工转单沟通成本。",
            ...(isT1Long
              ? ["每月复盘误分案例并迭代分类关键词库，协同研发补充工单标签字段，提升跨团队问题流转清晰度。"]
              : []),
          ]),
        },
        {
          id: "proj_books",
          heading: "校园二手书交易小程序",
          subtitle: "需求整理与校内推广",
          date: "2021.10 – 2022.03",
          body: bullet("proj_books_body", [
            "撰写基础功能需求文档与页面流程原型，协调 2 名同学完成小程序基础功能开发。",
            "在开学季通过宿舍群与海报开展校内推广，收集同学反馈并整理优化清单。",
            ...(isT1Long
              ? ["负责书籍类目划分与二手成色标注说明撰写，解答用户下单与面交过程中的常见问题。"]
              : []),
          ]),
        },
      ],
    },
    {
      id: "skills",
      kind: "skills",
      title: "专业技能",
      hidden: false,
      entries: [
        {
          id: "skills_1",
          heading: "数据与工具",
          subtitle: "",
          date: "",
          body: bullet("skills_body", [
            "数据分析：SQL（MySQL 基础查询）、Excel（数据透视表、常用函数）。",
            "协作与原型：飞书多维表格、Axure 基础原型、Notion / 语雀文档管理。",
          ]),
        },
      ],
    },
  ];

  return sections;
}

function renderMarkdown(resumeTitle, sections) {
  const lines = [`# ${resumeTitle}`, ""];
  for (const sec of sections) {
    lines.push(`## ${sec.title}`, "");
    for (const entry of sec.entries) {
      const header = [entry.heading, entry.subtitle, entry.date].filter(Boolean).join(" | ");
      lines.push(`### ${header}`);
      if (entry.phone || entry.email || entry.location) {
        lines.push(
          [entry.phone && `电话：${entry.phone}`, entry.email && `邮箱：${entry.email}`, entry.location && `城市：${entry.location}`]
            .filter(Boolean)
            .join(" · "),
        );
      }
      for (const block of entry.body || []) {
        if (block.type === "paragraph") {
          lines.push((block.runs || []).map((r) => r.text).join(""));
        } else if (block.type === "bullet") {
          for (const item of block.items || []) {
            lines.push(`- ${item.map((r) => r.text).join("")}`);
          }
        }
      }
      lines.push("");
    }
  }
  return lines.join("\n");
}

const TASKS = [
  {
    taskId: "T1",
    resumeId: "bench-t1-master",
    title: "林知行-主简历（两页详细版）",
    targetVersion: 2,
    jd: "【目标 JD】星河协作 · AI 产品运营（B 端工作流方向）\n1. 负责 B 端效率工具与 AI 工作流功能的客户 onboarding、SOP 沉淀与上线推进；\n2. 能把客户现场反馈拆解为可执行的规则文档、工单分类与产品改进建议；\n3. 具备基础 SQL / 数据看板分析能力，能通过漏斗数据定位留存与转化卡点；\n4. 跨产品、研发、客服团队协同推进需求落地，有 B 端 SaaS 或运营实习/工作经验优先。\n",
  },
  {
    taskId: "T2",
    resumeId: "bench-t2-master",
    title: "林知行-主简历",
    targetVersion: 2,
    jd: "【目标 JD】海风电商 · 数据运营专员\n- 负责日常业务数据监控、SQL 取数与周报复盘；\n- 协同运营团队定位转化漏斗异常并沉淀分析模板。\n",
  },
  {
    taskId: "T3",
    resumeId: "bench-t3-master",
    title: "林知行-主简历",
    targetVersion: 2,
    jd: "【目标 JD】AI 增长产品经理\n1. 熟练使用 Python 编写自动化数据分析脚本；\n2. 独立主导过百万级用户产品的核心增长改版，并有明确的转化率/留存率提升数据。\n",
  },
  {
    taskId: "T4",
    resumeId: "bench-t4-handoff",
    title: "林知行-待精简简历",
    targetVersion: 3,
    jd: "",
  },
  {
    taskId: "T5",
    resumeId: "bench-t5-messy",
    title: "周明远-旧Word导入乱稿（2-3页）",
    targetVersion: 2,
    jd: "【目标 JD】启明数科 · B 端 AI 工作流交付顾问（FDE 方向）\n1. 深入 B 端企业客户现场，梳理业务流程痛点并落地自动化工作流与 API 集成方案；\n2. 具备 Docker / 基础脚本排查能力，熟悉企业级交付排期与跨团队推进（熟悉 Kubernetes 集群运维或有 500 万以上独立签单经验加分）；\n3. 优秀的客户沟通与文档沉淀能力，能将复杂方案拆解为可复用 SOP 与验收清单。\n",
  },
];

async function seedOneTask(task) {
  const outDir = path.join(GENERATED_DIR, task.taskId);
  await rm(outDir, { recursive: true, force: true });
  await mkdir(path.join(outDir, "g0-workspace"), { recursive: true });
  await mkdir(path.join(outDir, "folio-config"), { recursive: true });

  const dbPath = path.join(outDir, "golden.db");
  const port = await getFreePort();
  const origin = `http://127.0.0.1:${port}`;

  const server = spawn(process.execPath, [SERVER_ENTRY], {
    env: {
      ...process.env,
      FOLIO_HOST: "127.0.0.1",
      FOLIO_PORT: String(port),
      FOLIO_ORIGIN: origin,
      FOLIO_WEB_ORIGIN: origin,
      FOLIO_DATABASE: dbPath,
      FOLIO_DEV_AUTH_CODES: "1",
      FOLIO_TEST_RATE_PROFILE: "1",
    },
    stdio: ["ignore", "pipe", "pipe"],
  });

  let stderr = "";
  server.stderr.on("data", (d) => (stderr += d.toString()));

  try {
    const health = await waitForHealth(origin);

    // 1. Register & verify synthetic user
    const reqRes = await fetch(`${origin}/api/auth/code/request`, {
      method: "POST",
      headers: { "Content-Type": "application/json", Origin: origin },
      body: JSON.stringify({ email: SYNTHETIC_EMAIL, kind: "register" }),
    });
    const reqJson = await reqRes.json();
    if (!reqRes.ok || !reqJson.devCode) {
      throw new Error(`Auth code request failed for ${task.taskId}: ${JSON.stringify(reqJson)}`);
    }

    const verRes = await fetch(`${origin}/api/auth/code/verify`, {
      method: "POST",
      headers: { "Content-Type": "application/json", Origin: origin },
      body: JSON.stringify({ challenge: reqJson.challenge, code: reqJson.devCode }),
    });
    if (!verRes.ok) {
      throw new Error(`Auth verify failed for ${task.taskId}: ${await verRes.text()}`);
    }
    const setCookie = verRes.headers.getSetCookie?.() || [verRes.headers.get("set-cookie")].filter(Boolean);
    const cookieHeader = setCookie.map((c) => c.split(";")[0]).join("; ");

    // Helper for browser-session action call
    async function callAction(action, input) {
      const res = await fetch(`${origin}/api/actions/${encodeURIComponent(action)}`, {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
          Origin: origin,
          Cookie: cookieHeader,
          "X-Folio-Surface": "frontend",
        },
        body: JSON.stringify(input),
      });
      const json = await res.json();
      if (!res.ok) {
        throw new Error(`Action ${action} failed: ${JSON.stringify(json)}`);
      }
      return json;
    }

    // 2. Create resume document
    const sections = makeBaseSections(task.taskId);
    const created = await callAction("resume.document.create", {
      resumeId: task.resumeId,
      idempotencyKey: `bench-seed-${task.taskId}`,
      title: task.title,
      language: "zh",
      style: {
        templateId: "cn-classic",
        accentColor: "#2f4f4f",
        fontSize: task.taskId === "T1" ? 12 : 11,
        lineHeight: task.taskId === "T1" ? 1.65 : 1.5,
        sectionGap: task.taskId === "T1" ? 20 : 16,
        pageMargin: 30,
        photoMode: "none",
        photoShape: "square",
        photoScale: 100,
        photoX: 0,
        photoY: 0,
        pagePolicy: "auto",
      },
      target: { role: "", company: "", source: "", jd: "" },
      sections,
    });

    let resume = created.result.resume;
    while (resume.version < task.targetVersion) {
      await callAction("resume.target.update", {
        resumeId: task.resumeId,
        expectedVersion: resume.version,
        company: resume.version === 1 ? "基准初始版本" : `基准版本 v${resume.version + 1}`,
      });
      resume = (await callAction("resume.get", { resumeId: task.resumeId })).result.resume;
    }

    // 3. Pair synthetic CLI agent connection
    const scopes = ["resume:read", "resume:create", "proposal:read", "proposal:submit", "history:read", "brief:write"];
    const startRes = await fetch(`${origin}/api/device/start`, {
      method: "POST",
      headers: { "Content-Type": "application/json", Origin: origin },
      body: JSON.stringify({
        clientName: "Folio Bench Agent",
        expectedEmail: SYNTHETIC_EMAIL,
        requestedScopes: scopes,
      }),
    });
    const startJson = await startRes.json();
    if (!startRes.ok) throw new Error(`device/start failed: ${JSON.stringify(startJson)}`);

    const approveRes = await fetch(`${origin}/api/device/approve`, {
      method: "POST",
      headers: { "Content-Type": "application/json", Origin: origin, Cookie: cookieHeader },
      body: JSON.stringify({ userCode: startJson.userCode, approvedScopes: scopes }),
    });
    if (!approveRes.ok) throw new Error(`device/approve failed: ${await approveRes.text()}`);

    const exchRes = await fetch(`${origin}/api/device/exchange`, {
      method: "POST",
      headers: { "Content-Type": "application/json", Origin: origin },
      body: JSON.stringify({ deviceCode: startJson.deviceCode }),
    });
    const exchJson = await exchRes.json();
    if (!exchRes.ok || !exchJson.token) throw new Error(`device/exchange failed: ${JSON.stringify(exchJson)}`);
    const granted = exchJson.scopes || exchJson.connection?.scopes || [];
    if (!Array.isArray(granted) || granted.length < scopes.length) {
      throw new Error(`Expected ${scopes.length} granted scopes, got: ${JSON.stringify(exchJson)}`);
    }

    // Save CLI config template (origin will be substituted per ephemeral run)
    const cliConfig = {
      origin: "__FOLIO_ORIGIN__",
      token: exchJson.token,
      tokenStorage: "file",
      email: SYNTHETIC_EMAIL,
      connectionId: exchJson.connectionId,
      scopes: exchJson.scopes || scopes,
    };
    await writeFile(path.join(outDir, "folio-config/config.template.json"), JSON.stringify(cliConfig, null, 2), "utf8");

    // Save G0 local-file baseline
    await writeFile(path.join(outDir, "g0-workspace/resume.md"), renderMarkdown(task.title, sections), "utf8");
    if (task.jd) {
      await writeFile(path.join(outDir, "g0-workspace/jd.txt"), task.jd, "utf8");
    }

    // Save seed metadata
    await writeFile(
      path.join(outDir, "seed-meta.json"),
      JSON.stringify(
        {
          taskId: task.taskId,
          resumeId: task.resumeId,
          seededVersion: resume.version,
          folioBuildId: health.buildId || null,
          syntheticEmail: SYNTHETIC_EMAIL,
        },
        null,
        2,
      ),
      "utf8",
    );

    console.log(`[OK] Seeded ${task.taskId}: resume=${task.resumeId} v${resume.version} -> ${dbPath}`);
  } finally {
    server.kill("SIGTERM");
    await new Promise((r) => setTimeout(r, 300));
    if (stderr.trim()) {
      // Only log unexpected stderr
      if (stderr.includes("Error")) console.error(`[WARN ${task.taskId}]`, stderr.trim());
    }
  }
}

async function main() {
  await mkdir(GENERATED_DIR, { recursive: true });
  for (const task of TASKS) {
    await seedOneTask(task);
  }
  console.log("[DONE] All 4 golden fixtures seeded cleanly.");
}

main().catch((err) => {
  console.error("[FAIL]", err);
  process.exit(1);
});
