# Customer Support LLM Agents – Klarna, Intercom Fin, Sierra, Decagon, Salesforce Agentforce

_Researched: 2026-12-10 · Confidence: medium (Fin RAG and Sierra model strategy well documented; Klarna and Decagon internals thin) · Tags: customer-support, fintech, SaaS, voice, enterprise_

## TL;DR
- Every vendor converges on the same shape: a RAG layer for knowledge answers plus a procedure/workflow layer for actions (refunds, account changes), wrapped in supervisors/guardrails and human handoff. Names differ: Fin Procedures, Decagon AOPs, Sierra Journeys/Agent SDK, Agentforce topics/actions.
- Intercom Fin has the best public retrieval detail: summarize conversation to a query, retrieve top-40, rerank with an in-house ModernBERT cross-encoder, filter by context budget, generate. [confirmed]
- Sierra pitches a "constellation" of 15+ models chosen per task with provider failover and supervisors; a secondary summary of a talk claims roughly 10-15 model calls per turn. [confirmed]/[reported]
- Klarna's assistant is a LangGraph multi-agent system traced and evaluated with LangSmith; underlying LLM is not named by Klarna (OpenAI says "powered by OpenAI"). Klarna later said it was hiring humans again for quality/VIP service. [confirmed]/[reported]
- Headline resolution rates are vendor-reported and not comparable across companies.

## Questions
1. How is each system orchestrated (single agent, multi-agent, procedures)?
2. What data stores / retrieval are used?
3. How are tools/actions exposed?
4. Which models and how are they routed?
5. How are evals, guardrails and human handoff done?
6. What are scale, latency, cost and team structure?

## Architecture
Common pattern (synthesis; each box is supported by the cited sources for at least one vendor):
```
customer msg (chat/email/voice)
  -> intent/query step (summarize convo; classify; pick procedure)   [Fin, Decagon]
  -> procedure/journey match? --yes--> step-by-step workflow + tool/API calls   [Decagon AOP, Fin Procedures, Sierra SDK, Agentforce actions]
                              --no---> RAG: retrieve -> rerank -> budget filter -> generate   [Fin, Decagon fallback]
  -> supervisor / guardrail models; escalation intents -> human handoff
  -> post-conversation monitors/QA, simulations, A/B tests
```
- Klarna: multi-agent graph in LangGraph routing requests and tasks (payments, refunds, escalations); prompts tailored dynamically per scenario to cut tokens/latency. [confirmed] https://www.langchain.com/blog/customers-klarna
- Decagon: each message goes through intent extraction from full history, then AOP selection, with RAG fallback when no AOP fits; re-run each message so topic changes mid-chat are handled. [confirmed] https://decagon.ai/modules/agent-architecture
- Agentforce Atlas: asynchronous, event-driven, graph-based engine with pub/sub between typed functions, a concierge orchestrator coordinating agents, "System 2" self-reflection; agents defined declaratively (YAML) with Role, Data, Actions, Guardrails, Channel. [confirmed] https://engineering.salesforce.com/inside-the-brain-of-agentforce-revealing-the-atlas-reasoning-engine/
- Sierra: Agent OS orchestrates model calls; Build/Analyze/Release lifecycle; no-code "journeys" compile deterministically to Agent SDK code. [reported] https://www.zenml.io/llmops-database/building-production-scale-voice-and-multi-modal-customer-experience-agents

