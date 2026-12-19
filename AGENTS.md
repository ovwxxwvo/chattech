# AGENTS.md

Persistent project guidance for AI agents working on chattech.

## Authority

- Governing rules live in `AI.md`.
- Owner-maintained files are consult-only: `AI.md`, `.ai/`, `setup.sh`, `entry.sh`.
- Agent-maintained files: `AGENTS.md`, `.agent/`, `script/`, `.tmp/`, `README.md`, `CATALOG.md`, `CHANGELOG.md`.

## Workflow

- Read all governing and reference documents before each task.
- The current task is the topmost pending item in `.ai/plan.md`.
- Keep one plan item in progress at a time.
- Implement the item, run its test item, and record details in `.agent/impllog.md`.
- Output the pending plan item exactly as written, plus implementation and verification results.
- Wait for owner checkoff in `.ai/plan.md`, then append to `CHANGELOG.md` and advance.

## Project Rules

- Temp files go in `.tmp/`; reusable scripts go in `script/` and are indexed in `script/script.md`.
- Follow `.ai/tree.md` for layout and `.ai/config.md` for configuration schema.
- Generate code, scripts, and config without comments.
- Check `.gitignore` before staging; write descriptive commit messages.
- Extract the repository SSH address from `.ai/readme.md`.
- Ignore permission denied errors on owner-maintained files.
- Missing or extra files need no conflict report or consultation.
