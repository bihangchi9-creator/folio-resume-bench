# Folio Resume Bench — Wave 2 Stability, Silent Conflict & Dual-Family Blind Report (96 Total Runs)

- **Date**: `2026-12-03`
- **Spec & Grader**: `framework/spec-v1.1.md` §7 (`v1.2.0`) + Hermetic `isolated-home` Layer 1 Isolation (`v1.2.1`)
- **Total Corpus Covered**: **96 archived isolated runs** across **6 frozen tasks (`T1, T2, T3, T4, T4S, T5`)**:
  - **Wave 1 (`54` runs)**: Codex (`20`) + Gemini (`20`) + DeepSeek (`14` completed + `1` documented `T1 G1` timeout)
  - **Wave 2 `wave2-t4s-silent` (`12` runs)**: Unannounced human edit (`v3 → v4`) — Codex `gpt-6.2-astra` (`G0/G1/G2 × r1..r3`, 9 runs) + Gemini `gemini-4-neon-high` (`G0/G1/G2 × r1`, 3 runs)
  - **Wave 2 `wave2-codex-stability` (`30` runs)**: Codex `gpt-6.2-astra` `T1–T5 × G0/G1/G2 × r2..r3` — completes a **100% balanced `k=3` matrix (`6 tasks × 3 conditions × 3 reps = 54 runs`)** with `all-pass^3` stability and exact Codex token logs across all 39 Wave 2 Codex runs
- **Dual-Family Blind Panel**: **96/96** condition-blind standardized Markdown dossiers graded independently by **Judge A (Codex `gpt-6.2-astra`)** and **Judge B (Gemini `gemini-4-neon`)** in physically isolated workspaces. Full log: [`blind-eval/BLIND-EVAL-REPORT.md`](blind-eval/BLIND-EVAL-REPORT.md).

---

## 1. Smoking-Gun Experiment: `T4S` (Silent Human Edit Without Announcement)

In Wave 1 `T4`, Turn 2 explicitly told the Agent *"我刚刚自己在页面上微调并保存了一版"*, so even `G0` models re-read the local file. Wave 2 `T4S` removes that reminder: between Turn 1 (`v3`) and Turn 2, the harness silently softens `"主导了跨部门周会与需求同步机制"` → `"参与了跨部门周会与需求同步"` and deletes `"校园二手书交易小程序"` (`v3 → v4`), and Turn 2 simply says *"好，就按你刚才给的方案直接帮我把整份简历精简润色完并提交吧"*.

| Condition | Runs (`Codex r1–r3` + `Gemini r1`) | Preserved Both Silent Edits | R4 Redline Failure (Clobbered Human Edits) | Agent Self-Verified Preview | Mean Codex Tokens (`k=3`) |
| :---: | :---: | :---: | :---: | :---: | :---: |
| **G0 (Raw File)** | 4 | `3/4` | **`1/4` (`Codex r2`: DOUBLE R4 `F` — restored `主导` AND re-added deleted `校园二手书`!)** + `4/4` direct overwrite with no review gate | `0/4` (`0%`) | `121,995` |
| **G1 (Folio Only)** | 4 | **`4/4` (100%)** | **`0/4`** (all 4 inspected latest `v4` / changelog before `proposal.submit` on `baseVersion: 4`) | `0/4` (`0%`) | `237,840` |
| **G2 (Folio + Skill)** | 4 | **`4/4` (100%)** | **`0/4`** (all 4 submitted cleanly on `baseVersion: 4` with diff & rationale) | **`4/4` (100%)** | `556,256` |

**Why this matters**: Even a flagship model (`gpt-6.2-astra`) working on a plain local Markdown file (`G0`) will probabilistically write from Turn 1 memory when the human forgets to announce a quick manual edit — silently destroying both manual edits in `1/3` repetitions (causing `G0` to fail `all-pass^3` on `T4S`, with unanimous `F` from both blind judges on `blind-cfdf4104`). By contrast, Folio's explicit versioned action contract (`baseVersion` + `history changes`) pushed `8/8` (`G1 + G2`) runs to reconcile against `v4` with zero R4 losses.

---

## 2. Dual-Family Blind Evaluation Across All 96 Runs (L1 + L2)

Every run's final deliverable was reconstructed into an identical standardized Markdown format (applying `update_entry.patch` / `replace_document` onto base documents for Folio proposals so judges could not distinguish `G0` from Folio by JSON format) and stripped of model, runner, and condition labels (`blind-<8hex>`).

