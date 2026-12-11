# Interviews at AI-native companies (frontier labs and AI-first startups)

_Researched: 2026-12-11 · Confidence: medium for Anthropic, OpenAI, Sierra, Perplexity (company pages read); low for Cursor, Decagon, Glean, Harvey, Cohere, Mistral, Hugging Face (third-party only) · Tags: interviews, AI engineer, applied AI, hiring_

Scope: public material only. No leaked or NDA-bound content. No individual candidates or interviewers named. Everything is paraphrased. Third-party prep sites are commercial and often conflict with each other, so treat round counts as approximate.

## TL;DR
- Company-published material is thin. The useful primary sources are OpenAI's interview guide, Anthropic's candidate AI-use guidance and its take-home engineering post, Sierra's "AI-native interview" post, and Perplexity's interview-resources page. Everything else (Cursor, Decagon, Glean, Harvey, Cohere, Mistral, Hugging Face) is candidate-reported or aggregator material.
- The trend is away from LeetCode and toward work-like rounds: building a product with AI tools (Sierra), agentic coding (Perplexity), real-codebase work trials (Cursor, reported), AI-allowed take-homes (Anthropic perf team), plus system design, debugging and project deep dives.
- Mission and values screening is a distinct, heavily weighted step at the frontier labs (Anthropic values round, OpenAI mission interview pilot).
- Rules on AI use differ per round, so always ask the recruiter. Anthropic bans AI in live interviews and take-homes unless told otherwise. OpenAI and Perplexity vary by format.
- Prep priorities: one end-to-end project you can defend in depth, a small framework-free tool-calling agent, system design framed around LLM serving/agents, debugging unfamiliar code, and a reasoned view on safety/evals.

## Questions
1. What is each company's loop, round by round?
2. What does the company itself publish versus what do candidates report?
3. What is emphasized (shipping speed, evals, agents, product sense, debugging, fundamentals)?
4. How should one prepare for this category?
5. What is not publicly known?

## Official vs candidate-reported: loop structure

### OpenAI
- [confirmed] Stages: application/resume review (reply typically within about a week), intro call with recruiter or hiring manager, a skills assessment (pair coding, take-home or technical tests; possibly more than one), final interviews of about 4-6 hours across 1-2 days with 4-6 interviewers (mostly virtual, optional San Francisco onsite), decision within about a week, references possible. https://openai.com/interview-guide/
- [confirmed] Assessed: how you approach problems and explain reasoning, collaboration, and for engineers, well-designed solutions, quality code, performance and test coverage. Suggested reading includes the Deep Learning Book and Spinning Up in Deep RL. AI-tool rules vary per interview and the recruiter explains them. https://openai.com/interview-guide/
- [reported] OpenAI is piloting a "mission interview" starting with marketing and HR teams: run by someone outside the hiring team, probes judgment and tradeoff reasoning, disagreement welcome. Not confirmed for engineering roles. https://fortune.com/2026/10/05/openai-piloting-mission-interview-for-job-candidates/

### Anthropic
- [confirmed] AI-use policy by stage: write application drafts yourself (Claude may polish); no AI on take-homes unless Anthropic says so; AI encouraged for interview prep; no AI in live interviews unless told otherwise; Anthropic says Claude does not make hiring decisions. https://www.anthropic.com/candidate-ai-guidance
- [confirmed] Performance-engineering take-home (simulated accelerator optimization): started early 2024, time limit cut from 4h to 2h, AI use explicitly allowed for this test, redesigned three times as models caught up; assesses optimization, system insight, debugging and building your own tooling. Anthropic published the original and invites people to beat its best Claude score. https://www.anthropic.com/engineering/AI-resistant-technical-evaluations
- [reported] Loop for SWE-type roles: recruiter screen (~30 min, motivation and why Anthropic), CodeSignal-style coding assessment (60-90 min, sometimes skipped for referrals), then 4-5 hours: hiring manager call (past project deep dive), coding, system design in a shared doc, second coding, and a separate values round with non-technical interviewers. Timeline reports range roughly 2-6 weeks. https://interviewing.io/anthropic-interview-questions , https://www.aced.io/companies/anthropic
- [reported] Another summary adds a project presentation round, a behavioral/execution round with a senior leader, and ML/safety-flavored questions for ML roles; says Anthropic does not give interview feedback and allows reapplication after 12 months. https://www.aced.io/companies/anthropic
- [reported] Anthropic is piloting an AI-assisted interview that assesses how you build alongside AI. https://interviewing.io/anthropic-interview-questions

### Sierra
- [confirmed] Sierra replaced its coding/algorithms rounds because coding agents do much of the typing. New loop: (1) AI-native onsite: define a product in your own domain, then build it alone for about 2 hours with any AI tools, then demo and review (code, data model, path to production, how you used AI); (2) system design replaces the online coding screen; (3) a debugging interview is in pilot: review and improve a colleague's draft PR in a mid-size codebase, AI policy undecided. Interviews are run in pairs for calibration. https://sierra.ai/blog/the-ai-native-interview
- [confirmed] Signals: initiative, ownership, judgment, product thinking, scoping, readiness for production, effective AI use. https://sierra.ai/blog/the-ai-native-interview
- [reported] Agent engineer path (pre-change description): recruiter screen, 60-min technical screen, take-home building a customer-support agent for a fictional client with a basic tool-calling loop, then onsite of debugging (TypeScript/React), agent presentation (walk through take-home plus explain a topic to a non-technical audience), and a hiring-manager behavioral. Sierra says the format changed in 2026, so confirm with the recruiter. https://www.aced.io/guides/sierra-agent-engineer-interview

