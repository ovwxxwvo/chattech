# AGENTS.md

Persistent project guidance for AI agents working on chattech.

## Authority

- Operation guidance and Docs Map: `AI.md`.
- Behavior rules: `.ai/rule.md`.
- Owner-maintained files are consult-only and must not be modified: `AI.md`, `.ai/`, `setup.sh`, `opencode.sh`.
- Agent-maintained files: `AGENTS.md`, `.agent/`, `script/`, `.tmp/`, `CHANGELOG.md`, `CATALOG.md`, `README.md`.

## Workflow

- Read all governing and reference documents before each task.
- The current task is the topmost pending item in `.ai/plan.md`.
- Keep one plan item in progress at a time.
- Implement the item, run its test item, and proceed only if the self-test passes.
- Record implementation details and verification results in `.agent/impllog.md` using timestamped entries `YYYY-MM-DD HH:MM <content>`.
- Record file operations in `.agent/filelog.md` using the same timestamped format.
- Output the pending plan item exactly as written, plus the implementation and verification result.
- Show lettered choices and wait for owner acceptance and checkoff in `.ai/plan.md`.
- After checkoff, append the item to `CHANGELOG.md` (also record other changed project items), update `README.md`/`CATALOG.md` if needed, then advance.

## Project Rules

- Temp files go in `.tmp/`; reusable scripts go in `script/` and are indexed in `script/script.md`; verify existing scripts before running.
- `.ai/tree.md` is the design overview; `.ai/plan.md` is progress authority; `.ai/config.md` is the canonical configuration reference and may be extended as required.
- Generate code, scripts, and configurations without comments.
- Keep `README.md` aligned with `.ai/readme.md` plus necessary extra content; keep `CATALOG.md` in Docs Map tree-style aligned with `.ai/tree.md` plus meaningful actual files.
- Check `.gitignore` before staging; write meaningful, descriptive commit messages; add, commit, and push when git repo is initialized.
- Extract SSH address from `.ai/readme.md`; ignore permission denied errors on owner-maintained files.
- Missing or extra files need no conflict report or consultation.
