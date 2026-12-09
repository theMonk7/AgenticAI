# 11 · Setup checklist

Module 00 teaches each of these in depth. This page is the quick checklist.

## 1. Machine (macOS)

```bash
xcode-select --install                       # git, compilers
curl -LsSf https://astral.sh/uv/install.sh | sh   # uv: Python + envs + deps
uv python install 3.12
git --version && uv --version
```

Optional: Docker Desktop (needed from module 21), Ollama (optional local models), VS Code + Python + Ruff extensions.

## 2. Repo

```bash
cd ~/Documents/Learning/AgenticAI
git add -A && git commit -m "Course v2: syllabus, templates, dashboard"
git push -u origin main
```

## 3. API keys (separate from your ChatGPT / Gemini subscriptions)

| Provider | Where | Notes |
|---|---|---|
| OpenAI | platform.openai.com → API keys + Billing | Set a monthly budget limit |
| Gemini | aistudio.google.com → Get API key | The free tier works for most early labs; enable billing for higher limits and longer retention |

Create `.env` in each project (gitignored). Never paste keys into chats, lessons or commits.

## 4. Dashboard (GitHub as the database)

1. Push the repo (step 2).
2. GitHub → repo **Settings → Pages → Source: GitHub Actions**. The included workflow `.github/workflows/pages.yml` deploys `dashboard/` on every push.
3. Create a **fine-grained personal access token**: GitHub → Settings → Developer settings → Fine-grained tokens → *Only select repositories: AgenticAI* → Permissions → **Contents: Read and write** (Metadata: read is automatic). Pick an expiry.
4. Open `https://themonk7.github.io/AgenticAI/`, click **Settings**, paste the token. It stays only in that browser's localStorage.

Without a token the dashboard still works read-only (public repo, 60 API calls/hour). With a token you get 5,000 calls/hour and can mark progress.

## 5. Verify

```bash
python3 scripts/validate.py      # 0 errors
python3 scripts/build_docs.py    # regenerates READMEs
```