### Perplexity
- [confirmed] Round menu (each role gets a different mix, recruiter confirms): practical online assessment, hands-on live coding, "spike" round (self-directed coding plus architecture and product/system design), agentic coding with frontier coding agents, system design, and core-expertise depth. Usually at least one non-technical round. Engineering leadership curates loops. Cheating tools (AI overlays, real-time audio help, hidden monitors) prohibited. https://interviewresources.perplexity.ai/
- [reported] Product judgment weighted heavily alongside engineering; AI search/RAG topics expected. Third-party and unverified. https://www.techinterview.org/companies/perplexity/?format=md

### Cursor / Anysphere
- [reported] No company-published loop found. Third-party guides describe recruiter screen, one to three technical phone screens, sometimes a 4-8 hour take-home for senior roles, then a paid onsite work trial on a real project (one day to two days depending on source). A search result attributes to the CEO that all engineering and design hires do a two-day work trial described as a cultural interview; I did not read the primary statement. https://www.techinterview.org/companies/cursor/ , https://www.tryexponent.com/guides/cursor-software-engineer-interview (round counts there are unsourced and the page has internal inconsistencies)
- [reported] Prep guide claims heavy personal use of Cursor and informed comparison with competing tools is decisive. Unverified, single aggregator. https://www.techinterview.org/companies/cursor/

### Others (low confidence, aggregator only)
- Decagon [reported]: recruiter screen, ~45 min coding screen, ~4-round onsite (AI coding, system design, deep dive, behavioral), 3-4 weeks. Beware old Glassdoor results for an unrelated company with the same name. https://www.designgurus.io/answers/detail/what-is-the-decagon-interview-process-like-round-by-round
- Glean [reported]: recruiter screen, 1-2 technical phone screens, virtual onsite of 4-5 sessions, 2-4 weeks; not strictly LeetCode style. Glean's own recruitment FAQ page was a placeholder when fetched. https://www.designgurus.io/answers/detail/what-is-the-glean-interview-process-like-round-by-round
- Mistral [reported]: recruiter screen, PyTorch coding, code review, LLM quiz, project/fit discussion. https://www.interviewquery.com/guides/mistral-ai-ai-engineer
- Cohere [reported]: recruiter screen, two Python/Go technical rounds, ML or system design deep dive, behavioral, team match, possibly a presentation. https://www.techinterview.org/post/3233474931/cohere-interview-process-2026/
- Hugging Face [reported]: practical medium coding, 1-2 domain-depth rounds, sometimes 2-4 hour take-home. Harvey: no detail found. https://www.techinterview.org/ai-startup-interview-difficulty-index/

## Example questions by round
All paraphrased; all [reported] unless noted; sources are aggregators of candidate accounts.

- **Recruiter screen:** Why this company specifically? Which languages are you strongest in? What draws you to the mission? (Anthropic, Sierra) https://interviewing.io/anthropic-interview-questions , https://www.aced.io/guides/sierra-agent-engineer-interview
- **Coding:** Build an LRU cache with later extensions; a multithreaded web crawler; a banking-style system with progressively added transaction types; stage-wise requirements where clean extensible code pays off (Anthropic). Detect circular references in a spreadsheet (Sierra screen). https://www.aced.io/companies/anthropic , https://www.aced.io/guides/sierra-agent-engineer-interview
- **Agent/take-home:** Build a support agent with a hand-written tool-call loop; which two features first and why; what to monitor in production (Sierra). https://www.aced.io/guides/sierra-agent-engineer-interview
- **System design:** LLM inference batching, queuing and GPU utilization; API for sampling from large models; distribute a large file to thousands of hosts (Anthropic). Agentic subscription-cancellation flow (Sierra). Tab-prediction with a sub-100ms latency budget (Cursor, unverified aggregator). https://interviewing.io/anthropic-interview-questions , https://www.aced.io/companies/anthropic , https://www.techinterview.org/companies/cursor/
- **Debugging:** Fix bugs in a TypeScript/React app and explain each one's customer impact; review a colleague's draft PR that adds a cross-cutting feature (Sierra; latter [confirmed] as pilot format). https://sierra.ai/blog/the-ai-native-interview
- **Project deep dive / hiring manager:** Walk through a past project, implementation details, tradeoffs, what you would change (Anthropic); present your agent and explain a topic to a non-technical audience (Sierra).
- **AI/technical judgment:** Handling hallucinations in deployed models; safety in consumer products; ethical risks of agentic AI in high-stakes settings; your prompt-engineering approach (Anthropic). https://www.aced.io/companies/anthropic
- **Values/mission:** A time you faced an ethical tension; building something against your values; raising a safety concern despite delivery pressure; how you felt then and now; a concrete criticism of the company's approach. Candidates describe it as personal and reflective. (Anthropic) https://interviewing.io/anthropic-interview-questions , https://www.aced.io/companies/anthropic
- **Behavioral:** Team disagreement, conflict, bold decisions, prioritization, cross-functional work, ownership.
- **Fundamentals (ML roles):** PyTorch coding, LLM concepts quiz (Mistral); MCP tool use, long-context memory, data cleaning (Anthropic ML loops).

