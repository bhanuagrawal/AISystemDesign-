# AI / GenAI roles at Indian IT services companies

_Researched: 2026-12-11 · Confidence: LOW-MEDIUM (see "Evidence quality") · Tags: it-services, jobs, genai-platforms, phase-1-interviews_

## Evidence quality (read this first)
- Official careers pages (Wipro, HCLTech, Cognizant, Capgemini) mostly returned
  "job not available", 404 or "position filled" when fetched. Not usable.
- JDs read IN FULL this session: **2** only.
  - Capgemini (Hyderabad, "AI Engineer") via Workable.
  - TCS (Hyderabad, "Generative AI Engineer") via a referral aggregator.
- All other JD content below comes from **search-result summaries of postings, not full reads**.
  Tagged [reported, snippet]. Treat as indicative of patterns, not exact requirements.
- JDs read per company: TCS 1, Capgemini 1, Infosys 0, Wipro 0, HCLTech 0, Cognizant 0,
  Tech Mahindra 0, LTIMindtree 0, Accenture 0. Snippet-level coverage exists for all nine.
- Platform pages read in full: Tech Mahindra Orion, Accenture Distiller, LTIMindtree Canvas.ai,
  Wipro ai360 and LLM Studio, Avasant on WisdomNext, NVIDIA blog, Analytics India Magazine.
  Snippet only: HCLTech AI Force, Infosys Topaz, Cognizant Agent Foundry, Capgemini RAISE.

## TL;DR
- Titles vary, the work converges: Python + LLM API + RAG (vector DB) + agent framework
  (LangChain/LangGraph) + one hyperscaler (mostly Azure). [reported, snippet] + 2 full JDs.
- Every company has a branded "platform" (WisdomNext, Topaz, ai360/WeGA, AI Force, Orion,
  Canvas.ai, AI Refinery, Agent Foundry, RAISE). Mostly marketing; engineers use them as
  accelerators on top of the same hyperscaler services. [inferred]
- 2025-26 JDs add: agentic AI, MCP servers, guardrails/evals, LLM observability. [reported, snippet]
- Interview angle: be able to explain a RAG pipeline end to end, say why you chose a vector DB,
  and speak to client constraints (data privacy, cost, governance).

## Questions
1. Which titles exist and what do they do?
2. What does each company say it builds?
3. Which tech stack recurs?
4. How does services work differ from product work?
5. What upskilling do they publish?
6. What to say for "what would you build for a client"?

## 1. Job titles and responsibilities
Titles seen: Generative AI Engineer, Gen AI / Agentic AI Engineer, GenAI Developer,
Gen AI Specialist, Gen AI Lead / Architect, AI Engineer, AI/ML Engineer, Lab45 AI/ML Engineer
(Wipro), Technical Consultant / Senior Technical Lead (HCLTech, GenAI skill under a generic title),
Data Science Consultant (Infosys), AI Architect (Tech Mahindra, 15+ yrs), AI Refinery developer
(Accenture), Application Architect GenAI (LTIMindtree).

**Full-read JD A: Capgemini "AI Engineer", Hyderabad** [confirmed, posting text]
https://jobs.workable.com/jobs/1bc83f17-4fb7-4ba3-90e7-7dac6386eab7.md
- Build and deploy agent systems; own one AI capability from problem to post-launch tuning.
- Wrap model output in retries, validation, fallbacks, human review on low confidence.
- Offline + online eval pipelines; treat token cost and latency as design inputs.
- Integrate into existing APIs and data pipelines.
- Needs 4+ yrs software engineering, 1-2 yrs shipping LLM/agents; Python/TypeScript; LLM APIs,
  agent frameworks, RAG, prompt/context engineering; observability, CI/CD, queues.
- Nice to have: Kubernetes/OpenShift, cloud, AI gateway / model routing, regulated sectors.
- Note: this one is unusually engineering-heavy; not typical of mass-hiring JDs. [inferred]

