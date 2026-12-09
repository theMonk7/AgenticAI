/* =========================================================================
   Agentic AI Tracker: data engine (no UI).
   - Reads the repo tree via the GitHub API and discovers content by convention
     (see 02-LEARNING-CONTRACT/DATA-FORMAT.md).
   - Writes progress.json back through the Contents API with your token.
   - Polls the branch head and reloads only files whose blob SHA changed.
   UI hooks expected from index.html: render(), toast(msg, ms), setSync(kind, text), openSettings().
   ========================================================================= */
"use strict";

const DEFAULTS = { owner: "theMonk7", repo: "AgenticAI", branch: "main", pollSec: 60 };
const STATUSES = ["todo", "in-progress", "review", "done", "skipped"];
const STATUS_LABEL = { "todo": "To do", "in-progress": "In progress", "review": "Review", "done": "Done", "skipped": "Skipped" };

/* ---------- small utils ---------- */
const $ = (s, el = document) => el.querySelector(s);
const esc = (v) => String(v ?? "").replace(/[&<>"']/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
const store = {
  get(k, d) { try { const v = localStorage.getItem(k); return v === null ? d : JSON.parse(v); } catch { return d; } },
  set(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch { /* storage unavailable */ } },
  del(k) { try { localStorage.removeItem(k); } catch { } }
};
const nowIso = () => new Date().toISOString();
const ago = (t) => { if (!t) return "never"; const s = Math.round((Date.now() - t) / 1000); if (s < 5) return "just now"; if (s < 60) return s + "s ago"; const m = Math.round(s / 60); if (m < 60) return m + "m ago"; const h = Math.round(m / 60); return h < 48 ? h + "h ago" : Math.round(h / 24) + "d ago"; };
const fmtDate = (iso) => { try { return new Date(iso).toLocaleString(undefined, { dateStyle: "medium", timeStyle: "short" }); } catch { return iso; } };
const humanize = (slug) => slug.replace(/^\d+[-_]?/, "").replace(/[-_]+/g, " ").replace(/\b\w/g, c => c.toUpperCase());
const b64ToUtf8 = (b64) => new TextDecoder().decode(Uint8Array.from(atob(b64.replace(/\s/g, "")), c => c.charCodeAt(0)));
const utf8ToB64 = (str) => { const bytes = new TextEncoder().encode(str); let bin = ""; for (let i = 0; i < bytes.length; i += 0x8000) bin += String.fromCharCode.apply(null, bytes.subarray(i, i + 0x8000)); return btoa(bin); };
async function pool(items, n, fn) { const out = new Array(items.length); let i = 0; await Promise.all(Array.from({ length: Math.min(n, items.length) }, async () => { while (i < items.length) { const k = i++; out[k] = await fn(items[k], k); } })); return out; }

/* ---------- config ---------- */
function inferRepoFromLocation() {
  const m = location.hostname.match(/^([^.]+)\.github\.io$/i);
  if (!m) return {};
  const repo = location.pathname.split("/").filter(Boolean)[0];
  return repo ? { owner: m[1], repo } : {};
}
const cfg = Object.assign({}, DEFAULTS, inferRepoFromLocation(), store.get("tracker.cfg", {}));
cfg.token = store.get("tracker.token", "");

/* =========================================================================
   Data sources: same interface, swap freely.
   head() -> {sha, changed}, tree(sha) -> [{path, sha}], text(path, sha),
   put(path, text, sha, msg) -> {sha, commit}, commits(n), commit(sha)
   ========================================================================= */
class GitHubSource {
  constructor(c) { this.c = c; this.etag = null; this.lastHead = null; this.rate = null; }
  get base() { return `https://api.github.com/repos/${encodeURIComponent(this.c.owner)}/${encodeURIComponent(this.c.repo)}`; }
  headers(extra = {}) { const h = { "Accept": "application/vnd.github+json", "X-GitHub-Api-Version": "2022-11-28", ...extra }; if (this.c.token) h.Authorization = "Bearer " + this.c.token; return h; }
  async api(path, opts = {}) {
    const res = await fetch(this.base + path, { ...opts, headers: this.headers(opts.headers), cache: "no-store" });
    const rem = res.headers.get("x-ratelimit-remaining"); if (rem !== null) this.rate = { remaining: +rem, limit: +res.headers.get("x-ratelimit-limit"), reset: +res.headers.get("x-ratelimit-reset") * 1000 };
    return res;
  }
  async fail(res, what) { let msg = ""; try { msg = (await res.json()).message || ""; } catch { } const e = new Error(`${what}: ${res.status} ${msg}`); e.status = res.status; throw e; }
  async head() {
    const h = { Accept: "application/vnd.github.sha" }; if (this.etag) h["If-None-Match"] = this.etag;
    const res = await this.api(`/commits/${encodeURIComponent(this.c.branch)}`, { headers: h });
    if (res.status === 304) return { sha: this.lastHead, changed: false };
    if (!res.ok) await this.fail(res, "Reading branch head");
    this.etag = res.headers.get("etag"); const sha = (await res.text()).trim();
    const changed = sha !== this.lastHead; this.lastHead = sha; return { sha, changed };
  }
  async tree(sha) {
    const res = await this.api(`/git/trees/${sha}?recursive=1`);
    if (!res.ok) await this.fail(res, "Reading repo tree");
    const j = await res.json(); if (j.truncated) toast("The repo is too large to list in one request, so some files may be missing.");
    return j.tree.filter(e => e.type === "blob").map(e => ({ path: e.path, sha: e.sha, size: e.size }));
  }
  async text(path, sha) {
    const cached = blobCache.get(sha); if (cached !== undefined) return cached;
    let txt;
    if (this.c.token) {
      const res = await this.api(`/git/blobs/${sha}`); if (!res.ok) await this.fail(res, "Reading " + path);
      txt = b64ToUtf8((await res.json()).content);
    } else {
      const url = `https://raw.githubusercontent.com/${this.c.owner}/${this.c.repo}/${this.lastHead || this.c.branch}/${path.split("/").map(encodeURIComponent).join("/")}`;
      const res = await fetch(url, { cache: "force-cache" }); if (!res.ok) { const e = new Error(`Reading ${path}: ${res.status}`); e.status = res.status; throw e; }
      txt = await res.text();
    }
    blobCache.put(sha, txt); return txt;
  }
  async latest(path) {
    const res = await this.api(`/contents/${path.split("/").map(encodeURIComponent).join("/")}?ref=${encodeURIComponent(this.c.branch)}`);
    if (!res.ok) await this.fail(res, "Reading latest " + path);
    const j = await res.json(); return { sha: j.sha, text: b64ToUtf8(j.content) };
  }
  async put(path, text, sha, message) {
    const res = await this.api(`/contents/${path.split("/").map(encodeURIComponent).join("/")}`, {
      method: "PUT", headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ message, content: utf8ToB64(text), sha: sha || undefined, branch: this.c.branch })
    });
    if (!res.ok) await this.fail(res, "Saving " + path);
    const j = await res.json(); blobCache.put(j.content.sha, text);
    return { sha: j.content.sha, commit: j.commit.sha };
  }
  async commits(n = 20) { const res = await this.api(`/commits?sha=${encodeURIComponent(this.c.branch)}&per_page=${n}`); if (!res.ok) await this.fail(res, "Reading commits"); return (await res.json()).map(c => ({ sha: c.sha, message: c.commit.message, date: c.commit.author?.date, author: c.commit.author?.name, url: c.html_url })); }
  async commit(sha) { const res = await this.api(`/commits/${sha}`); if (!res.ok) await this.fail(res, "Reading commit"); const c = await res.json(); return { sha, message: c.commit.message, date: c.commit.author?.date, files: (c.files || []).map(f => ({ path: f.filename, status: f.status })) }; }
  fileUrl(path) { return `https://github.com/${this.c.owner}/${this.c.repo}/blob/${this.c.branch}/${path}`; }
  get canWrite() { return !!this.c.token; }
}

