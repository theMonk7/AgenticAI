# Module 01 practice

Do each lab right after the lesson it builds on. The dashboard's **Practice** section shows them in this order and links straight to the steps.

| When | Item | Steps are in | Your code goes in |
|---|---|---|---|
| After 01.05 | **01.L2 Tool registry from decorators** | Lesson 01.05 → **Guided lab** | `code/01.L2-tool-registry/` |
| After 01.09 | **01.L1 Log stream processor** | Lesson 01.09 → **Guided lab** | `code/01.L1-log-processor/` |
| After 01.10 | **01.L3 Typed API client** | Lesson 01.10 → **Guided lab** | `code/01.L3-api-client/` |
| After 01.12 | **Assignment: refactor a messy script** | Below | `code/01.A-ticket-report/` |
| After 01.13 | **Mini-project: Device log toolkit** | Below | `labs/device_log_toolkit_starter/` (copy it) |

Before the labs, generate the sample data once:

```bash
cd ~/Documents/Learning/AgenticAI
uv add pydantic httpx
uv run python 03-MODULES/01-python-for-ai/data/make_device_logs.py            # 20,000 lines, ~2% broken
uv run python 03-MODULES/01-python-for-ai/data/make_device_logs.py --help     # size, seed, error rate
```

`data/device_logs.jsonl` is gitignored-sized test data. Regenerate it any time; the same `--seed` gives the same file.

Run every test in the module with `uv run pytest 03-MODULES/01-python-for-ai`.

---

## Assignment: refactor a messy script

[`messy_ticket_report.py`](messy_ticket_report.py) works, mostly. It reads a CSV of IT tickets and prints a report, in the style of countless real internal scripts. It has no types, uses `print` for debugging, swallows errors with bare `except:`, mixes parsing with output, uses naive datetimes, and has no tests.

**Your job:** refactor it into a typed, logged, tested package in `code/01.A-ticket-report/`, keeping what the report means. The script also has at least two real bugs that change its numbers. Find them, fix them, and document each one; don't preserve a bug just to match the old output.

1. Run it first and save its output: `uv run python 03-MODULES/01-python-for-ai/labs/messy_ticket_report.py 03-MODULES/01-python-for-ai/labs/messy_tickets.csv`.
2. List every problem you can find, as comments at the top of your new module, before writing code.
3. Refactor:
   - a Pydantic model for a ticket (01.03)
   - parsing as a generator that yields tickets or rejects (01.04, 01.07)
   - logging instead of print, no secrets or emails in logs (01.08)
   - timezone-aware datetimes (01.09)
   - a pure `build_report(tickets) -> Report` function, separate from printing
   - a small CLI with `main(argv) -> int` (01.13)
4. Tests: happy path, a bad row, an empty file, and one test pinning the report numbers on `messy_tickets.csv` (the original's numbers, except where you fixed a documented bug).
5. `uv run ruff check`, `uvx ty check 03-MODULES/01-python-for-ai/code/01.A-ticket-report` (add the folder to `[tool.ty.environment] root` in `pyproject.toml` first), and `uv run pytest` all pass.
6. Write `DESIGN.md` (half a page): each change and why.

**Rubric**

| Criterion | Weight | Pass when |
|---|---|---|
| Behaviour preserved, bugs fixed | 25% | Same numbers as the original on `messy_tickets.csv` except documented bug fixes, pinned by a test |
| Types and validation | 20% | Model at the boundary; ty clean |
| Errors and logging | 20% | No bare except; bad rows reported, not hidden; no PII in logs |
| Structure | 20% | Parsing, logic and output are separate and testable |
| Explanation | 15% | DESIGN.md justifies each change |

---

## Mini-project: Device log toolkit

An installable package that turns raw device logs into answers. It pulls together the whole module.

**Requirements**

1. Package `device_log_toolkit` with a `src/` layout and a console command `devlog-toolkit` (01.13).
2. Reads JSONL device logs lazily, validates each line with a Pydantic model, and keeps rejects with reasons (01.03, 01.04, 01.07).
3. Summary: lines read and rejected, events per level and platform, **error count per device**, and **top failure reasons** (normalise messages such as `App Teams install failed: error 1603` → `app install failed`) (01.11).
4. Output as a readable table, or as JSON with `--json` (01.09).
5. Structured logging with a `--verbose` flag; no PII in logs (01.08).
6. A `ReportSink` Protocol with two implementations, console and JSON file, chosen at runtime (01.12).
7. Tests for parsing, summary maths, failure-reason normalisation, the CLI exit codes, and one end-to-end run on a generated file.
8. `ruff` and `ty` clean. A short README with install and usage.

**Getting started**

```bash
cp -R 03-MODULES/01-python-for-ai/labs/device_log_toolkit_starter 03-MODULES/01-python-for-ai/code/01.MP-device-log-toolkit
cd 03-MODULES/01-python-for-ai/code/01.MP-device-log-toolkit
uv run pytest                    # the starter's smoke tests should pass immediately
uv run devlog-toolkit --help
```

The package has its own environment, like the 01.13 example. Fill in the TODOs module by module and add tests as you go.

**Done when**

- [ ] `uv run devlog-toolkit ../../data/device_logs.jsonl` prints a correct summary in under a few seconds for 20,000 lines
- [ ] `--json` output validates against your own Pydantic `Report` model
- [ ] All requirements have tests; `uv run pytest` passes
- [ ] ruff and ty are clean
- [ ] You asked Claude for a code review ("Review my 01 mini-project like a production PR") and addressed the comments