**Full-read JD B: TCS "Generative AI Engineer", Hyderabad, ~2+ yrs** [confirmed, aggregator copy]
https://getmereferred.com/job-listing/generative-ai-engineer-tcs-hyderabad-2-to-8-years-experience-d33ad37d-ccac-4cdc-bc27-3cd2b8fc60d0
- Build GenAI workflows and agents with LangChain, LangGraph or Google ADK.
- RAG on vector DBs, APIs linking LLMs to enterprise data, Python prompt orchestration.
- Deploy and monitor on one hyperscaler; MLOps/DevOps for versioning and monitoring.
- Named stack: Llama/Gemini/GPT/Claude; Chroma, Pinecone, FAISS, Weaviate; GCP Vertex AI,
  Document AI, AlloyDB, BigQuery, Cloud Run; Azure OpenAI, Cognitive Search, Azure ML;
  AWS Bedrock, SageMaker, Lambda.

**Snippet-level patterns** [reported, snippet]
- TCS: Azure-centric RAG/agent roles (Azure OpenAI, AI Search, LangChain/LangGraph, Semantic Kernel),
  4-12 yrs. Search: https://www.foundit.in/job/generative-ai-engineer-tata-consultancy-services-bengaluru-bangalore-57783211
- Infosys: "Gen AI / Agentic AI Engineer", GenAI Engineer-Python; LangChain/LangGraph/LlamaIndex,
  FAISS/Pinecone/Weaviate/Azure AI Search/Milvus/pgvector, Azure OpenAI/Bedrock/Anthropic,
  tool calling, memory, multi-agent. https://jobs.anitab.org/companies/infosys/jobs/54793374-gen-ai-agentic-ai-engineer
- Wipro: Gen AI Engineer with Python (Azure OpenAI, AI Search, LangGraph, multi-agent, MCP servers,
  Pinecone/Weaviate/Chroma/Milvus); Gen AI Specialist (RAG design, vector DB tuning, governance);
  Developer L4 (CrewAI/AutoGen); Lab45 AI/ML Engineer (Python backend). https://careers.wipro.com/job/Generative-AI-Engineer-with-Python/180169-en_US/ (listing now unavailable)
- HCLTech: Sr Tech Lead GenAI - VectorDB and PostgreSQL/MySQL; Azure AI Foundry, Azure OpenAI,
  LangChain/LangGraph/AutoGen/CrewAI/Semantic Kernel; LLM evaluation for quality and drift.
  https://careers.hcltech.com/job/Sr-Tech-Lead-GenAI-VectorDBand-PostgreSQL/1357691655/
- Cognizant: AI Engineer (Agentic and GenAI Specialist) on Azure AI Agent Service, LangGraph/AutoGen/CrewAI;
  Senior GenAI Engineer with guardrails/Responsible AI, Azure/Bedrock/Vertex; Lead GenAI Engineer
  8+ yrs (3+ in GenAI). https://careers.cognizant.com/us-en/jobs/00068137561/ai-engineer-agentic-generative-ai-specialist/
- Capgemini India: GenAI/Agentic Engineers 4-6 yrs (RAG, vector search, fine-tune LLM/SLM),
  architects 12+ yrs (governance, monitoring). https://careers.capgemini.com/job/Navi-Mumbai-Senior-GenAI-&-Agentic-AI-Engineer/1394899133/ (filled)
- Tech Mahindra: RAG on enterprise data, FAISS/Pinecone/Weaviate/OpenSearch/Elasticsearch,
  GPT/Claude/Llama/Mistral, LangChain/LlamaIndex; AI Architect 15+ yrs.
  https://expertini.work/result/work-generative-ai-engineer-chennai-tech-mahindra-5231-132486-india/
- LTIMindtree: Azure GenAI (OpenAI, Functions, AI Search, Cosmos DB, FastAPI), RAG,
  MCP servers for tool exposure in an architect role. https://www.hirist.tech/j/ltimindtree-azure-generative-ai-engineer-python-1580736