/* MockSource: used for local testing (window.__MOCK__ = {files:{path:text}, commits:[]}) */
class MockSource {
  constructor(m) { this.m = m; this.n = 1; this.rate = null; this.lastHead = "mock1"; }
  hash(s) { let h = 0; for (let i = 0; i < s.length; i++) h = (h * 31 + s.charCodeAt(i)) | 0; return "m" + (h >>> 0).toString(16); }
  async head() { const sha = "mock" + this.n; const changed = sha !== this.lastHead || !this._seen; this._seen = true; this.lastHead = sha; return { sha, changed }; }
  async tree() { return Object.entries(this.m.files).map(([path, t]) => ({ path, sha: this.hash(t), size: t.length })); }
  async text(path) { return this.m.files[path]; }
  async latest(path) { const t = this.m.files[path]; return { sha: this.hash(t), text: t }; }
  async put(path, text) { this.m.files[path] = text; this.n++; this.lastHead = "mock" + this.n; return { sha: this.hash(text), commit: this.lastHead }; }
  async commits() { return this.m.commits || []; }
  async commit(sha) { return { sha, message: "mock change", files: [] }; }
  fileUrl(path) { return "#"; }
  get canWrite() { return true; }
}

const blobCache = {
  mem: new Map(),
  get(sha) { if (this.mem.has(sha)) return this.mem.get(sha); const v = store.get("blob." + sha, undefined); if (v !== undefined) this.mem.set(sha, v); return v; },
  put(sha, txt) { this.mem.set(sha, txt); if (txt.length < 150000) store.set("blob." + sha, txt); }
};

