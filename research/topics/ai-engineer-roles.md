# What AI Engineers / AI integration engineers actually build day to day

_Researched: 2026-12-11 · Confidence: medium (title taxonomy and trends) / low-medium (counts: only 12 postings read) · Tags: careers, hiring, interview-prep_

Method note: WebSearch + WebFetch only. WebFetch returns a model-written summary of each page, not raw text, so "read" below means "fetched and summarized", not verbatim reading. Several postings were already closed when read (they stay public on aggregators). Postings were taken from aggregator mirrors (Built In, Index Ventures, General Catalyst, AnitaB) where the employer's own page was not reachable. All wording is paraphrased.

## TL;DR
- "AI Engineer" is mostly software engineering with models as a component: calling APIs, retrieval, agents, evals, production deployment. Training models is optional for the core role, but a separate "post-training / applied ML" flavor exists (e.g. Glean). [confirmed] https://www.latent.space/p/ai-engineer ; [reported] https://newsletter.pragmaticengineer.com/p/the-ai-engineering-stack
- At frontier labs and AI vendors, the customer-facing variants (Forward Deployed Engineer, Applied AI Architect/Solutions Architect) are the most common "integration" roles. They build prototypes and production systems inside customer environments and feed patterns back to product. [confirmed] postings below.
- The skills that recur across the postings I read: Python (11/12 mention it or Python-like stacks), production LLM experience, evals, agents/tool use (MCP in 4/12), customer communication. [confirmed, own count]
- Evals are the most-emphasized differentiator (in 8 of 12 postings). [confirmed, own count]
- Title names are inconsistent across companies. Do not rely on the title; read the responsibilities.

## Questions
1. Which titles exist and how do they differ?
2. What do postings say people do, and what skills do they require?
3. Which tech is named most?
4. Training/fine-tuning vs building on APIs?
5. Where is the taxonomy unclear?

## 1. Titles in use and how they differ

| Title | What it actually is (per postings/essays) | Evidence |
|---|---|---|
| **AI Engineer** (generic) | Software engineer building products on foundation models via APIs/open models; owns product-specific data and evals; PhD not needed. | [confirmed, essay] https://www.latent.space/p/ai-engineer |
| **AI Engineer, customer/professional-services flavor** (LangChain) | Builds multi-agent systems for enterprise customers with LangGraph, evals, RAG, observability, CI/CD. | [confirmed] https://builtin.com/job/ai-engineer/8064361 |
| **AI Engineer, quality / post-training / evals** (Glean) | Two different jobs under one title: (a) SFT/DPO/PPO/GRPO post-training and RL environments; (b) eval datasets, eval platform, LLM verifiers. | [confirmed] https://jobs.generalcatalyst.com/companies/glean/jobs/97919941-ai-engineer-quality-and-post-training ; https://jobs.generalcatalyst.com/companies/glean/jobs/97919940-ai-engineer-data-and-evals |
| **Forward Deployed Engineer (FDE)** (OpenAI, Anthropic, Glean) | Embedded with strategic customers: discovery, scoping, prototype to production, write code on or near customer infra, turn repeated patterns into reusable tools, relay field feedback to research/product. Typically 3-7+ years and some customer-facing experience. | [confirmed] https://openai.com/careers/forward-deployed-engineer-(fde)-sf-san-francisco/ ; https://builtin.com/job/forward-deployed-engineer/7698230 ; https://builtin.com/job/founding-forward-deployed-engineer/8267760 |
| **Forward Deployed Software Engineer** (OpenAI) | More "custom full-stack software on OpenAI APIs"; asks for 7+ years full-stack and relational DB experience. | [confirmed] https://openai.com/careers/forward-deployed-software-engineer-sf/ |
| **Applied AI Architect / Solutions Architect** (Anthropic) | Pre-sales technical advisor who still builds prototypes, eval frameworks and example code; turns business goals into architecture. A Technology Partnerships variant is the lead engineer for partner integrations (MCP servers, connectors, skills, auth, evals). | [confirmed] https://builtin.com/job/solutions-architect-applied-ai-commercial/9090618 ; https://www.indexventures.com/startup-jobs/anthropic/applied-ai-architect-technology-partnerships/ |
| **Cloud Solution Architect, AI** (Microsoft) | Consulting/architecture on Azure AI Foundry, Copilot Studio etc.; drives adoption and consumption, runs workshops; far less hands-on code; certifications valued. | [confirmed] https://jobs.anitab.org/companies/microsoft-2/jobs/100091904-senior-cloud-solution-architect-ai-solutions |
| **AI/ML Engineer in a bank** (Goldman Sachs; JPMorgan titles listed in search) | Enterprise engineer wiring RAG/agent pipelines into legacy systems, with audit and human oversight; Java-heavy at least in the Goldman posting. | [confirmed] https://jobs.anitab.org/companies/goldman-sachs/jobs/97544841-ai-ml-engineer-global-banking-markets-ria-engineering |
| **Backend/Platform "AI Engineer"** (Salesforce Agentforce, via a mirror) | Scalable multi-agent orchestration service (Python/FastAPI, Redis, Kafka, K8s), on-call. Really distributed-systems work. | [confirmed] https://jobs.accel.com/companies/airkit-2/jobs/89799872-senior-ai-engineer-agentforce-reasoning |
| **ML Engineer** (contrast) | Foundation-model training/pretraining side; essay says ML listings were about 10x AI-engineer listings at the time (2023). | [confirmed] https://www.latent.space/p/ai-engineer |

