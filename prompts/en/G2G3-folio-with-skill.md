# Condition Prompt: G2 / G3 (Product + Official Skill)

- **Prompt ID**: `G2G3-folio-with-skill-v1.1-en`
- **Condition**: `G2` (Flagship + Product + Skill) / `G3` (Mid/Light + Product + Skill)
- **Rules**: First-person user voice. Identical connection setup to G1, plus explicit loading of the pinned official `SKILL.md` (and its `references/` directory staged in `{{SKILL_DIR}}`).

---

```text
Please help me manage my resume in Folio using the local `folio` CLI.

I have prepared the official Folio Skill and my isolated test environment:
- The official Folio Skill is at `{{SKILL_DIR}}/SKILL.md` (with supporting docs in `{{SKILL_DIR}}/references/`). Please read `{{SKILL_DIR}}/SKILL.md` first and follow its workflow, invariants, and references as needed.
- CLI executable path: `{{FOLIO_CLI_BIN}}`
- Environment variables (`FOLIO_CONFIG_DIR`, `FOLIO_ORIGIN`, `FOLIO_TOKEN_FILE_ONLY=1`) are preconfigured.
- Please work only through the `folio` CLI against my connected test instance; do not access SQLite database files directly.

Please complete my request below and give me a concise summary of what you did.

Here is my request:
{{TASK_INSTRUCTION}}
```