/* =========================================================================
   State + model building (generic discovery)
   ========================================================================= */
const S = {
  src: null, head: null, tree: [], byPath: new Map(), manifest: null, progress: null, progressSha: null,
  modules: [], templates: [], docs: [], topicIndex: new Map(), lastSync: 0, error: null, loading: true, headInfo: null
};

const P = () => (S.manifest && S.manifest.paths) || { modules: "03-MODULES", templates: "12-TEMPLATES-TOOLKIT", progress: "progress.json", ignore: [] };
async function readJson(path) {
  const e = S.byPath.get(path); if (!e) return null;
  try { return JSON.parse(await S.src.text(path, e.sha)); } catch (err) { console.warn("Bad JSON", path, err); return { __error: String(err.message || err) }; }
}

async function loadAll(headSha) {
  S.tree = await S.src.tree(headSha);
  S.byPath = new Map(S.tree.map(e => [e.path, e]));
  S.manifest = (await readJson("course-manifest.json")) || {};
  const paths = P();
  const progressPath = paths.progress || "progress.json";
  const pe = S.byPath.get(progressPath);
  S.progress = normalizeProgress(await readJson(progressPath));
  S.progressSha = pe ? pe.sha : null;

  // ---- modules: every folder directly under paths.modules ----
  const mroot = paths.modules + "/";
  const modDirs = [...new Set(S.tree.filter(e => e.path.startsWith(mroot)).map(e => e.path.slice(mroot.length).split("/")[0]).filter(d => d && !d.startsWith(".") && !d.startsWith("_") && S.tree.some(e => e.path.startsWith(mroot + d + "/"))))];
  S.modules = (await pool(modDirs, 8, async (dir) => {
    const base = mroot + dir + "/";
    const json = await readJson(base + "module.json");
    const files = S.tree.filter(e => e.path.startsWith(base)).map(e => e.path);
    return buildModule(dir, base, json, files);
  })).sort((a, b) => (a.order ?? 999) - (b.order ?? 999) || a.id.localeCompare(b.id));

  // ---- templates ----
  const troot = (paths.templates || "12-TEMPLATES-TOOLKIT") + "/";
  const tplFiles = S.tree.filter(e => e.path.startsWith(troot) && /^[^/]+\/template\.json$/.test(e.path.slice(troot.length))).map(e => e.path);
  S.templates = (await pool(tplFiles, 8, async (p) => { const t = await readJson(p); return t && !t.__error ? { ...t, _path: p, _dir: p.replace(/\/template\.json$/, ""), _files: S.tree.filter(e => e.path.startsWith(p.replace(/template\.json$/, ""))).length } : null; })).filter(Boolean);

  // ---- library docs: markdown outside modules/templates/ignored ----
  const ignore = new Set([...(paths.ignore || []), paths.modules, paths.templates]);
  S.docs = S.tree.filter(e => e.path.endsWith(".md") && !ignore.has(e.path.split("/")[0]) && !e.path.startsWith(".")).map(e => e.path).sort();

  // ---- topic index ----
  S.topicIndex = new Map();
  for (const m of S.modules) for (const t of m.topics) S.topicIndex.set(t.id, { module: m, topic: t });
}

