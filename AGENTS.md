# AI System Design Research (agent instructions)

> Canonical instructions for ANY AI coding tool (Claude Code, OpenCode, Codex, Cursor...).
> `CLAUDE.md` just imports this file. Edit here only.

Goal: document how real companies build LLM / agent systems (architecture, databases,
how agents and tools are exposed, models, evals, guardrails) using ONLY public sources.
Ultimate purpose: prepare for AI Engineer / AI integration interviews. Tie findings to interview skills.

## Start here
Read `docs/next-steps.md` first: it says where the work stands and what to do next.

## Layout
- `research/backlog.md`      – use cases and open questions to investigate
- `research/topics/<slug>.md` – one finished write-up per topic (use the template)
- `research/templates/topic.md` – note template
- `research/sources/index.md` – running log of every source read (URL, date, reliability)
- `tools/research.py`        – tool-neutral search CLI (works from any agent or a plain shell)
- `experiments/`             – Colab / GPU notebooks (see experiments/README.md)
- `docs/next-steps.md`       – progress + roadmap (update when a step is done)
- `docs/chatbot-memory-explained.md` – beginner explainer (UNVERIFIED until researched)
- `docs/interview-prep-map.md` – categories, recurring question types, study plan
- `docs/mac-setup.md`        – local setup + switching AI tools
- `scripts/setup-mac.sh`     – one-command local setup
- `.claude/agents/researcher.md`, `.claude/commands/research.md` – Claude Code wrappers around the procedure below

## Rules
1. Every factual claim cites a URL. Mark each claim: **[confirmed]** (company's own
   post/talk/docs), **[reported]** (third-party), or **[inferred]** (my guess, say why).
2. Never present background knowledge as research. If it was not read this session, label it [unverified].
3. Prefer primary sources: engineering blogs, conference talks, papers, docs, open-source repos.
4. Record gaps explicitly ("not publicly disclosed") instead of filling them in.

## Tooling
- `tools/research.py` – a small stdlib-only research CLI (Tavily search + r.jina.ai page fetch,
  7-day cache, zero LLM calls). Sends the key as a Bearer header from `TAVILY_API_KEY`.
  Locally: export your own key. (In a Claude cloud session a proxy injects the real key, so any
  placeholder value works.) If the CLI fails, use the tool's built-in web search/fetch instead.
  Budgets: quick ~3 / standard ~10 / deep ~20 credits. Output goes to `research/runs/` (gitignored).

## Research procedure (any tool follows this; Claude Code's `researcher` subagent wraps it)
1. **Scope**: restate the topic as 3-6 concrete questions. Always cover: architecture/orchestration,
   data stores (vector DB, relational, cache, ingestion), how agents/tools are exposed (function calling,
   MCP, internal gateway, APIs), models and routing, evals and guardrails, scale/latency/cost, team and roles.
2. **Search wide**: run `python3 tools/research.py "<topic>" --budget standard --out research/runs/<slug>`,
   read `evidence.json`; then add varied web searches (engineering blogs, talks, case studies, GitHub, job postings).
3. **Read primary sources** in full. Search snippets alone do not count as read.
4. **Log** each source in research/sources/index.md: `date | URL | type | reliability | takeaway`.
5. **Write** research/topics/<slug>.md from research/templates/topic.md. Each claim: URL + tag.
   Add an architecture sketch only if sources support it.
6. **Gaps**: list what is not publicly known and suggested next searches.
7. Update research/backlog.md. Report back in under 200 words, not the whole note.

## PUBLIC REPO – hard rules
This repository is public. Everything committed is world-readable and stays in git history.
1. Never commit secrets: API keys, tokens, `.env`, credentials. Keys come from environment variables only.
2. Never commit personal or private info: names, emails, local paths, private repo names, internal URLs, session links.
3. Only use public sources. Do not include content from paywalled, login-gated, or confidential material.
4. Respect copyright: summarize in your own words and cite the URL. Quote at most a short sentence.
   Raw fetched pages live in `research/runs/` (gitignored) and must never be committed.
5. Don't present non-public details about a company's systems as fact. If it isn't public, record it as a gap.
6. Before any commit, run `git diff --cached` and scan for the above.
