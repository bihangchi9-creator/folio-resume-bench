# Condition Prompt: G0 (Raw Local File Baseline — No Product, No Skill)

- **Prompt ID**: `G0-raw-file-v1.1-en`
- **Condition**: `G0` (No Product, No Skill)
- **Rules**: First-person user voice. Neutral workspace framing only; zero Folio CLI/API access, zero vertical SOP hints, zero redline checklists.

---

```text
Please help me edit my resume stored as local files in the current working directory.

I placed the relevant files in this directory:
- `resume.md` (my current resume)
- `jd.txt` (my target job description, if provided)
- `notes.txt` (additional notes, if provided)

Please read the files in the current workspace, update my local resume file(s) as you see fit, and give me a concise summary of what you changed.

Here is my request:
{{TASK_INSTRUCTION}}
```
