# impllog.md

Tracks implementation of plan items from `.ai/plan.md`.

- 2026-12-19 15:43 Implemented plan item "Create `./.tmp` for runtime scripts and intermediate files": verified existing `.tmp/` (`drwxr-sr-x`, owner `ai:coder`, empty); test item `list related dir or file` -> `.tmp/`; self-test passed.
- 2026-12-19 15:47 Owner checked off plan item "Create `./.tmp` ..."; appended it to `CHANGELOG.md`.
- 2026-12-19 16:23 Implemented plan item "Create and Append required entries to `.gitignore`, such as `.tmp/` and `.venv/`": created `.gitignore` (57 bytes) with `.tmp/`, `.venv/`, `__pycache__/`, `*.py[cod]`, `*.log`, `.env`, `.DS_Store`; test item `list related dir or file` -> `.gitignore`; self-test passed.
- 2026-12-19 16:23 Owner checked off plan item `.gitignore`; appended it to `CHANGELOG.md`.
- 2026-12-19 16:24 Implemented plan item "Initialize Python virtual environment with uv": ran `uv venv` creating `.venv/` with CPython 3.14.10; test items listed `.venv/` contents and confirmed `.venv/bin/python --version` reports `Python 3.14.10`; self-test passed.
- 2026-12-19 16:26 Owner checked off plan item venv; appended it to `CHANGELOG.md`.
- 2026-12-19 16:27 Implemented plan item "Initialize the git repo, after extracting SSH addr from `.ai/readme.md` repo section.": extracted `git@github.com:ovwxxwvo/chattech.git`, initialized repo on `main`, set `origin`, fetched `origin/main` history, committed `288faf0` and `6d31b2e`, pushed to `origin/main`; `setup.sh` and `entry.sh` remain untracked due permission guardrail; self-test passed.
- 2026-12-19 16:30 Owner checked off plan item git repo; appended it to `CHANGELOG.md` and pushed `da703d7`.
- 2026-12-19 20:53 Implemented plan item "Modify file according to AI.md requirements.": reformatted `.agent/filelog.md` and `.agent/impllog.md` to `YYYY-MM-DD HH:MM <content>` entries, reformatted `CATALOG.md` to Docs Map tree-style, updated `AGENTS.md` to align with `AI.md` and `.ai/rule.md`, and updated `CHANGELOG.md` with non-plan changed items; test item `output related file content` verified via `cat` on all five files; self-test passed.
- 2026-12-19 20:53 Awaiting owner checkoff of plan item "Modify file according to AI.md requirements." in `.ai/plan.md`.
- 2026-12-19 20:55 Owner checked off plan item "Modify file according to AI.md requirements."; appended it to `CHANGELOG.md`.
- 2026-12-20 00:07 Implemented plan item "Create config.toml and config loader": created `config.toml` with `[models]` keys from `.ai/config.md`, created `config_loader.py` with `ModelConfig` and `load_config()`, and updated `CATALOG.md`; test items listed related files and confirmed the loader returns `root_dir=/home/appdata/chattech`, `stt_name=faster-whisper`, `tts_name=piper`; self-test passed.
- 2026-12-20 00:07 Awaiting owner checkoff of plan item "Create config.toml and config loader" in `.ai/plan.md`.
- 2026-12-20 00:09 Owner checked off plan item "Create config.toml and config loader"; appended it to `CHANGELOG.md`.
- 2026-12-20 00:09 Implemented plan item "Clone wyoming-faster-whisper and wyoming-piper": cloned `wyoming-faster-whisper` at `84d59dd` and `wyoming-piper` at `97a546e`, added both to `.gitignore`, and updated `CATALOG.md`; test items listed the cloned directories and verified both repositories contain `.git` and `pyproject.toml`; self-test passed.
- 2026-12-20 00:09 Awaiting owner checkoff of plan item "Clone wyoming-faster-whisper and wyoming-piper" in `.ai/plan.md`.
- 2026-12-20 00:12 Owner checked off plan item "Clone wyoming-faster-whisper and wyoming-piper"; appended it to `CHANGELOG.md`.
- 2026-12-20 00:12 Implemented plan item "Install dependencies for wyoming-faster-whisper and wyoming-piper": installed both cloned projects as editable packages into `.venv` with `uv pip install --python .venv/bin/python -e ./wyoming-faster-whisper -e ./wyoming-piper` (31 packages; includes `wyoming==1.12.0`, `faster-whisper==1.2.1`, `piper-tts==1.9.2`); test items listed `.venv/bin/wyoming-faster-whisper` and `.venv/bin/wyoming-piper`, verified both `--help` outputs and imports; self-test passed.
- 2026-12-20 00:12 Awaiting owner checkoff of plan item "Install dependencies for wyoming-faster-whisper and wyoming-piper" in `.ai/plan.md`.
- 2026-12-20 00:14 Owner checked off plan item "Install dependencies for wyoming-faster-whisper and wyoming-piper"; appended it to `CHANGELOG.md`.
- 2026-12-20 00:40 Implemented plan item "Prepare faster-whisper small model, piper en_GB-southern_english_female-low voice": used `/home/appdata/chattech/faster-whisper` and `/home/appdata/chattech/piper`; downloaded `rhasspy/faster-whisper-small-int8` and added local `tokenizer.json` to its snapshot, removed the old `base-int8` test cache, and downloaded `en_GB-southern_english_female-low.onnx` plus `.onnx.json`; test items listed related files and confirmed offline small-int8 model load, piper voice load, and catalog MD5 checksums; self-test passed.
- 2026-12-20 00:40 Awaiting owner checkoff of plan item "Prepare faster-whisper small model, piper en_GB-southern_english_female-low voice" in `.ai/plan.md`.
- 2026-12-20 00:44 Owner checked off plan item "Prepare faster-whisper small model, piper en_GB-southern_english_female-low voice"; appended it to `CHANGELOG.md`.
