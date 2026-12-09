# Checkpoint protocol: how we continue between sessions

`progress.json` at the repo root is the single source of truth for where you are. The dashboard reads and writes it, and Claude reads and writes it.

## You → Claude

Start a session with any of these:

- **"Checkpoint 05.03: continue."** Teach topic 05.03 (and create its lesson files).
- **"Continue from my checkpoint."** Claude reads `progress.json` → `checkpoint`.
- **"Checkpoint 05.03 done, score 85: next."** Claude marks it done and moves on.
- **"Review module 05 before the gate."** Revision + quiz on finished topics.
- **"Build template tpl-llm-gateway."** Work on a toolkit item.

Tip: the dashboard has a **Copy checkpoint prompt** button that writes this message for you.

## Claude's checklist for each topic taught

1. Read `progress.json`, the module's `module.json` and the existing lesson files.
2. Create `03-MODULES/<module>/lessons/<MM.TT>-<slug>.md` following `02-LEARNING-CONTRACT/LESSON-TEMPLATE.md`.
3. Put runnable code in `03-MODULES/<module>/code/<MM.TT>-<slug>/` and lab material in `labs/`.
4. Set each lab's `after` and `guide` (and the mini-project's `after`/`files`) in `module.json` so practice appears in the right place. Set the topic's `"lesson"` field in `module.json` (optional, because filename matching also works), and set `contentStatus` to `in-progress`, or `complete` when all lessons exist.
5. Update `progress.json`: `checkpoint` → this topic, `topics[MM.TT].status` → `in-progress`, and append a `log` entry.
6. If the topic builds a template, add code under `12-TEMPLATES-TOOLKIT/<tpl-id>/` and bump its `status`.
7. Run `python3 scripts/validate.py && python3 scripts/build_docs.py`.
8. Give you the commit/push command (or run it if you ask).

## You after learning

- Mark the topic **Done** (or **Review**) in the dashboard. It commits `progress.json` for you using your token.
- Or edit `progress.json` by hand and push.

## Push

```bash
cd ~/Documents/Learning/AgenticAI
python3 scripts/validate.py && python3 scripts/build_docs.py
git add -A && git commit -m "Lesson 05.03: OpenAI conversation state" && git push
```

The dashboard polls the latest commit about every 60 s and reloads only the files that changed.

> If you mark progress in the dashboard, run `git pull` before your next local commit, because the dashboard commits to the same branch.
