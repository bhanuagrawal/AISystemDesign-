# AI System Design Research

Goal: document how real companies build LLM / agent systems (architecture, databases,
how agents and tools are exposed, models, evals, guardrails) using ONLY public sources.

## Layout
- `research/backlog.md`      – use cases and open questions to investigate
- `research/topics/<slug>.md` – one finished write-up per topic (use the template)
- `research/templates/topic.md` – note template
- `research/sources/index.md` – running log of every source read (URL, date, reliability)
- `.claude/agents/researcher.md` – the research subagent
- `.claude/commands/research.md` – `/research <topic>` runs that agent

## Rules
1. Every factual claim cites a URL. Mark each claim: **[confirmed]** (company's own
   post/talk/docs), **[reported]** (third-party), or **[inferred]** (my guess, say why).
2. Never present background knowledge as research. If it was not read this session, label it [unverified].
3. Prefer primary sources: engineering blogs, conference talks, papers, docs, open-source repos.
4. Record gaps explicitly ("not publicly disclosed") instead of filling them in.

## Tooling
- `tools/research.py` – a small stdlib-only research CLI (Tavily search + r.jina.ai page fetch,
  7-day cache, zero LLM calls). Sends the key as a Bearer header. In the cloud session the proxy injects the real key, so run it with a placeholder: `TAVILY_API_KEY=proxy-injected python3 tools/research.py ...`. Locally, export your real key. If neither works, use WebSearch/WebFetch.
  Budgets: quick ~3 / standard ~10 / deep ~20 credits. Output goes to `research/runs/` (gitignored).

## PUBLIC REPO – hard rules
This repository is public. Everything committed is world-readable and stays in git history.
1. Never commit secrets: API keys, tokens, `.env`, credentials. Keys come from environment variables only.
2. Never commit personal or private info: names, emails, local paths, private repo names, internal URLs, session links.
3. Only use public sources. Do not include content from paywalled, login-gated, or confidential material.
4. Respect copyright: summarize in your own words and cite the URL. Quote at most a short sentence.
   Raw fetched pages live in `research/runs/` (gitignored) and must never be committed.
5. Don't present non-public details about a company's systems as fact. If it isn't public, record it as a gap.
6. Before any commit, run `git diff --cached` and scan for the above.