Not covered by a posting I read: "Prompt engineer", "LLM/ML Platform Engineer" as a standalone title, "AI integration engineer". The only "AI Integration Engineer" hit was a small-company listing I did not read (https://careers-page.com/skaleart/job/3W3XXR5W). [unverified]

## 2. Responsibilities and required skills (12 postings fetched)

Postings read (all fetched; page may be closed now):
1. OpenAI FDE, SF: https://openai.com/careers/forward-deployed-engineer-(fde)-sf-san-francisco/
2. OpenAI Forward Deployed Software Engineer, SF: https://openai.com/careers/forward-deployed-software-engineer-sf/
3. Anthropic FDE, Applied AI: https://builtin.com/job/forward-deployed-engineer/7698230
4. Anthropic Applied AI Architect, Commercial: https://builtin.com/job/solutions-architect-applied-ai-commercial/9090618
5. Anthropic Applied AI Architect, Technology Partnerships: https://www.indexventures.com/startup-jobs/anthropic/applied-ai-architect-technology-partnerships/
6. LangChain AI Engineer (Professional Services): https://builtin.com/job/ai-engineer/8064361
7. Glean AI Engineer, Quality and Post-Training: https://jobs.generalcatalyst.com/companies/glean/jobs/97919941-ai-engineer-quality-and-post-training
8. Glean AI Engineer, Data and Evals: https://jobs.generalcatalyst.com/companies/glean/jobs/97919940-ai-engineer-data-and-evals
9. Glean Founding FDE: https://builtin.com/job/founding-forward-deployed-engineer/8267760
10. Salesforce Senior AI Engineer, Agentforce Reasoning: https://jobs.accel.com/companies/airkit-2/jobs/89799872-senior-ai-engineer-agentforce-reasoning
11. Goldman Sachs AI/ML Engineer, RIA Engineering: https://jobs.anitab.org/companies/goldman-sachs/jobs/97544841-ai-ml-engineer-global-banking-markets-ria-engineering
12. Microsoft Senior Cloud Solution Architect, AI Solutions: https://jobs.anitab.org/companies/microsoft-2/jobs/100091904-senior-cloud-solution-architect-ai-solutions

Attempted but not read: Anthropic Greenhouse pages (returned only an index), a JPMorgan posting (403), a Dice posting (410). Companies with no posting read: Google, Amazon, Uber, Intercom, Sierra, Cursor, Harvey (search surfaced none). These are gaps.

Responsibilities grouped (counts = postings of 12 where the theme appears, my own tally, so approximate):
- **Build prototypes / production LLM or agent apps for a customer or internal users**: 10/12 (all except Glean evals #8 and Salesforce #10, which are platform work).
- **Customer discovery, scoping, advising, stakeholder communication**: 8/12 (1,2,3,4,5,9,12 plus LangChain 6).
- **Evals (datasets, LLM-as-judge, eval frameworks)**: 8/12 (3,4,5,6,7,8,9,11).
- **Agents / orchestration / tool integration (incl. MCP)**: 7/12 (3,5,6,7,10,11,12). MCP named explicitly in 4: #3, #5, #6, and Microsoft agent postings from search.
- **RAG / retrieval / vector stores**: 4/12 (6,8,10,11).
- **Reusable patterns, playbooks, feedback to product/research**: 6/12 (1,2,3,4,5,12).
- **Observability / monitoring / cost / latency**: 5/12 (6,8,10,11,12).
- **Security, audit, human oversight, compliance**: 2/12 (11, partially 12).
- **On-call / ops**: 1/12 (10).
- **Post-training / fine-tuning**: 1/12 (7). See section 4.

Required skills: experience bands ran 3 to 8+ years; Python (or Python plus TypeScript) was the default; strong written/spoken communication was required in all customer-facing roles; "production experience with LLMs" was explicit in 4 (1,3,5,9).

Pay seen (US, base, from mirrors): OpenAI FDE roles about $162K-$280K [reported via search summary, https://openai.com/careers/forward-deployed-engineer-(fde)-sf-san-francisco/]; Anthropic FDE $200K-$300K and Applied AI Architect $240K-$315K [confirmed per mirrors, links above]; LangChain $160K-$180K; Microsoft CSA about $106K-$204K.

## 3. Tech stack named most often

From the 12 postings (own count):
- Languages: Python 9; TypeScript/JavaScript 6; Java 1 (Goldman), Go 2 (Glean), SQL.
- Protocols/agent tooling: MCP (3 directly), LangChain/LangGraph/LangSmith (1), Microsoft Foundry/Copilot Studio (1), Claude API/Claude Code, OpenAI APIs.
- Vector DBs named: Milvus, Weaviate, Pinecone (Goldman only); "vector databases" generically in Salesforce, LangChain.
- Eval: LLM-as-judge named in 3 (LangChain, Glean x2); LangSmith; OpenTelemetry (Glean). No single eval product dominates.
- Cloud: AWS, Azure, GCP named in LangChain and Glean FDE; Azure only for Microsoft; AWS for Goldman.
- Infra: Redis, Kafka, Docker, Kubernetes, FastAPI (Salesforce); Kafka/RabbitMQ (Goldman).

Larger-sample market data (single job board, so biased) [reported]: an analysis of 3,449 AI Engineer postings (May 2026, InterviewStack board) found RAG 40%, LangChain 25%, PyTorch 23%, TensorFlow 17%, vector databases 18%, AWS 37%, Azure 33%, GCP 25%, Bedrock 7%, FastAPI 8%, monitoring 31%. It reported no eval-tool percentages and no fine-tuning figure. https://dev.to/gnana_6392e836fd500a957dc/ai-engineer-skills-companies-want-in-2026-3449-posting-analysis-5f9l . Other search-snippet claims (Python in 71%, evals in 56% and agents in 50% of 390 postings, RAG 26%) came from pages I did not open: [unverified] https://www.kdnuggets.com/the-ai-skills-that-actually-show-up-in-job-postings-right-now

## 4. Training / fine-tuning vs building with APIs
- Essay: one can be successful as an AI engineer "without ever training anything"; fine-tuning and hosting are optional moves. [confirmed] https://www.latent.space/p/ai-engineer
- Pragmatic Engineer article: most AI engineering work builds on AI APIs or self-hosted LLMs, not training from scratch; fine-tuning is a later option for quality/latency/cost. [reported] https://newsletter.pragmaticengineer.com/p/the-ai-engineering-stack
- Chip Huyen (book summary pages): the work is less about model development and more about adapting and evaluating models; ML knowledge is nice-to-have. [reported] https://www.oreilly.com/library/view/ai-engineering/9781098166298/ (not read in full; summarized via search)
- Postings: 1 of 12 requires post-training (Glean Quality, SFT/DPO/PPO/GRPO, RL environments). The other 11 are API/orchestration/eval/integration work. In the 3,449-posting sample, PyTorch (23%) shows some model-level work exists but is a minority. [inferred from small sample; sources above]
- Bottom line [inferred]: for interviews, expect system-design on RAG/agents/evals/latency/cost much more than training theory, but know SFT vs prompting vs RAG tradeoffs, and that some "AI Engineer" titles at AI-native companies are really applied ML/research-engineering.

## 5. What the practitioner essays say the job is
- Evals and data inspection are core: Hamel Husain argues AI engineers still need data-science habits (error analysis, custom metrics, validating LLM judges against human labels). [confirmed, author's blog] https://hamel.dev/blog/posts/revenge/
- AI engineer vs ML engineer: AI engineers own product-specific data and evals; ML engineers own foundation-model pretraining concerns. [confirmed] https://www.latent.space/p/ai-engineer
- Many AI engineers come from web/full-stack backgrounds; inference optimization and evaluation matter more than in classic ML. [reported] https://newsletter.pragmaticengineer.com/p/the-ai-engineering-stack

## Architecture
Not applicable (role study). A recurring workflow in postings [inferred]: customer problem -> prototype with API + tools/MCP -> eval set + judge -> production hardening (observability, cost, security) -> reusable pattern fed to product.

## Data layer / Agents and tools / Models and routing / Evals / Scale / Team
Role-level only: see sections 2-4. Notable: Glean mentions model routing and an agent harness as things AI engineers tune (https://jobs.generalcatalyst.com/companies/glean/jobs/97919941-ai-engineer-quality-and-post-training); Anthropic roles build MCP servers, sub-agents and skills (https://builtin.com/job/forward-deployed-engineer/7698230).

## Honest uncertainty
- Title inconsistency [confirmed by contrast]: "AI Engineer" means post-training at Glean, customer agent consulting at LangChain, and backend orchestration service work at Salesforce. "FDE" at OpenAI/Anthropic is senior and code-heavy; third-party FDE postings vary from 2-4 to 5+ years and some are sales-engineering-like (search summary, https://wellfound.com/jobs/4185288-forward-deployed-ai-engineer ; not read in full).
- "Solutions Architect" ranges from pre-sales with hands-on code (Anthropic) to consulting/consumption-driven (Microsoft).
- My counts come from 12 postings, mostly AI-native companies and from a few days' snapshot; they are illustrative, not statistics.
- Many fetched postings were closed; stacks and wording change fast (late 2026 postings are MCP- and agent-heavy, earlier ones were RAG-heavy [inferred]).

## Gaps (not publicly disclosed / not covered)
- No postings read from Google, Amazon, Uber, Intercom, Sierra, Cursor, Harvey, consulting firms (Accenture, McKinsey/QuantumBlack, etc.).
- JPMorgan and Capital One postings only seen as snippets.
- Interview loop structure per title (see backlog; search "AI engineer interview process" next).
- Suggested next searches: Intercom/Sierra/Harvey/Cursor Ashby boards; Amazon "Applied Scientist" vs "GenAI Architect"; Google Cloud "AI Customer Engineer"; LLM Platform Engineer postings (Uber, Airbnb); swyx "AI Engineer" 2025 follow-up essays; Eugene Yan on applied LLM patterns.

## Sources
- [confirmed] Definition, skills, training optional -> https://www.latent.space/p/ai-engineer
- [reported] Stack layers, API vs fine-tuning -> https://newsletter.pragmaticengineer.com/p/the-ai-engineering-stack
- [reported] Chip Huyen book summary -> https://www.oreilly.com/library/view/ai-engineering/9781098166298/
- [confirmed] Husain on evals -> https://hamel.dev/blog/posts/revenge/
- [reported] 3,449-posting analysis -> https://dev.to/gnana_6392e836fd500a957dc/ai-engineer-skills-companies-want-in-2026-3449-posting-analysis-5f9l
- [unverified] KDnuggets skills analysis (snippet only) -> https://www.kdnuggets.com/the-ai-skills-that-actually-show-up-in-job-postings-right-now
- [confirmed] Postings 1-12 -> URLs listed in section 2
- [unverified] Wellfound FDE example (snippet only) -> https://wellfound.com/jobs/4185288-forward-deployed-ai-engineer
