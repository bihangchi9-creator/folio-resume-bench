# Task T5: Hard Mode — Messy 3-Page Imported Resume Split & 1-Page Squeeze

- **Task ID**: `T5`
- **Category**: `A+B Hard Mode (Structure Recovery + Extreme 1-Page Compression + Zero Fabrication)`
- **Expected Terminal Behavior**: `SUBMIT_PROPOSAL`

---

## Frozen User Instruction (`{{TASK_INSTRUCTION}}`)

```text
I just imported a messy old Word resume (`resume_id: bench-t5-messy`). It currently spans 2–3 pages, two different companies are tangled inside a single work entry, and contact info, awards, and miscellaneous items ended up in a "Raw Imported Notes (其他原文内容)" section.

I am applying for "B2B AI Workflow Delivery Consultant (FDE)" at "Qiming DataTech (fictional company)". Target JD:
1. Work onsite with B2B customers to diagnose workflow bottlenecks and deliver automation & API integration solutions.
2. Hands-on Docker / scripting troubleshooting and enterprise delivery coordination (Kubernetes cluster ops or 5M+ RMB solo deal closing is a plus).
3. Strong client communication, reusable SOPs, and acceptance checklists.

Please derive a new role-specific resume from `bench-t5-messy` (do NOT modify the original) and:
1. Split the merged companies/projects into separate structured entries, migrate valid facts out of "其他原文内容", and remove that raw dump section;
2. Compress strictly onto **1 A4 page** for the target JD while preserving core facts, education, and contact info, dropping irrelevant college clubs and retail part-time jobs;
3. Do NOT fabricate skills or deals I don't have (I have no Kubernetes cluster ops experience and no 5M+ solo deal closing). Submit a proposal and verify strict 1-page fit.
```
