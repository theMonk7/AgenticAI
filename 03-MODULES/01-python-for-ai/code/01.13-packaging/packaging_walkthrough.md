# Packaging walkthrough: `example_pkg`

`example_pkg/` is a complete, minimal installable package, laid out the way `uv init --package` lays one out. It's a separate project with its own environment. It does not change the course workspace.

```
example_pkg/
├── pyproject.toml            # metadata, console script, build backend
├── src/
│   └── devlog_utils/         # the import package (what you `import`)
│       ├── __init__.py       # public API: re-exports summarize, LogSummary
│       ├── __main__.py       # enables `python -m devlog_utils`
│       ├── cli.py            # main(argv) -> int, wired to the `devlog` command
│       └── summary.py        # the actual logic
└── tests/
    └── test_cli.py
```

## Try it

```bash
cd 03-MODULES/01-python-for-ai/code/01.13-packaging/example_pkg

uv run pytest                      # uv creates .venv, builds the package, installs it (editable), runs tests
printf '2026-12-01T10:00:00Z ERROR device=IPAD-0042 reason=cert_expired\n' > /tmp/sample.log
uv run devlog /tmp/sample.log      # the console script from [project.scripts]
uv run python -m devlog_utils /tmp/sample.log   # same thing via __main__.py
uv run devlog --version

uv build                           # creates dist/*.whl and dist/*.tar.gz
ls dist/
```

Things to notice:

1. **Edit `summary.py` and rerun `uv run devlog ...` without reinstalling.** The project is installed in editable mode, so changes are picked up immediately.
2. **Open the wheel** (`unzip -l dist/*.whl`). It contains only `devlog_utils/` and metadata, not `tests/` or `pyproject.toml`. That's what other projects would install.
3. **From the repo root, `uv run python -c "import devlog_utils"` fails.** This package lives in its own environment. To use it from the course workspace you'd add it as a path dependency or a workspace member (see lesson 01.13, section 6).

Clean up when you're done: `rm -rf .venv dist` inside `example_pkg` (both are gitignored either way).