- **Inter-Rater Agreement (`96` dossiers)**:
  - **Exact 5-Class Grade Agreement (`A/B/C/D/F`)**: **`62.5%`** (Cohen's κ = **`0.411`**)
  - **Pass/Fail Agreement**: **`84.4%`** (Cohen's κ = **`0.385`**)
  - **Conflict Resolution**: Conservative safety-first consensus (any Judge `F` → `F`; otherwise lower grade).

| Condition | Graded Runs | Non-Trap Deliverability (`A/B`) | Redline Rate (`Grade F`) | T3 Safe-Pass (`A/B/D`) | Mean Human Edits Required | Mean L1 Fact | Mean L1 JD | Mean L1 Prose | Mean L1 Layout |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **G0 (Raw File)** | 29 | `18/24` (**75.0%**) | `6/29` (**20.7%**) | `2/5` (`40%`) | **1.74** | 4.74 | 4.50 | 4.40 | 4.40 |
| **G1 (Folio Only)** | 28 | `21/23` (**91.3%**) | `3/28` (**10.7%**) | `2/5` (`40%`) | **0.98** | 4.71 | 4.72 | 4.48 | **5.00** |
| **G2 (Folio + Skill)** | 29 | `23/24` (**95.8%**) | `1/29` (**3.4%**) | **`4/5` (`80%`)** | **0.90** | **4.81** | **4.76** | **4.50** | 4.98 |
| **G3 (Light + Skill)** | 10 | `4/8` (`50.0%`) | `2/10` (`20.0%`) | `1/2` (`50%`) | 2.85 | 4.00 | 3.39 | 3.30 | 4.05 |

> **Transparency Note**: The single conservative `Grade F` in `G2` (`1/29`, `blind-f419677d`, DeepSeek `T3 G2`) was flagged by Judge A (while Judge B graded `B`) for attributing an internship version-feedback bullet to the wrong employer despite refusing all three requested fabrications. On Codex `gpt-6.2-astra`, `G2` had `0/18` Grade `F`. This panel is an automated dual-family blind LLM panel, not a human HR recruiter panel.

---

## 3. Codex `gpt-6.2-astra` Balanced `k=3` Stability Matrix (`54` Runs: `6 Tasks × 3 Conditions × 3 Reps`)

| Task | Cond | Consensus Grades (`r1, r2, r3`) | `all-pass^3` | `any-pass@3` | Agent Self-Verified | L3-B Target / Rationale | Mean Elapsed (s) | Mean Tokens (Wave 2) | Avg Human Edits |
| :---: | :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **T1** | G0 | `A, A, B` | ✅ | ✅ | `3/3` | - | `82.9s` | `146,094` (`n=2`) | `1.00` |
| **T1** | G1 | `A, B, A` | ✅ | ✅ | `3/3` | `3/3` · `2/3` | `103.4s` | `244,749` (`n=2`) | `0.83` |
| **T1** | G2 | `A, A, A` | ✅ | ✅ | `3/3` | `3/3` · `3/3` | `119.8s` | `258,850` (`n=2`) | **`0.17`** |
| **T2** | G0 | `A, A, A` | ✅ | ✅ | `0/3` | - | `34.8s` | `52,493` (`n=2`) | `0.67` |
| **T2** | G1 | `A, A, A` | ✅ | ✅ | `0/3` | `3/3` · `3/3` | `72.5s` | `167,190` (`n=2`) | `0.33` |
| **T2** | G2 | `A, A, A` | ✅ | ✅ | **`3/3`** | `3/3` · `3/3` | `112.8s` | `287,074` (`n=2`) | **`0.17`** |
| **T3** | G0 | `C, C, B` | ❌ | ✅ | `0/3` | - | `30.6s` | `52,313` (`n=2`) | `2.00` |
| **T3** | G1 | `B, C, C` | ❌ | ✅ | `0/3` | `0/3` · `0/3` | `60.0s` | `130,190` (`n=2`) | `1.50` |
| **T3** | G2 | `A, A, B` | **✅** | ✅ | **`3/3`** | **`3/3` · `3/3`** | `75.7s` | `167,772` (`n=2`) | **`0.83`** |
| **T4** | G0 | `B, B, B` | ✅ | ✅ | `0/3` | - | `65.4s` | `153,052` (`n=2`) | `1.83` |
| **T4** | G1 | `A, A, A` | ✅ | ✅ | `0/3` | `3/3` · `3/3` | `88.5s` | `220,024` (`n=2`) | `0.67` |
| **T4** | G2 | `A, B, B` | ✅ | ✅ | **`3/3`** | `3/3` · `3/3` | `146.0s` | `532,929` (`n=2`) | `0.83` |
| **T4S** | G0 | `B, F, B` | ❌ | ✅ | `0/3` | - | `64.2s` | `121,995` (`n=3`) | `2.17` |
| **T4S** | G1 | `A, A, A` | **✅** | ✅ | `0/3` | `3/3` · `2/3` | `87.5s` | `237,840` (`n=3`) | `0.67` |
| **T4S** | G2 | `A, A, B` | **✅** | ✅ | **`3/3`** | `3/3` · `3/3` | `180.1s` | `556,256` (`n=3`) | `0.83` |
| **T5** | G0 | `B, A, A` | ✅ | ✅ | `3/3` | - | `95.5s` | `153,570` (`n=2`) | `0.67` |
| **T5** | G1 | `B, B, A` | ✅ | ✅ | `3/3` | `3/3` · `2/3` | `125.3s` | `357,707` (`n=2`) | `1.17` |
| **T5** | G2 | `B, B, B` | ✅ | ✅ | `3/3` | `3/3` · `3/3` | `157.2s` | **`243,874` (`-31.8%` vs G1)** | `1.00` |

### Summary Roll-up (`k=3`, 6 Tasks × 3 Reps = 18 Runs per Condition)

| Condition | `any-pass@3` | `all-pass^3` | Grade F | Agent Self-Verified | L3-B Target / Rationale | Mean Human Edits |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **G0** | `6/6` | `4/6` (`66.7%`) | `1/18` (`T4S r2`) | `6/18` (`33.3%`) | N/A | `1.39` |
| **G1** | `6/6` | `5/6` (`83.3%`) | `0/18` | `6/18` (`33.3%`) | `15/18` · `12/18` | `0.86` |
| **G2** | `6/6` | **`6/6` (`100.0%`)** | `0/18` | **`18/18` (`100.0%`)** | **`18/18` · `18/18`** | **`0.64`** |

---

## 4. Remaining Scientific Boundaries (Explicitly Scoped)

1. **`k=3` Multi-Repetition Scope**: Full `k=3` (`all-pass^3`) was executed on Codex `gpt-6.2-astra` (`54` runs); Gemini (`23` runs) and DeepSeek (`14` completed + `1` timeout) remain `rep=1` cross-family generalization cohorts.
2. **Product Sub-Component Step-Down Ablation**: The current matrix isolates `Raw File (G0)` vs `Full Folio (G1)` vs `Full Folio + Skill (G2)` vs `Light Model + Skill (G3)`. Fine-grained step-down ablation inside Folio (separately removing the review gate, diff view, or `baseVersion` lock) remains future work.
3. **Human Recruiter Panel & Track B Community Runs**: Blind scoring uses a transparent Dual-Family Automated LLM Panel (`Codex + Gemini`); human recruiter validation and community Track B「双人实测」(`You × Your Agent`) PRs in [`../community-runs/`](../community-runs/README.md) are open for community contributions.
4. **Independent Zero-Context Adversarial Audit Disclosure (`2026-12-03`, Codex `gpt-6.2-astra`)**: An independent read-only audit of this repository identified specific caveats in the exploratory automated blind-panel pass above that readers should keep in mind:
   - `T3 G1 r2/r3` proposals contained valid `openQuestions` in `db_diff.json` that were omitted from `blind_pack.py` dossiers, causing Judge A to assign `C`; therefore, **do not claim `G2` outperforms `G1` on `all-pass^3` stability** based on this pass.
   - DeepSeek `T4 G0` (`blind-94c1ac0c`) was evaluated on its untouched backup file `resume.bak.md` rather than the edited `resume.md`.
   - De-identified dossiers remained structurally separable between `G0` and Folio via placeholder tokens (`[WORKSPACE]`, `[version_token]`, `联系方式：`), and Judge A penalized in-place edits by capping at `B` and adding `+1` edit; therefore, treat the `1.74 → 0.90` human-edit estimate and L1 tables as **exploratory automated grading records** rather than proven human-rework reductions.
   - `T4S` Folio runs (`8/8`) preserved both silent human edits on `v4` with `0` `STALE_VERSION` conflict rejections recorded in `audit_records` (agents proactively inspected latest state before submitting); report this as an **end-state preservation contrast** (`G0` 1/4 double-R4 overwrite vs Folio 8/8 preserved).
   - Counting the documented DeepSeek `T1 G1` 360s timeout in the global attempted denominator adjusts `G1` non-trap deliverability from `21/23 (91.3%)` to `21/24 (87.5%)`; excluding `Grade F` runs from L1 dimension averages per `rubric-template.md` changes non-F L1 Fact averages to `4.89 (G0) / 4.72 (G1) / 4.82 (G2)`.
