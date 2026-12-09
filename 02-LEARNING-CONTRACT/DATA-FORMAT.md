# Course data format (the "database" schema)

The GitHub repo is the database. The dashboard (`dashboard/index.html`) reads the repo tree through the GitHub API, finds files by **convention**, and renders whatever it finds. To add content, add files that follow these conventions. No dashboard code changes are needed.

## 1. Discovery rules (what the dashboard scans)

| What | Where | How it's detected |
|---|---|---|
| Course meta, phases, levels | `course-manifest.json` | Fixed path |
| Learner progress + checkpoint | `progress.json` | Fixed path (written by dashboard and by Claude) |
| Modules | `03-MODULES/<NN-slug>/module.json` | Any folder under `03-MODULES/` (module.json optional; a folder without it still shows up) |
| Lessons | `03-MODULES/<module>/lessons/<topicId>-<slug>.md` | Filename prefix matches a topic id, e.g. `16.03-conditional-routing.md` |
| Labs | `03-MODULES/<module>/labs/**` | Any file |
| Code | `03-MODULES/<module>/code/**` | Any file |
| Templates (reusable toolkit) | `12-TEMPLATES-TOOLKIT/<tpl-id>/template.json` | Any folder with template.json |
| Library docs | Any top-level folder `NN-NAME/*.md` | Rendered as reading material |

Topic IDs are `MM.TT` (module number, topic number, both zero-padded): `00.01`, `16.03`.

## 2. `module.json`

```json
{
  "schema": "agentic-course/module@1",
  "id": "16-langgraph-core",
  "order": 16,
  "title": "LangGraph Core: Stateful Graphs",
  "phase": 4,
  "level": "intermediate",
  "estimatedHours": 14,
  "contentStatus": "planned",
  "summary": "One paragraph: what this module covers.",
  "whyItMatters": "One or two sentences: the engineering problem this solves.",
  "prerequisites": ["15-langchain"],
  "outcomes": ["Can design ...", "Can implement ..."],
  "tools": ["langgraph 1.2.x", "pydantic v2"],
  "topics": [
    {
      "id": "16.01",
      "title": "The graph mental model: state, nodes, edges",
      "concepts": ["StateGraph", "node as pure function of state", "edges vs conditional edges", "START/END", "compile()"],
      "whenToUse": "When you need explicit, inspectable control flow instead of a free-running agent loop.",
      "build": "A 3-node graph that validates, enriches, and routes a support ticket.",
      "lesson": null
    }
  ],
  "labs": [{ "id": "16.L1", "title": "Ticket triage graph", "description": "...",
             "after": "16.03", "guide": { "lesson": "16.03", "section": "guided-lab" } }],
  "assignment": "Independent assignment description.",
  "miniProject": { "title": "...", "description": "...", "after": "16.12", "files": ["labs/README.md", "labs/starter.py"] },
  "templates": ["tpl-langgraph-react"],
  "qualityGate": ["Can explain checkpointer vs store", "..."],
  "references": [{ "title": "LangGraph docs", "url": "https://docs.langchain.com/oss/python/langgraph/overview" }]
}
```

Field rules:

- `id` must equal the folder name.
- `level`: `beginner` | `intermediate` | `advanced` | `expert`.
- `contentStatus` (authoring state, not learner state): `planned` | `in-progress` | `complete`.
- `lesson`: path relative to the module folder, set when the lesson file is created. The dashboard also auto-matches by filename prefix, so `null` is safe.
- `labs[].after`: the topic the lab follows. The dashboard shows the lab right after that topic ("Then: Lab …"), in the module's **Practice** section in that order, in the overview's "Up next" list, and at the end of that lesson. Labs without `after` are listed after all lessons.
- `labs[].guide`: where the step-by-step instructions are. `lesson` is a topic id; `section` is the start of a heading's slug inside that lesson (headings get ids like `sec-guided-lab-00l1-…`), so `"guided-lab"` jumps to the "Guided lab" section.
- `miniProject.after` and `miniProject.files` (paths relative to the module folder) work the same way.

Progress also stores `work` (assignment / mini-project status per module) and `gates` (ticked quality-gate items per module), written by the dashboard.

## 3. `progress.json`

```json
{
  "schema": "agentic-course/progress@1",
  "learner": "Utkarsh Raj",
  "checkpoint": { "module": "00-setup-and-orientation", "topic": "00.01", "note": "", "updatedAt": "ISO-8601" },
  "topics": { "00.01": { "status": "done", "updatedAt": "ISO-8601", "score": 90, "notes": "" } },
  "labs":   { "00.L1": { "status": "done", "updatedAt": "ISO-8601" } },
  "log": [ { "at": "ISO-8601", "by": "dashboard|claude", "event": "Completed 00.01" } ]
}
```

Topic status: `todo` (default when missing) | `in-progress` | `review` | `done` | `skipped`.
Derived by the dashboard (not stored): **lesson ready** = a lesson file exists for the topic.

## 4. `template.json`

```json
{
  "schema": "agentic-course/template@1",
  "id": "tpl-llm-gateway",
  "title": "LLM Gateway (provider-neutral client)",
  "category": "llm",
  "builtIn": "05-model-providers-apis",
  "status": "planned",
  "description": "What it does and when to plug it in.",
  "pluginPoints": ["Swap providers via config", "Add a new provider by implementing ChatProvider"],
  "stack": ["openai", "google-genai", "httpx", "pydantic"]
}
```

`category`: `foundation` | `llm` | `rag` | `agents` | `protocols` | `automation` | `integration` | `multimodal` | `ops` | `deploy`.
`status`: `planned` | `scaffolded` | `ready`.

## 5. `course-manifest.json`

Holds course metadata, `phases`, `levels` and `paths` (where to scan). Change `paths` if you move folders. The dashboard reads it first.
