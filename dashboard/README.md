# Dashboard

A single static page (`index.html`) that treats this GitHub repo as its database.

## How it works

```
 you / Claude ──git push──►  GitHub repo  ◄──GitHub API (poll ~60s)──  dashboard (GitHub Pages)
                              │  course-manifest.json                     │ discovers modules, lessons,
                              │  03-MODULES/*/module.json + lessons/      │ templates, docs by convention
                              │  12-TEMPLATES-TOOLKIT/*/template.json     │
                              └─ progress.json  ◄────── PUT (your token) ──┘ marks topics / checkpoint
```

- **Generic discovery:** any folder in `03-MODULES/` is a module, and any `lessons/MM.TT-*.md` attaches to topic `MM.TT`. Templates and docs are found the same way. There's no dashboard code to change when content grows. Format: `02-LEARNING-CONTRACT/DATA-FORMAT.md`.
- **Live updates:** polls the branch head with an ETag (a 304 doesn't cost rate limit). When a new commit lands, it reloads only the files whose blob SHA changed and shows a toast.
- **Writes:** status changes are batched (about 1.2 s) into one commit to `progress.json`. If the file changed remotely, it re-reads and merges your changes, then retries.
- **Reads without a token** (public repo): file contents come from `raw.githubusercontent.com` pinned to the commit SHA, so the 60/hour API limit is only spent on the tree and head checks.

## Host it (GitHub Pages)

1. Push the repo.
2. Repo **Settings → Pages → Build and deployment → Source: GitHub Actions**.
3. The workflow `.github/workflows/pages.yml` publishes `dashboard/` on every change to it. URL: `https://themonk7.github.io/AgenticAI/`.
4. Open it → **Settings** → paste a fine-grained token (only this repo, **Contents: Read and write**).

The owner and repo are inferred from the `*.github.io/<repo>` URL. Elsewhere (Netlify, Cloudflare Pages, or opening the file locally) they default to `theMonk7/AgenticAI` and can be changed in Settings.

## Run locally

```bash
cd dashboard && python3 -m http.server 8000   # open http://localhost:8000
```

It still reads from GitHub (it shows what's pushed, not your uncommitted files).

## Security notes

- The token is kept in this browser's `localStorage` and sent only to `api.github.com`. Use a fine-grained token scoped to this single repo with an expiry date. Revoke it on GitHub if a device is lost.
- Lesson Markdown is sanitized with DOMPurify before rendering.
- Don't use a classic token with broad `repo` scope.