- Accenture India: AI/ML Engineer; AI Refinery developer (LangChain, RAG, NVIDIA ecosystem).
  https://builtin.com/job/ai-ml-engineer/9648043 (could not be fetched; snippet only)

## 2. What each company says it builds (profiles)
Marketing vs engineering: nearly all of this is [confirmed] as a company CLAIM, with no
independent verification and almost no architecture detail, except where noted.

- **TCS (WisdomNext)**: GenAI aggregation/orchestration platform launched 2024. Compare models
  across clouds in one interface, industry blueprints, LLMOps and benchmarking, FinOps and
  observability, guardrails, multimodal. Mostly marketing; no architecture or customer detail.
  [reported] https://avasant.com/report/unveiling-tcs-wisdomnexttm-a-unified-gen-ai-orchestration-platform/
  Press release (snippet): https://www.tcs.com/who-we-are/newsroom/press-release/tcs-launches-wisdomnext-an-industry-first-genai-aggregation-platform
- **Infosys (Topaz)**: AI-first portfolio launched May 2023; site claims 12,000+ AI assets, 10+
  platforms, 150+ models; use cases: summarization, contact center, AI-augmented SDLC,
  semantic search; later Agentic Foundry; uses NVIDIA AI Enterprise. [reported, snippet]
  https://www.infosys.com/services/data-ai-topaz.html ; NVIDIA tie: https://blogs.nvidia.com/blog/accelerating-india-ai-adoption [confirmed]
- **Wipro (ai360, WeGA, LLM Studio)**: ai360 is an umbrella (USD 1B over 3 yrs, ~30,000 data/AI
  specialists, Lab45 innovation hub). [confirmed] https://www.wipro.com/newsroom/press-releases/2023/wipro-launches-wipro-ai360-commits-to-investing-1-billion-in-ai-over-the-next-three-years/
  LLM Studio: deploy/test/manage LLMs, automated evals for hallucination, synthetic data, monitoring and guardrails. [confirmed, marketing] https://www.wipro.com/engineering/services/connected-services/ai-engineering/llmstudio/
  WeGA (Enterprise GenAI Studio) is built on NVIDIA AI Enterprise per NVIDIA. [reported] https://blogs.nvidia.com/blog/accelerating-india-ai-adoption
  Exact ai360-to-WeGA relationship not confirmed.
- **HCLTech (AI Force)**: GenAI/agentic platform for software engineering, ITOps, business
  processes; no own LLM, multi-LLM; modules Software, ITOps, Mod; AI Force 2.0 (2026) agentic.
  [reported, snippet] https://www.hcltech.com/ai-force ; https://www.hcltech.com/en-us/press-releases/hcltech-launches-ai-force-20-deliver-enterprise-grade-agentic-ai (not fetched; 503)
- **Tech Mahindra (Orion)**: agent build/deploy/govern platform, July 2025, on NVIDIA AI Enterprise
  (NIM, NeMo), cloud/on-prem/hybrid; claims 200+ prebuilt agents, chat-to-agent build in under a
  week, 30+ governance checks per agent, VerifAI observer; no foundation model named. [confirmed, vendor claims]
  https://www.techmahindra.com/insights/press-releases/tech-mahindra-unveils-techm-orion/
- **Cognizant**: Neuro AI Multi-Agent Accelerator (Jan 2025, no-code, reference agent networks,
  later open-sourced for research); Agent Foundry (Jul 2025) with templates and integration with
  Azure AI Foundry, Google Agentspace, Salesforce Agentforce, WRITER. [reported, snippet]
  https://news.cognizant.com/2025-07-10-Cognizant-Introduces-Agent-Foundry-Powering-Agentic-AI-at-Enterprise-Scale
- **Capgemini**: Resonance AI Framework (strategy layer, Jul 2025) plus RAISE (modular asset set
  for building/operating agents and GenAI assistants). Marketing-heavy. [reported, snippet]
  https://www.capgemini.com/solutions/raise-reliable-ai-solution-engineering
