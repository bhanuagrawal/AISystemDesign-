# Where we are and what to do next

Read this first when starting a new session (any AI tool). Then read AGENTS.md.

## Ultimate goal
**Prepare to clear interviews for AI Engineer / AI integration roles.** Role names are inconsistent
across companies, so first learn what people in these roles actually build, then what each kind of
company asks in its interview rounds.

How: learn how real companies build LLM / agent systems end to end (architecture, databases, how
agents and tools are exposed, memory, evals) from public sources only, and run small hands-on
experiments (Colab / GPU) to see the ideas working. Every study item should map back to an interview skill.

### Phase 1 target (set after the first interview research)
Start with employers whose interviews are simpler and have fewer rounds: Indian IT services companies
(TCS, Wipro, Infosys, HCLTech, Tech Mahindra, Cognizant, Capgemini, Accenture, LTIMindtree).
Stronger interviews at AI-native and big tech companies come later (phase 2). Research for phase 1:
research/topics/it-services-hiring-process.md, it-services-ai-interview-questions.md, it-services-ai-roles.md.

### Company categories used for interview research
1. **AI-native companies**: frontier labs and AI-first startups.
2. **Big tech and large product companies** adding AI to products and platforms.
3. **Enterprise AI integration and solutions roles**: forward deployed / solutions engineers, cloud AI
   architects, consulting and IT services, internal AI teams at non-tech enterprises.
Notes: research/topics/ai-engineer-roles.md, interviews-ai-native.md, interviews-big-tech.md,
interviews-ai-integration.md.

## How the owner likes to work
- Explain simply first: rough big picture, which component talks to which, then detail.
- Notes must be readable on a phone: short lines, bullets, small diagrams, few wide tables.
- Hinglish is fine for explainers. Research notes with citations stay in English.
- Always separate verified facts from unverified background knowledge (tags in AGENTS.md).

## Done so far
- [x] Research agent, `/research` command, CLI, templates, source log (see AGENTS.md).
- [x] Note: customer support agents (Klarna, Intercom Fin, Sierra, Decagon, Agentforce), confidence medium.
      -> research/topics/customer-support-agents.md
- [x] Beginner explainer: chatbot memory, sessions, single vs multi agent. UNVERIFIED (general knowledge).
      -> docs/chatbot-memory-explained.md
- [x] Local setup, tool-neutral instructions, Colab starter notebook. -> docs/mac-setup.md, experiments/
- [x] Interview research for 3 company categories (low-medium confidence, mostly third-party sources).
      -> research/topics/interviews-*.md, summary and study plan in docs/interview-prep-map.md
- [x] Phase 1 research: Indian IT services hiring process, AI interview questions, AI roles (low to medium confidence;
      many official pages were unreadable). -> research/topics/it-services-*.md

## Next, in order
Phase 1 prep (IT services): build ONE small RAG project end to end (Colab), because project walkthrough, RAG and
Python are the most reported interview topics. Practise the 15-question bank in research/topics/it-services-ai-interview-questions.md
and the "what I would build for a client" script in it-services-ai-roles.md.
0. Read docs/interview-prep-map.md. Phase 1 = IT services (category C, simpler loops). Seniority (fresher vs lateral) is still to be confirmed.
1. **Verify the memory explainer** (highest value). Run the research procedure on "chatbot memory architecture":
   - ChatGPT and Claude memory features (official docs/help pages)
   - LangGraph checkpointers and store (short-term vs long-term memory model)
   - Mem0 and Letta (MemGPT) designs
   - Which stores real products use (Postgres, Redis, vector DBs), how memories are extracted and how
     conflicting facts are updated, privacy/deletion
   Then update docs/chatbot-memory-explained.md: replace [unverified] with cited [confirmed]/[reported].
2. **Verify the first overview**: most common enterprise LLM use cases, and the new AI engineering roles
   (surveys, job postings). Two items in research/backlog.md.
3. **More deep dives** from research/backlog.md: enterprise search/RAG (Glean, Copilot, Notion AI), coding agents,
   internal LLM platforms (Uber, DoorDash, LinkedIn), text-to-SQL, document processing, voice agents,
   MCP/tool exposure, LLM gateways, evals and guardrails.
4. **Experiments on Colab** (experiments/README.md), small steps that mirror the explainer:
   conversation buffer -> summary memory -> tiny vector store -> compare answers;
   then a small fine-tune (LoRA) once the basics work. One notebook per step, numbered.
5. **Open questions to resolve with sources**: whether MCP is used for tool exposure at Sierra/Decagon/Agentforce;
   which LLMs power Fin, Klarna, Decagon; vector DB and cache choices; independent resolution metrics.

## Rules to keep (details in AGENTS.md)
Public repo: no secrets, no personal info, no private repo names, no copied text. Cite every claim.
Ask before installing software or pushing. Update this file when a step is done.