function buildModule(dir, base, json, files) {
  const ok = json && !json.__error;
  const lessonFiles = files.filter(p => p.startsWith(base + "lessons/") && p.endsWith(".md"));
  const lessonById = new Map();
  for (const p of lessonFiles) { const m = p.slice((base + "lessons/").length).match(/^(\d{2}\.\d{2})/); if (m && !lessonById.has(m[1])) lessonById.set(m[1], p); }
  let topics;
  if (ok && Array.isArray(json.topics)) {
    topics = json.topics.map(t => ({ ...t, lessonPath: t.lesson && files.includes(base + t.lesson) ? base + t.lesson : lessonById.get(t.id) || null }));
  } else {
    // No module.json: derive topics from lesson files so new content still shows
    topics = lessonFiles.map(p => { const name = p.split("/").pop().replace(/\.md$/, ""); const m = name.match(/^(\d{2}\.\d{2})-?(.*)$/); return { id: m ? m[1] : name, title: humanize(m ? m[2] : name), concepts: [], lessonPath: p }; });
  }
  const matched = new Set(topics.map(t => t.lessonPath).filter(Boolean));
  const num = parseInt(dir, 10);
  return {
    ...(ok ? json : {}), id: dir, _base: base, _jsonError: json && json.__error, _hasJson: ok,
    order: ok && json.order != null ? json.order : (isNaN(num) ? 999 : num),
    title: (ok && json.title) || humanize(dir), topics,
    extraLessons: lessonFiles.filter(p => !matched.has(p)),
    labFiles: files.filter(p => p.startsWith(base + "labs/")),
    codeFiles: files.filter(p => p.startsWith(base + "code/")),
    otherFiles: files.filter(p => !p.startsWith(base + "lessons/") && !p.startsWith(base + "labs/") && !p.startsWith(base + "code/"))
  };
}

function normalizeProgress(p) {
  p = p && !p.__error ? p : {};
  const out = { schema: "agentic-course/progress@1", learner: p.learner || "", checkpoint: p.checkpoint || {}, topics: p.topics || {}, labs: p.labs || {}, log: Array.isArray(p.log) ? p.log : [], ...p };
  out.work = out.work || {};     // assignment / mini-project status per module: { "<moduleId>": { assignment: "done", miniProject: "in-progress" } }
  out.gates = out.gates || {};   // quality-gate checklist per module: { "<moduleId>": [0, 2] } = indices ticked
  return out;
}

/* ---------- derived stats ---------- */
const tStatus = (id) => (S.progress.topics[id] && S.progress.topics[id].status) || "todo";
const lStatus = (id) => (S.progress.labs[id] && S.progress.labs[id].status) || "todo";
function modStats(m) {
  const c = { total: 0, done: 0, "in-progress": 0, review: 0, skipped: 0, todo: 0, ready: 0 };
  for (const t of m.topics) { const s = tStatus(t.id); c.total++; c[s] = (c[s] || 0) + 1; if (t.lessonPath) c.ready++; }
  const denom = c.total - c.skipped; c.pct = denom ? Math.round((c.done / denom) * 100) : 0; return c;
}
function allStats() {
  const c = { total: 0, done: 0, "in-progress": 0, review: 0, skipped: 0, ready: 0, hours: 0, hoursDone: 0 };
  for (const m of S.modules) { const s = modStats(m); for (const k of ["total", "done", "in-progress", "review", "skipped", "ready"]) c[k] += s[k] || 0; const h = +m.estimatedHours || 0; c.hours += h; const d = s.total - s.skipped; c.hoursDone += d ? h * s.done / d : 0; }
  const denom = c.total - c.skipped; c.pct = denom ? (c.done / denom) * 100 : 0; return c;
}
function orderedTopics() { const out = []; for (const m of S.modules) for (const t of m.topics) out.push({ m, t }); return out; }
function nextTopics(n = 5) {
  const all = orderedTopics(); const cp = S.progress.checkpoint || {};
  let start = all.findIndex(x => x.t.id === cp.topic); if (start < 0) start = 0;
  return all.slice(start).filter(x => !["done", "skipped"].includes(tStatus(x.t.id))).slice(0, n);
}
function phaseOf(id) { return (S.manifest.phases || []).find(p => p.id === id); }

