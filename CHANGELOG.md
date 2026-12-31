# Changelog

All notable changes to this project are recorded here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## [Unreleased]

### Added

- `uv` project setup: `pyproject.toml`, `uv.lock`, and `.python-version` (3.12).
- `foss_package_manager` package skeleton with a version test.
- Pre-commit hooks for LF line endings, whitespace, `main` branch protection,
  merge conflicts, large files, private keys, `ruff`, `mypy`, and `uv.lock`.
- `.gitattributes` and `.editorconfig` to keep line endings LF.
- Pre-push hook that runs the tests; validation is local, with no hosted CI yet.
- VS Code workspace settings, launch configurations, and recommended extensions
  in `.vscode/`, matching the ruff, mypy, pytest, and LF line-ending setup.
- Repository rules in `AGENTS.md`, imported by `CLAUDE.md`.

### Fixed

- VS Code uses the project virtual environment on Linux, macOS, and Windows.
