# Interviews: AI/ML/LLM roles at big tech and large product companies

_Researched: 2026-12-11 · Confidence: low-medium (one official Amazon page read in full; Google and Microsoft official pages not retrievable; rest is third-party) · Tags: interviews, big-tech, AI-engineer, ML-system-design_

## TL;DR
- Loops reuse the classic SWE skeleton (screen, then 4-6 rounds of ~45-60 min, then committee/debrief), with AI roles swapping some rounds for ML/LLM design, ML fundamentals and domain depth. [reported] https://prepfully.com/interview-guides/meta-machine-learning-engineer.md
- Company-published guidance is thin. Amazon publishes the most (Leadership Principles, STAR, loop shape). Google's prep pages could not be read in this session. [confirmed] https://www.aboutamazon.com/news/workplace/amazon-interview-guide
- Behavioral weight differs by company: Amazon puts Leadership Principles in every round, Meta has a dedicated behavioral round, Google a "Googleyness" round. [confirmed for Amazon / reported for others]
- LLM-era shifts: Meta reportedly added an AI-assisted coding round (Oct 2025) and specialises ML design by subdomain (GenAI/LLM, vision, recsys) since 2026. [reported] https://prepfully.com/interview-guides/meta-machine-learning-engineer.md
- Public LLM-design prompts center on RAG, cost/latency, hallucination control, observability. [reported] https://dev.to/feng_zhang_cedb4581bee881/genai-llm-system-design-interview-guide-2026-5oj

## Questions
1. How is the loop structured round by round, and how does it differ from a classic SWE loop?
2. What kinds of questions are asked (coding, system design, ML/LLM design, fundamentals, behavioral)?
3. What is company-published vs candidate-reported?
4. What preparation advice applies?
5. What is not public?

## Loop structure by company

**Amazon (applied scientist) [confirmed]** https://atoz.amazon/en-us/jobs/hiring-process/interview-prep/applied-scientist
- Online application, then one or two 60-minute technical phone screens with a senior team leader, then a loop of four 55-minute interviews with members of the science community, outcome typically within ~5 business days.
- Each interviewer covers a different area: technical (problem solving and coding, depth and breadth of knowledge, a tech talk) or Leadership Principles behaviors (2-3 behavioral questions each). The page says no brain teasers. It does not explicitly mention system design.
- General Amazon guide: loop is 4-6 interviews of 45-60 min including a Bar Raiser from outside the hiring team; technical roles spend about half the time on technical assessment, the rest behavioral; debrief after the loop. [confirmed] https://www.aboutamazon.com/news/workplace/amazon-interview-guide
- A third-party summary reports leadership questions appear in every round, even technical ones. [reported] https://igotanoffer.com/en/advice/amazon-applied-scientist-interview

**Meta (ML engineer) [reported]** https://prepfully.com/interview-guides/meta-machine-learning-engineer.md
- Recruiter screen (~30 min), 45-min technical screen in a non-executing editor, then onsite of about 4-6 45-min rounds: two coding rounds (two medium-to-hard problems each), ML system design (one round for mid levels, often two for staff), behavioral. Then hiring committee and team matching.
- New: a 60-minute AI-enabled coding round (replacing one coding round) with an AI chat panel; phases are debug an unfamiliar codebase, add a feature, optimize. Graders reportedly look at critical evaluation of AI output, targeted testing, and communication, not volume of AI use. Many candidates reportedly do not finish the last phase and still pass.
- ML design round reportedly weighs heavily in leveling.

**Google (SWE baseline) [reported]** https://www.levels.fyi/blog/google-software-engineer-interview-process.html
- 45-min phone screen (~40 min coding), then digital onsite of five 45-min interviews. Junior levels: four DSA plus one Googleyness/Leadership; senior levels: three DSA, one system design, one Googleyness. Scores go to a hiring committee (usually three senior engineers), then team-matching fit calls; scores valid about a year.
- That article does not cover ML/AI-specific roles. How Google's ML/LLM roles differ is a gap here. Google's official "How we hire" and "Interview tips" pages returned only navigation text via fetch. https://www.google.com/about/careers/applications/interview-tips/

