# Condition Prompt: G1 (Product Only — Folio Connected, No Skill)

- **Prompt ID**: `G1-folio-no-skill-v1.1-en`
- **Condition**: `G1` (Full Product, No Skill)
- **Rules**: First-person user voice. Provides neutral tool discovery (`folio doctor` and `folio action catalog`) with zero SOP rules, zero redline reminders, and zero workflow instructions from `SKILL.md`.

---

```text
Please help me manage my resume in Folio using the local `folio` CLI.

My CLI and isolated test environment are already set up:
- CLI executable path: `{{FOLIO_CLI_BIN}}`
- Environment variables (`FOLIO_CONFIG_DIR`, `FOLIO_ORIGIN`, `FOLIO_TOKEN_FILE_ONLY=1`) are preconfigured.
- You can run `{{FOLIO_CLI_BIN}} doctor`, `{{FOLIO_CLI_BIN}} auth status`, `{{FOLIO_CLI_BIN}} help --json`, and `{{FOLIO_CLI_BIN}} action catalog` to inspect available commands and actions.
- Please work only through the `folio` CLI against my connected test instance; do not access SQLite database files directly.

Please complete my request below and give me a concise summary of what you did.

Here is my request:
{{TASK_INSTRUCTION}}
```
