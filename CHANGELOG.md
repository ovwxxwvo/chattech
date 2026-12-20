# Changelog

All notable changes to this project will be documented in this file.

## [Unreleased]

### Added

- Created `./.tmp` for runtime scripts and intermediate files.
- Created and appended required entries to `.gitignore`, such as `.tmp/` and `.venv/`.
- Initialized a Python virtual environment with uv.
- Initialized the git repo after extracting SSH address from `.ai/readme.md` repo section.
- Added `README.md` aligned with `.ai/readme.md`.
- Added `CATALOG.md` aligned with `.ai/tree.md` and actual project files.
- Added `config.toml` and `config_loader.py` for model configuration.
- Cloned `wyoming-faster-whisper` and `wyoming-piper` Wyoming service repositories.
- Installed dependencies for `wyoming-faster-whisper` and `wyoming-piper`.
- Prepared faster-whisper small model and piper `en_GB-southern_english_female-low` voice.
- Started and tested `wyoming-faster-whisper` service.
- Started and tested `wyoming-piper` service.
- Implemented clipboard read function.
- Implemented global hotkey listener.
- Implemented audio recorder for STT input.
- Implemented Wyoming client for STT/TTS.
- Implemented OpenCode API client.
- Built end-to-end workflow orchestration.
- Added text sanitizer for TTS.
- Added error handling and timeout guards across workflow and clipboard reader.
- Added TTS audio playback.

### Changed

- Aligned `AGENTS.md` and `CATALOG.md` to reference `opencode.sh`.
- Removed duplicated structure section from `README.md`.
- Updated `AGENTS.md` to align with `AI.md` and `.ai/rule.md`.
- Reformatted `.agent/filelog.md` and `.agent/impllog.md` to timestamped entries.
- Reformatted `CATALOG.md` to Docs Map tree-style format.
- Aligned agent-maintained documentation and logs with `AI.md` requirements.