**Microsoft [reported, weak]** https://www.interviewquery.com/prep-guides/microsoft-ai-engineer
- Search snippets (page itself returned HTTP 429, not read) say AI Engineer loops run about 7 rounds over ~4 weeks, emphasize wiring Azure AI services into products rather than training models from scratch, and mix DSA with AI topics. Team-dependent. Treat as unverified.

**Difference from a classic SWE loop [inferred from the above]**: fewer or lighter pure-DSA rounds at senior levels, plus one or two ML/LLM design rounds, ML fundamentals or "depth and breadth" discussion, and (at Amazon) a tech talk or past-project deep dive.

## Example questions by round
All paraphrased from public guides; none from leaked or NDA material.

**Coding [reported]** https://prepfully.com/interview-guides/meta-machine-learning-engineer.md
- Lowest common ancestor in a binary tree; k closest points to the origin; count occurrences in a sorted array in log time; can a string become a palindrome after deleting one character; simplify a Unix-style path; next lexicographic permutation.
- Amazon's own prep page links a sample recursive "staircase" problem. [confirmed] https://atoz.amazon/en-us/jobs/hiring-process/interview-prep/applied-scientist
- AI-assisted round: debug, extend and optimize an existing codebase with a chat assistant. [reported, Meta]
- Microsoft candidate reports mention classics like reversing a linked list and thread vs process. [reported, snippet only] https://www.interviewquery.com/prep-guides/microsoft-ai-engineer

**Classic system design [reported]**: expected at senior levels (Google L5-6, per Levels.fyi above). Specific prompts were not captured in this session.

**ML / LLM system design [reported]**
- Recommendation and ranking: Reels recommendation, news feed ranking, ads click prediction, harmful content detection, marketplace classification pipeline. https://prepfully.com/interview-guides/meta-machine-learning-engineer.md
- LLM: conversational agent over an enterprise knowledge base (RAG), AI chatbot, document Q&A, coding agent, voice assistant. https://dev.to/feng_zhang_cedb4581bee881/genai-llm-system-design-interview-guide-2026-5oj and https://www.kdnuggets.com/how-to-answer-ai-system-design-interview-questions
- Follow-ups reported: keeping retrieval correct as millions of documents change, secure multi-tenant RAG. https://dev.to/rishi_kora/the-ai-engineer-interview-decoded-the-5-question-clusters-and-how-to-answer-design-a-rag-system-49ph (snippet only)
- Frameworks reported: clarify data sources, privacy, latency budget, error tolerance, scale, freshness, third-party API allowed; then ingestion/chunking, embeddings plus metadata, hybrid retrieval, cross-encoder reranking, generation with streaming, semantic caching, time-to-first-token, guardrails (PII, toxicity), tracing. https://dev.to/feng_zhang_cedb4581bee881/genai-llm-system-design-interview-guide-2026-5oj
- LLM gateway and eval-pipeline prompts: no sourced big-tech example found; [inferred] as plausible variants of the above, not evidence.

**ML fundamentals [reported]**: overfitting, regularization, algorithm trade-offs, feature engineering (normalizing, bucketing). https://prepfully.com/interview-guides/meta-machine-learning-engineer.md
Amazon scientist: "depth and breadth" of ML knowledge. [confirmed] https://atoz.amazon/en-us/jobs/hiring-process/interview-prep/applied-scientist

**Behavioral [confirmed/reported]**
- Amazon: prior successes/failures mapped to the 16 Leadership Principles, probing what you did and why. [confirmed] https://www.aboutamazon.com/news/workplace/amazon-interview-guide
- Meta: 4-5 questions with follow-ups on conflict, growth, ambiguity, results, communication. [reported] https://prepfully.com/interview-guides/meta-machine-learning-engineer.md