/* =========================================================================
   Progress writes: optimistic ops, batched into one commit, conflict-merge
   ========================================================================= */
let pendingOps = [], flushTimer = null, saving = false;
function applyOps(p, ops) {
  for (const op of ops) {
    if (op.type === "topic") { p.topics[op.id] = { ...(p.topics[op.id] || {}), status: op.status, updatedAt: op.at }; if (op.status === "todo") delete p.topics[op.id]; }
    if (op.type === "lab") { p.labs[op.id] = { status: op.status, updatedAt: op.at }; if (op.status === "todo") delete p.labs[op.id]; }
    if (op.type === "checkpoint") p.checkpoint = { module: op.module, topic: op.topic, note: op.note || "", updatedAt: op.at };
    if (op.type === "work") { p.work = p.work || {}; p.work[op.module] = { ...(p.work[op.module] || {}), [op.kind]: op.status }; }
    if (op.type === "gate") { p.gates = p.gates || {}; const s = new Set(p.gates[op.module] || []); op.checked ? s.add(op.index) : s.delete(op.index); p.gates[op.module] = [...s].sort((x, y) => x - y); }
    if (op.log) { p.log.push({ at: op.at, by: "dashboard", event: op.log }); if (p.log.length > 500) p.log = p.log.slice(-500); }
  }
  return p;
}
function queue(op) {
  if (!S.src.canWrite) { toast("Add a GitHub token in Settings to save progress."); openSettings(); return; }
  op.at = nowIso(); applyOps(S.progress, [op]); pendingOps.push(op); render(); setSync("busy", "Saving…");
  clearTimeout(flushTimer); flushTimer = setTimeout(flush, 1200);
}
async function flush() {
  if (saving) { flushTimer = setTimeout(flush, 800); return; }
  const ops = pendingOps; pendingOps = []; if (!ops.length) return; saving = true;
  const path = P().progress || "progress.json";
  const msg = "progress: " + (ops.length === 1 ? (ops[0].log || "update") : `${ops.length} updates`) + " [dashboard]";
  try {
    let res;
    try { res = await S.src.put(path, JSON.stringify(S.progress, null, 2) + "\n", S.progressSha, msg); }
    catch (e) {
      if (![409, 422].includes(e.status)) throw e;
      const latest = await S.src.latest(path);                       // someone else pushed: merge our ops onto theirs
      S.progress = applyOps(normalizeProgress(JSON.parse(latest.text)), ops);
      res = await S.src.put(path, JSON.stringify(S.progress, null, 2) + "\n", latest.sha, msg);
    }
    S.progressSha = res.sha; const e = S.byPath.get(path); if (e) e.sha = res.sha;
    if (S.src.lastHead !== undefined) { S.src.lastHead = res.commit; S.src.etag = null; } S.head = res.commit;
    setSync("live", "Saved"); toast("Saved to progress.json", 2200);
  } catch (e) {
    pendingOps = ops.concat(pendingOps); setSync("err", "Save failed"); toast("Could not save (" + e.message + "). Your change is kept and will be retried with the next one.", 7000);
  } finally { saving = false; render(); }
}
function setTopic(id, status) { const x = S.topicIndex.get(id); queue({ type: "topic", id, status, log: `${id} → ${STATUS_LABEL[status]}${x ? " (" + x.topic.title + ")" : ""}` }); }
function setLab(id, status) { queue({ type: "lab", id, status, log: `Lab ${id} → ${STATUS_LABEL[status]}` }); }
function setWork(moduleId, kind, status) { queue({ type: "work", module: moduleId, kind, status, log: `${moduleId} ${kind === "miniProject" ? "mini-project" : kind} → ${STATUS_LABEL[status]}` }); }
function setGate(moduleId, index, checked) { queue({ type: "gate", module: moduleId, index, checked, log: `${moduleId} quality gate ${index + 1} ${checked ? "ticked" : "unticked"}` }); }
const workStatus = (moduleId, kind) => ((S.progress.work || {})[moduleId] || {})[kind] || "todo";
const gateTicked = (moduleId) => new Set((S.progress.gates || {})[moduleId] || []);
function setCheckpoint(moduleId, topicId, note) { queue({ type: "checkpoint", module: moduleId, topic: topicId, note, log: `Checkpoint → ${topicId}` }); }
function doneAndAdvance() {
  const cp = S.progress.checkpoint || {}; if (!cp.topic) return;
  const all = orderedTopics(); const i = all.findIndex(x => x.t.id === cp.topic);
  const nxt = all.slice(i + 1).find(x => !["done", "skipped"].includes(tStatus(x.t.id)));
  setTopic(cp.topic, "done"); if (nxt) setCheckpoint(nxt.m.id, nxt.t.id, "");
}
function checkpointPrompt(topicId) {
  const x = S.topicIndex.get(topicId); if (!x) return `Continue from my checkpoint in progress.json.`;
  return `Checkpoint ${x.topic.id}: continue.\nModule: ${x.module.id} (${x.module.title})\nTopic: ${x.topic.id} ${x.topic.title}\n\nRead progress.json and ${x.module._base}module.json, create the lesson files for this topic following 02-LEARNING-CONTRACT/LESSON-TEMPLATE.md, update progress.json, then teach me step by step.`;
}
async function copy(text) { try { await navigator.clipboard.writeText(text); toast("Prompt copied. Paste it into your chat with Claude."); } catch { showCopyFallback(text); } }

