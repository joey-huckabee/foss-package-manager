# foss-package-manager

Part of the SIS-Forms workspace. The project's scope is still being defined.

## Development setup

Install [uv](https://docs.astral.sh/uv/), then:

```sh
uv sync                            # create .venv with the package and dev tools
uv run pre-commit install          # enable the commit and push hooks in this clone
uv run pytest --cov                # run the tests
uv run pre-commit run --all-files  # run every commit check
```

There is no hosted CI yet; checks run locally. The commit hooks enforce LF line
endings, block commits on `main`, and run `ruff`, `mypy`, and a `uv.lock`
consistency check. The push hook runs the tests. See [AGENTS.md](AGENTS.md) for
repository rules.