## Data layer (DBs, vector store, ingestion)
- Fin: knowledge base of pre-embedded help articles/snippets; retriever is a fine-tuned embedding model (Snowflake Arctic 2 with contrastive/InfoNCE loss, per Intercom's research post summary in search). [confirmed for pipeline] https://fin.ai/research/how-we-built-a-world-class-reranker-for-fin/ ; [reported via search snippet, post not fully read] https://fin.ai/research/finetuning-retrieval-for-fin/
- Sierra: memory with sensitivity levels and identity confirmation before access; payment processing on an isolated PCI DSS Level 1 cluster so card data never reaches external LLMs. [reported] ZenML URL above.
- Specific vector DBs, relational stores, caches: not publicly disclosed for any vendor read.

## Agents and tools (how exposed)
- Fin: Procedures (document-style steps, can embed code and data connectors) succeed Fin Tasks; data connectors to external systems. [confirmed] https://www.intercom.com/help/en/articles/7120684-fin-intercom-s-latest-generation-of-ai-agent
- Decagon: AOPs are natural-language instructions backed by code; CX teams write them, engineers add guardrails/integrations. [confirmed] https://decagon.ai/modules/agent-architecture
- Sierra: Agent SDK declarative spec; ops/CX managers build most agents via journeys, engineers handle integrations/CI-CD, forward-deployed staff work with customers. [reported] ZenML URL.
- Agentforce: Actions declared per agent. [confirmed] Atlas post above. MCP/function-calling protocol use: not confirmed in sources read.
- Klarna: tool set (payments, refunds, escalations) via LangGraph nodes; interface details not disclosed. [confirmed] LangChain URL.

## Models and routing
- Fin: custom LLMs trained on customer-service interactions for retrieval, reranking, summarization, escalation detection, understanding customer replies. [confirmed] Intercom help URL. In-house Fin-cx-reranker (ModernBERT-large cross-encoder, trained on ~400k real queries x 40 candidates with LLM-pointwise labels) beat Cohere Rerank v3.5 offline (MAP 0.521 -> 0.612), cut rerank cost 80%, P50 ~150 ms unchanged in A/B on 1.5M conversations, with a significant resolution-rate gain (size undisclosed). [confirmed] https://fin.ai/research/how-we-built-a-world-class-reranker-for-fin/ . Answer-generation LLM not named in sources read. An OpenAI customer story reportedly says Fin Tasks moved to GPT-4.1. [reported, search snippet only] https://openai.com/nb-NO/index/intercom/
- Sierra: 15+ frontier, open-weight and proprietary models selected per task; platform handles routing; cross-provider failover with health monitoring; low-latency models for simple voice tasks; fine-tunes where needed. [confirmed] https://sierra.ai/blog/constellation-of-models . ~10-15 invocations per turn, ensembles for transcription, voice-to-voice ~10x costlier and small share. [reported] ZenML URL.
- Klarna: LLM not named by Klarna; OpenAI case study says "powered by OpenAI". [confirmed] https://openai.com/index/klarna
- Decagon: underlying models not disclosed. Atlas: models not named in the engineering post.

## Evals, guardrails, human handoff
- Klarna: test-driven development with LLM evals on critical use cases, LangSmith tracing, meta-prompting. [confirmed] LangChain URL.
- Fin: always hands off for high-risk content (self-harm, minors, jailbreaks, high-risk medical/legal/financial); answers grounded in knowledge sources; usage/resolution limits; dashboards for resolution rate, involvement, CX score. [confirmed] Intercom help URL. Production backtest (1,500 conversations) plus online A/B. [confirmed] reranker post.
- Decagon: supervisor model on live chats, escalation intents, brand-voice rules, Watchtower post-conversation QA, simulation testing at scale, live A/B experiments. [confirmed] https://decagon.ai/modules/agent-architecture
- Sierra: simulations (personas, languages, noise, adversarial), per-conversation monitors, Explorer analysis, Ghostwriter-proposed fixes with human approval; supervisors enforce policy. [reported] ZenML URL; [confirmed] supervisors in constellation post. Sierra's tau-bench (tool-agent-user benchmark) is public: https://sierra.ai/blog/benchmarking-ai-agents [confirmed via search, not read in full] and https://github.com/sierra-research/tau-bench
- Agentforce: guardrails as agent attribute; Einstein Trust Layer reportedly masks PII, screens toxicity/prompt injection, audit logs. [reported] https://heise.de/-11202336 (search summary only).
- Klarna human-handoff strategy: in 2025 the CEO said human service will be a "VIP thing" and headcount fell ~5,500 to ~3,000 [reported] https://techcrunch.com/2025/06/04/klarna-ceo-says-company-will-use-humans-to-offer-vip-customer-service ; press also reported a quality-driven rehiring (company disputes the "reversal" framing) [reported] https://www.cmswire.com/contact-center/klarna-ceo-were-giving-ai-more-customer-service-work-not-less/ (search summary only).

## Scale, latency, cost
- Klarna: first month 2.3M conversations, ~two-thirds of chats, work of ~700 agents, resolution <2 min vs 11, 25% fewer repeat inquiries, ~$40M 2024 profit improvement estimate, 23 markets, 35+ languages. [confirmed, self-reported] https://openai.com/index/klarna . LangChain (Feb 2025): ~80% resolution-time reduction, ~70% repetitive tasks automated. [confirmed, self-reported] LangChain URL.
- Fin: reranker P50 ~150 ms; reranking cost -80%. [confirmed] reranker post. Per-resolution pricing figures (~$0.99) appear only in third-party posts [reported] https://www.thereisanaitool.com/article/best-ai-customer-support-agents-2026 (low reliability).
- Sierra voice: target ~1-2 s response, parallelised think/listen/talk, filler "progress indicators". [reported] ZenML URL.
- Third-party resolution-rate roundups (Klarna 81%, Fin 76% fleet avg, Agentforce 63%, Sierra 70% for one customer) come from a low-reliability video summary; treat as [reported] and unverified. Evidence file: research/runs/customer-support-agents (gitignored).

## Team / roles mentioned
- Sierra: ops/CX managers build agents; engineers do integrations and CI/CD; research team builds in-house retrieval/rerank models; forward-deployed engineers. [reported] ZenML URL.
- Decagon: CX teams author AOPs, technical teams add guardrails. [confirmed] Decagon URL.
- Intercom: dedicated research team publishing as fin.ai/research. [confirmed] reranker post.
- Klarna team composition: not disclosed.

## Gaps (not publicly disclosed)
- Which LLMs generate answers for Fin, Klarna, Decagon; Atlas model list.
- Vector DB / storage / caching choices for all vendors.
- Fin Procedures execution model; Klarna's graph topology and tool schemas.
- Whether MCP is used for tool exposure (Agentforce/Sierra/Decagon) - not verified.
- Independent, comparable resolution/CSAT metrics.
- Suggested searches: Sierra Agent SDK docs; Decagon Duet/AOP posts and any talks; Intercom "Fin" talks (AI Engineer, Pioneer); Agentforce MCP support docs; Klarna LangChain/OpenAI talks; Anthropic/OpenAI customer stories for Sierra/Decagon.

## Sources
- [confirmed] Klarna on LangGraph/LangSmith, Feb 2025 → https://www.langchain.com/blog/customers-klarna
- [confirmed] Klarna first-month numbers → https://openai.com/index/klarna
- [reported] Klarna human hiring / VIP → https://techcrunch.com/2025/06/04/klarna-ceo-says-company-will-use-humans-to-offer-vip-customer-service
- [confirmed] Fin reranker + RAG pipeline → https://fin.ai/research/how-we-built-a-world-class-reranker-for-fin/
- [confirmed] Fin product capabilities → https://www.intercom.com/help/en/articles/7120684-fin-intercom-s-latest-generation-of-ai-agent
- [confirmed] Sierra constellation → https://sierra.ai/blog/constellation-of-models
- [reported] Sierra talk summary → https://www.zenml.io/llmops-database/building-production-scale-voice-and-multi-modal-customer-experience-agents
- [confirmed] Decagon architecture → https://decagon.ai/modules/agent-architecture
- [confirmed] Agentforce Atlas → https://engineering.salesforce.com/inside-the-brain-of-agentforce-revealing-the-atlas-reasoning-engine/
- [reported] Third-party comparison → https://www.thereisanaitool.com/article/best-ai-customer-support-agents-2026