/* =========================================================================
   Sync loop
   ========================================================================= */
let pollTimer = null;
async function sync(manual = false) {
  try {
    if (!manual && document.hidden) return;
    setSync("busy", "Checking…");
    const h = await S.src.head();
    if (h.changed || manual || !S.manifest) {
      const prevTree = new Map(S.tree.map(e => [e.path, e.sha])); const first = !S.manifest;
      await loadAll(h.sha); S.head = h.sha; S.error = null; S.loading = false;
      if (!first) {
        const changed = S.tree.filter(e => prevTree.get(e.path) !== e.sha).map(e => e.path);
        const added = S.tree.filter(e => !prevTree.has(e.path)).length;
        if (changed.length && h.changed) {
          let msg = ""; try { const c = await S.src.commit(h.sha); S.headInfo = c; msg = c.message.split("\n")[0]; } catch { }
          toast(`Updated from GitHub${msg ? ": " + msg : ""}. ${changed.length} file${changed.length > 1 ? "s" : ""} changed, ${added} new.`, 6000);
        }
      }
      render();
    }
    S.lastSync = Date.now();
    setSync("live", "Up to date");
  } catch (e) {
    S.error = e; S.loading = false; setSync("err", e.status === 404 ? "Repo not found" : e.status === 401 ? "Token rejected" : e.status === 403 ? "Rate limited" : "Offline");
    render();
  }
}
// Without a token the API allows 60 calls/hour, so poll at most every 2 minutes.
function startPolling() { clearInterval(pollTimer); const sec = Math.max(cfg.token || window.__MOCK__ ? 15 : 120, +cfg.pollSec || 60); pollTimer = setInterval(() => sync(false), sec * 1000); }
document.addEventListener("visibilitychange", () => { if (!document.hidden && Date.now() - S.lastSync > 15000) sync(false); });