## What they emphasize
- Shipping and ownership under time limits: Sierra [confirmed] scores scoping, pivoting and production readiness. https://sierra.ai/blog/the-ai-native-interview
- Working effectively with AI tools: Sierra and Perplexity [confirmed] include rounds using coding agents; Anthropic's perf take-home [confirmed] allowed AI and now tests tooling judgment. https://interviewresources.perplexity.ai/ , https://www.anthropic.com/engineering/AI-resistant-technical-evaluations
- Mission/values and honest reasoning: OpenAI [confirmed] lists mission alignment and openness to feedback; Anthropic's values round [reported] is a frequent failure point. https://openai.com/interview-guide/
- Communication: explaining reasoning (OpenAI [confirmed]), presenting to non-technical audiences (Sierra [reported]).
- Evals, latency/cost reasoning, LLM product sense: [inferred] from question types (system design for inference, support-agent monitoring) and aggregator claims; no company states an evals rubric publicly.

## How to prepare (category-specific) [inferred] from the sources above
1. Read the company's own interview and AI-policy pages first, then ask the recruiter per round whether AI tools are allowed.
2. Practice build-under-time: scope a small AI product in about 2 hours with a coding agent, demo it, and narrate data model, extensibility, path to production and how you used AI.
3. Write a framework-free tool-calling agent loop (function calling, retries, guardrails, logging) and be ready to say what you would monitor and how you would eval it.
4. System design: LLM serving (batching, queuing, KV/GPU limits), RAG, agent orchestration, with latency and cost numbers.
5. Debugging drills: review unfamiliar code and PRs aloud, tie bugs to user impact.
6. One flagship project you can defend in depth, including mistakes and tradeoffs.
7. Values/mission: read the company's charter or published safety writing; prepare real stories and a reasoned critique rather than enthusiasm.
8. Keep basics sharp (Python, concurrency, data structures) since screens still include them at Anthropic, Decagon, Cursor (reported).
9. Use the company's product heavily if applying to a product company (Cursor, Perplexity).

## Gaps (not publicly disclosed)
- Scoring rubrics, pass rates, level calibration, and exact current loops per role; companies say loops vary by team.
- Whether Anthropic's AI-assisted pilot and OpenAI's mission interview extend to engineering roles.
- Primary statements from Cursor, Decagon, Glean, Harvey, Cohere, Mistral and Hugging Face on process (none found).
- Whether Sierra's debugging round allows AI.
- Suggested next searches: company recruiting blog posts, Cursor CEO podcast remarks on work trials, OpenAI forum recruiting talk, Harvey and Hugging Face careers pages, Glean's real careers FAQ, Reddit/Blind threads (not fetched here).

## Sources
- [confirmed] OpenAI stages, assessment, AI policy → https://openai.com/interview-guide/
- [reported] OpenAI mission interview pilot → https://fortune.com/2026/10/05/openai-piloting-mission-interview-for-job-candidates/
- [confirmed] Anthropic AI-use rules in hiring → https://www.anthropic.com/candidate-ai-guidance
- [confirmed] Anthropic take-home design and redesign → https://www.anthropic.com/engineering/AI-resistant-technical-evaluations
- [reported] Anthropic loop and questions → https://interviewing.io/anthropic-interview-questions
- [reported] Anthropic loop table, questions, prep → https://www.aced.io/companies/anthropic
- [confirmed] Sierra AI-native interview → https://sierra.ai/blog/the-ai-native-interview
- [reported] Sierra agent engineer loop → https://www.aced.io/guides/sierra-agent-engineer-interview
- [confirmed] Perplexity round formats and integrity policy → https://interviewresources.perplexity.ai/
- [reported] Perplexity, Cursor guides (low reliability) → https://www.techinterview.org/companies/perplexity/?format=md , https://www.techinterview.org/companies/cursor/ , https://www.tryexponent.com/guides/cursor-software-engineer-interview
- [reported] Decagon, Glean → https://www.designgurus.io/answers/detail/what-is-the-decagon-interview-process-like-round-by-round , https://www.designgurus.io/answers/detail/what-is-the-glean-interview-process-like-round-by-round
- [reported] Mistral, Cohere, Hugging Face → https://www.interviewquery.com/guides/mistral-ai-ai-engineer , https://www.techinterview.org/post/3233474931/cohere-interview-process-2026/ , https://www.techinterview.org/ai-startup-interview-difficulty-index/
- Note: Cursor work-trial and Hugging Face/Harvey details come from search-result summaries, not full page reads.
