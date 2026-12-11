# Interview prep map: AI Engineer / AI integration roles

Synthesis of the three interview notes in `research/topics/` (interviews-ai-native.md,
interviews-big-tech.md, interviews-ai-integration.md). Read those for sources and example questions.

> **Reliability warning.** Very few companies publish their loops. Most round counts and example
> questions come from commercial prep sites and candidate reports, so treat them as approximate and
> ask the recruiter for the exact rounds. Items marked [inferred] are my synthesis, not a source's claim.

## 1. Three kinds of companies

### A. AI-native (frontier labs, AI-first startups)
Examples researched: OpenAI, Anthropic, Sierra, Perplexity, Cursor, Decagon, Glean.
- **Loop:** recruiter screen, a practical assessment (take-home, pair coding or build task), then 4 to 6 hours of final rounds.
- **Signature rounds:** build a small product in about 2 hours with AI tools (Sierra, confirmed); agentic coding and a self-directed "spike" round (Perplexity, confirmed); debugging someone's PR; a separate values or mission round (Anthropic, reported; OpenAI piloting, reported).
- **Trend:** moving away from pure LeetCode toward work-like rounds. AI-tool rules differ per round (Anthropic bans AI in live interviews and take-homes unless told; Sierra and Perplexity use it in some rounds).
- **They look for:** shipping speed, ownership, judgment, scoping, production readiness, honest reasoning about safety and evals.
- **Confidence:** medium for the four with company pages; low for the rest.

### B. Big tech and large product companies
Examples researched: Amazon (official page), Meta and Google (third-party), Microsoft (weak).
- **Loop:** the classic SWE skeleton (screens, 4 to 6 rounds of 45 to 60 min, committee or debrief), with some rounds swapped for ML/LLM design, ML fundamentals and domain depth.
- **Signature rounds:** DSA coding; ML/LLM system design (RAG chatbot, enterprise Q&A, recommendation); behavioral (Amazon Leadership Principles in nearly every round); Meta reportedly added an AI-assisted coding round (Oct 2025).
- **They look for:** fundamentals, structured design with trade-offs, behavioral stories with metrics.
- **Confidence:** low to medium. Google and Microsoft official pages were not readable.

### C. Enterprise AI integration and solutions roles
Examples researched: forward-deployed engineers (Palantir, OpenAI, Anthropic), cloud solutions architects (AWS, Google Cloud), consulting and IT services, in-house bank and insurer teams.
- **Loop:** 5 to 8 stages over about 3 to 6 weeks (reported): hiring-manager or project screen, practical coding, customer-deployment system design, an open-ended decomposition case, a client role-play, behavioral.
- **Signature rounds:** decomposition case (reported as the most common failure point), client simulation (for example telling a CTO a deployment slipped), design under constraints like HIPAA or a private VPC.
- **They look for:** scoping, integration plumbing (auth, data movement, failure handling), communication, governance in regulated industries.
- **Confidence:** low to medium. Consulting and IT services (Accenture, Deloitte, Infosys, TCS and similar): no usable sources found at all.

## 2. Question types that recur across all three
Ranked by how many categories they appear in.
1. **LLM / RAG system design:** RAG over a private knowledge base, chatbot, document Q&A, agent flows. Follow-ups: cost and latency, hallucination control, freshness of documents, multi-tenant security, tracing.
2. **Project deep dive:** walk through a past project, tradeoffs, what broke, what you would change.
3. **Practical coding:** the style differs (puzzles at big tech; messy real inputs, rate limiters, extensible multi-part builds at AI-native and FDE).
4. **Behavioral:** STAR stories with metrics (Amazon), conflict and ownership, values and ethics (Anthropic).
5. **Agent and tool-calling build:** write a tool-call loop by hand, say what you would monitor (Sierra, OpenAI FDE; reported).
6. **Evals, safety and failure handling:** how do you know it works, prompt injection, 10x traffic, hallucination.
7. **Customer scenario and decomposition** (category C mainly).
8. **AI-assisted coding or debugging** (Sierra, Perplexity, Meta; Anthropic pilot).
9. **ML fundamentals** (category B, ML-flavored roles).

## 3. Study plan mapped to this repo
Each item links a skill to something already in the repo or to a next step.

| Skill | What to do | Where |
|---|---|---|
| LLM/RAG/agent design vocabulary | Study real systems, practice drawing them | research/topics/customer-support-agents.md, docs/chatbot-memory-explained.md |
| Memory and sessions | Verify the explainer against official docs | docs/next-steps.md step 1 |
| Agent loop from scratch | Build a framework-free tool-calling agent with logging | experiments/ (new notebook) |
| Evals | Add a tiny eval set to that agent and compare prompt versions | experiments/ |
| Flagship project | One end-to-end project you can defend in depth | decide after choosing a target category |
| Behavioral | Write 6 to 8 STAR stories of 60 to 90 seconds | docs/ (private notes, do not commit personal stories) |
| Fundamentals | Keep Python, concurrency, data structures sharp | outside the repo |
| Decomposition cases | Practice scoping vague customer problems aloud | after the RAG and agent items |

## 4. What the roles actually are (research/topics/ai-engineer-roles.md)
Confidence: medium for the title taxonomy, low to medium for counts (only 12 postings read, many from aggregator mirrors).
- **"AI Engineer" is mostly software engineering with models as a component:** calling APIs, retrieval, agents, evals, production deployment. Training models is optional (Latent Space essay, confirmed). Of 12 postings read, 1 needed post-training (Glean); the rest were API, orchestration, eval or integration work.
- **Titles are inconsistent.** "AI Engineer" means post-training at Glean, customer agent consulting at LangChain, and backend orchestration at Salesforce. Read the responsibilities, not the title.
- **The "integration" titles** are Forward Deployed Engineer and Applied AI / Solutions Architect (OpenAI, Anthropic, Glean, Microsoft): prototypes and production systems inside customer environments.
- **Skills that recur** in the 12 postings (agent's own tally): evals in about 8, agents and tool use in about 7, Python nearly everywhere. RAG and MCP show up less often (a few postings each). A separate 3,449-posting analysis from one job board reports RAG 40%, AWS 37%, Azure 33%, LangChain 25%, GCP 25%.
- Evals are the most-emphasized differentiator, which matches the interview questions above.

## 5. Gaps and next research
- Google and Microsoft official guidance; Apple, Uber, Salesforce, Atlassian and others not covered.
- Consulting and IT services interviews: nothing found.
- No real examples found for LLM gateway or eval-pipeline design questions at big tech.
- Reddit and Blind were not read.

## 6. Decisions that change what to research next
- Which category is the main target (A, B, C or a mix)?
- Region and seniority level (loops and company lists differ a lot).