- **Accenture**: AI Refinery on NVIDIA AI Enterprise. Distiller framework + SDKs cover agent memory,
  multi-agent collaboration, workflow management, model customization/eval, governance/observability;
  deployable on public/private cloud, on-prem. Most engineering-flavored of all, still a press release.
  [confirmed, vendor] https://newsroom.accenture.com/news/2025/accenture-launches-distiller-agentic-ai-framework-to-accelerate-scalable-industry-ai-solutions
- **LTIMindtree (Canvas.ai)**: June 2023 platform; creator/admin/consumer personas, governance,
  explainability, FinOps/token tracking; claims 40-50% less effort for modernization and cloud
  migration. [confirmed, vendor claim] https://www.ltm.com/news-events/press-releases/2023/ltimindtree-launches-generative-ai-platform
  Company now brands as LTM; Voicing AI is an agentic voice product. [reported, snippet] https://www.ltm.com/voicing-ai

Typical client project types (from the above, all [reported]/[confirmed] as marketing themes):
RAG/enterprise search and chat, contact-center and support automation, AI-assisted SDLC and code
modernization, cloud-migration acceleration, document work, IT-ops automation, agent workflows,
voice agents. Customer names and architectures: not publicly disclosed in what I read.

## 3. Most named tech stack in JDs [reported, snippet unless noted]
- Language: Python (universal); some TypeScript, Java full-stack GenAI roles.
- LLM access: Azure OpenAI (most common), AWS Bedrock, Vertex AI/Gemini, OpenAI, Anthropic, Llama, Mistral.
- Orchestration: LangChain, LangGraph (top), LlamaIndex, Semantic Kernel, AutoGen, CrewAI, Google ADK.
- Retrieval: Azure AI Search, FAISS, Pinecone, Weaviate, Chroma, Milvus, pgvector, OpenSearch.
- Emerging 2025-26: MCP servers, agentic RAG, multi-agent, guardrails/Responsible AI, LLM evals, AI gateways.
- Ops: FastAPI/Flask, Docker/Kubernetes, CI/CD, MLOps (SageMaker, Azure ML), cost control.
- Frequency is my impression across snippets; no systematic count. [inferred]

## 4. Services vs product company AI work [inferred]
- Project delivered to a client's requirements; the client's cloud, data and compliance dominate.
- Heavy integration (SAP, Salesforce, ticketing, legacy DBs) over novel modeling.
- Mostly consumes third-party models; supporting evidence: commentary that Indian IT builds on
  OpenAI/Meta/Google models [reported] https://analyticsindiamag.com/why-is-indian-it-training-its-employees-in-generative-ai/
- Billed on time-and-material or fixed price; PoC to production gap is the pain point.
- Includes run/support: monitoring, drift, cost, handover and documentation.
- Product firms own the model/product roadmap, evals, and scale; services own delivery risk.

## 5. Upskilling / certification signals
- Wipro: all ~250,000 staff to learn AI basics and responsible AI; role-based curriculum with
  credentials on DICE ID; Topcoder hackathons. [confirmed] (Wipro ai360 press release above)
- NVIDIA says: Wipro ~225,000 upskilled; TCS 50,000+ AI associates; Tech Mahindra 45,000+ reskilled;
  Infosys NVIDIA CoE for reskilling. [reported] https://blogs.nvidia.com/blog/accelerating-india-ai-adoption
- TCS reportedly 100,000+ "GenAI-ready"; Infosys large training program. [reported] https://analyticsindiamag.com/why-is-indian-it-training-its-employees-in-generative-ai/
- Vendor certs (Azure OpenAI, Google, NVIDIA) appear as partner training targets. [reported, snippet]
- Signal: they value hyperscaler certs (AI-102 / AWS / GCP) and breadth over research depth. [inferred]
- Internal program names (Springboard, iON etc.): not verified.

