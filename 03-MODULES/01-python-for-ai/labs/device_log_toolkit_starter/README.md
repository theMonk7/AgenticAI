# device-log-toolkit (starter)

Starter for the Module 01 mini-project. Requirements and the "done when" checklist are in [`../README.md`](../README.md).

```bash
# from the repo root: copy the starter, then work in the copy
cp -R 03-MODULES/01-python-for-ai/labs/device_log_toolkit_starter 03-MODULES/01-python-for-ai/code/01.MP-device-log-toolkit
cd 03-MODULES/01-python-for-ai/code/01.MP-device-log-toolkit
uv run pytest                     # 3 smoke tests pass on the untouched starter
uv run devlog-toolkit --help
```

| File | What you implement | Lessons |
|---|---|---|
| `src/device_log_toolkit/models.py` | Tighten `DeviceLogEvent`, add a `Report` model | 01.01, 01.03 |
| `src/device_log_toolkit/ingest.py` | `parse()`: events or rejects, never crash | 01.04, 01.07, 01.09 |
| `src/device_log_toolkit/summary.py` | `normalise_reason()`, `summarise()` | 01.11 |
| `src/device_log_toolkit/cli.py` | Logging, `ReportSink` Protocol with console and JSON sinks, wiring | 01.08, 01.12, 01.13 |
| `tests/` | Tests for every part | all |

Replace this README with your own when you're done: what it does, how to install, how to run, and one example of output.