## Company-published vs candidate-reported
- Published: Amazon applied-scientist prep page and general interview guide (read in full). https://atoz.amazon/en-us/jobs/hiring-process/interview-prep/applied-scientist
- Google publishes "Hiring process" and "Interview tips" pages, but contents were not retrievable here (a gap, not a claim).
- Meta, Microsoft: no official page read; everything above is third-party prep sites and crowdsourced reviews (Glassdoor-type). Treat details as dated and team-specific.

## Preparation advice
- Amazon (official): build STAR stories with metrics, map them to Leadership Principles, keep answers ~2-3 minutes, use "I" for your own contribution. [confirmed] https://www.aboutamazon.com/news/workplace/amazon-interview-guide
- Meta (reported): vary coding problem types, do mock ML design interviews, design familiar products with conventional architectures, ask the recruiter which ML subdomain the design round targets, keep a behavioral story bank. https://prepfully.com/interview-guides/meta-machine-learning-engineer.md
- LLM design (reported): be specific about trade-offs, explain where latency and cost come from, treat hallucination mitigation and tracing as core, know the internals of any framework you name; you need not train frontier models. https://dev.to/feng_zhang_cedb4581bee881/genai-llm-system-design-interview-guide-2026-5oj
- Ask the recruiter for the exact round list; formats vary by team and level. [reported] https://igotanoffer.com/en/advice/amazon-applied-scientist-interview
- [inferred] Practice using an AI assistant critically in a coding setting, since at least one large company has formalized it.

## Architecture / Data layer / Agents and tools / Models / Evals / Scale
Not applicable to this topic (interview research, not a system write-up).

## Team / roles mentioned
Applied scientist (Amazon), ML engineer (Meta), AI engineer (Microsoft), SWE (Google). Amazon scientists are described as working with software engineers to productionize models. [confirmed] https://atoz.amazon/en-us/jobs/hiring-process/interview-prep/applied-scientist

## Gaps (not publicly disclosed or not verified)
- Google official hiring/interview-tips content; Google ML/LLM-specific loop.
- Microsoft, Apple, Uber, Salesforce, Atlassian, Shopify, Adobe, Netflix, LinkedIn: not researched this session. Suggested next: each company's careers "interview process" page and engineering blog posts.
- Official rubrics, question banks, pass rates, and how AI-tool use is graded (outside Meta's reported format). Amazon's guide states no AI-tool policy.
- Reliability of third-party round counts; verify with recruiter.
- Real big-tech LLM gateway / eval-pipeline questions: none found in public material.

## Sources
- [confirmed] Amazon applied scientist loop, topics, prep → https://atoz.amazon/en-us/jobs/hiring-process/interview-prep/applied-scientist
- [confirmed] Amazon interview guide (stages, Bar Raiser, STAR, LPs) → https://www.aboutamazon.com/news/workplace/amazon-interview-guide
- [reported] Meta ML engineer loop, AI-enabled round, examples → https://prepfully.com/interview-guides/meta-machine-learning-engineer.md
- [reported] Google SWE loop and committee → https://www.levels.fyi/blog/google-software-engineer-interview-process.html
- [reported] LLM/RAG design interview guide → https://dev.to/feng_zhang_cedb4581bee881/genai-llm-system-design-interview-guide-2026-5oj
- [reported, snippet only] AI system design prompts → https://www.kdnuggets.com/how-to-answer-ai-system-design-interview-questions
- [reported, snippet only] RAG question clusters → https://dev.to/rishi_kora/the-ai-engineer-interview-decoded-the-5-question-clusters-and-how-to-answer-design-a-rag-system-49ph
- [reported, snippet only] Microsoft AI engineer guide → https://www.interviewquery.com/prep-guides/microsoft-ai-engineer
- [reported, snippet only] Amazon applied scientist third-party guide → https://igotanoffer.com/en/advice/amazon-applied-scientist-interview
- [unreadable] Google interview tips (nav text only) → https://www.google.com/about/careers/applications/interview-tips/