## 6. "What I would build for a client" (interview script) [inferred]
Grounded in the JD patterns above (RAG + agent + Azure + guardrails).
Pitch: "An enterprise knowledge assistant over client documents."
1. Clarify: users, data sources, access rules, languages, success metric, budget, latency.
2. Ingest: connectors, parse/chunk, embeddings, store in Azure AI Search or pgvector, per-doc ACLs.
3. Serve: API (FastAPI) -> retrieval (hybrid + rerank) -> LLM via Azure OpenAI -> cited answer.
4. Agent step only if needed: tools via function calling or an MCP server for ticketing/CRM.
5. Guardrails: PII redaction, prompt-injection checks, refusal on no-context, human handoff.
6. Evals: golden Q&A set, groundedness checks, regression in CI, online feedback.
7. Ops: observability, token-cost dashboard, caching, model fallback, drift review.
8. Handover: docs, runbook, support model.
Add one honest tradeoff (e.g. chunk size vs recall) and one cost lever. Mention the firm's own
platform by name only as an accelerator, not as a magic box.

## Gaps (not publicly disclosed or not verified)
- Official careers JDs (readable) for Infosys, Wipro, HCLTech, Cognizant, Tech Mahindra,
  LTIMindtree, Accenture were not read. Next: fetch live careers search pages with a browser.
- Interview-round formats at these firms (separate research task).
- Real client architectures, model mix, vector DB choices inside the platforms.
- Internal certification names and pass criteria.
- Pay bands and fresher vs lateral hiring split.

## Sources
- [confirmed] Capgemini AI Engineer JD → https://jobs.workable.com/jobs/1bc83f17-4fb7-4ba3-90e7-7dac6386eab7.md
- [confirmed] TCS Generative AI Engineer JD → https://getmereferred.com/job-listing/generative-ai-engineer-tcs-hyderabad-2-to-8-years-experience-d33ad37d-ccac-4cdc-bc27-3cd2b8fc60d0
- [confirmed] Tech Mahindra Orion → https://www.techmahindra.com/insights/press-releases/tech-mahindra-unveils-techm-orion/
- [confirmed] Accenture Distiller → https://newsroom.accenture.com/news/2025/accenture-launches-distiller-agentic-ai-framework-to-accelerate-scalable-industry-ai-solutions
- [confirmed] LTIMindtree Canvas.ai → https://www.ltm.com/news-events/press-releases/2023/ltimindtree-launches-generative-ai-platform
- [confirmed] Wipro ai360 → https://www.wipro.com/newsroom/press-releases/2023/wipro-launches-wipro-ai360-commits-to-investing-1-billion-in-ai-over-the-next-three-years/
- [confirmed] Wipro LLM Studio → https://www.wipro.com/engineering/services/connected-services/ai-engineering/llmstudio/
- [reported] WisdomNext (Avasant) → https://avasant.com/report/unveiling-tcs-wisdomnexttm-a-unified-gen-ai-orchestration-platform/
- [reported] NVIDIA reskilling blog → https://blogs.nvidia.com/blog/accelerating-india-ai-adoption
- [reported] Analytics India Magazine on training → https://analyticsindiamag.com/why-is-indian-it-training-its-employees-in-generative-ai/
- [reported, snippet] Infosys Topaz → https://www.infosys.com/services/data-ai-topaz.html
- [reported, snippet] HCLTech AI Force → https://www.hcltech.com/ai-force
- [reported, snippet] Cognizant Agent Foundry → https://news.cognizant.com/2025-07-10-Cognizant-Introduces-Agent-Foundry-Powering-Agentic-AI-at-Enterprise-Scale
- [reported, snippet] Capgemini RAISE → https://www.capgemini.com/solutions/raise-reliable-ai-solution-engineering
- [reported, snippet] TCS WisdomNext press release → https://www.tcs.com/who-we-are/newsroom/press-release/tcs-launches-wisdomnext-an-industry-first-genai-aggregation-platform
- [reported, snippet] JD search results listed inline in section 1 (Wipro, HCLTech, Cognizant, Infosys, Tech Mahindra, LTIMindtree, Accenture, Capgemini pages).
