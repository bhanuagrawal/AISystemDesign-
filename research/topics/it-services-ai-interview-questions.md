# Indian IT services: AI / GenAI interview content

_Researched: 2026-12-11 · Confidence: low · Tags: interviews, phase-1, India, IT services, fresher + lateral_

Method note: WebSearch + WebFetch only. Glassdoor, LeetCode, InterviewBit, Dataford, Naukri,
Interview Query and Accenture pages returned 403/404/429 on fetch. Candidate-report claims below come from
search-result summaries of those pages, NOT full reads. Treat them as pointers. Only the TCS NQT page (via
search), NVIDIA blog, Business Today, Microsoft news page and DataCamp RAG page were read via fetch.

## TL;DR
- Reported pattern: a technical round, a managerial round, then HR. For GenAI roles the technical round
  is mostly RAG, LLM basics, Python, and a deep walk through your own project. [reported]
- Depth is "explain and justify", not "derive and design at scale". Resume claims get probed hard
  (one TCS report: why no vector DB in your NLP pipeline). [reported]
- HR is short and checklist-like: why company, relocation, domain flexibility, salary, joining. [reported]
- Very little company-published guidance exists on interview content. Sources are anonymous and thin.
- Coverage is uneven: good for Infosys, Wipro, HCLTech, Capgemini, TCS; weak for Cognizant (GenAI),
  Accenture, LTIMindtree; almost nothing for Tech Mahindra.

## Questions
1. What do technical rounds ask, in what order? 2. What example questions per company?
3. How deep versus product firms? 4. What do HR/managerial rounds cover?
5. What prep order for 2-4 weeks? 6. Which certifications/platforms matter?

## 1. Topics by frequency (as reported)
Order is my synthesis of how often topics appear across the thin reports. [inferred]
1. Your project walkthrough and architecture. Reported at Infosys, TCS, LTIMindtree, Accenture, Capgemini.
   https://www.glassdoor.co.in/Interview/Infosys-Interview-E7927-RVW103169118.htm [reported, snippet only]
2. Python (basic coding, Pandas). Easy coding such as prime/Fibonacci reported at TCS and Capgemini; Infosys
   candidate called Python "tricky".
   https://www.glassdoor.ca/Interview/Tata-Consultancy-Services-Interview-E13461-RVW101060107.htm [reported]
3. RAG: chunking, retrieval, reranking, evaluation, hallucination. Infosys, Wipro, HCLTech, Capgemini.
   https://www.interviewquery.com/guides/wipro-ai-engineer [reported, commercial]
4. LLM and transformer basics: attention, transformer vs RNN/LSTM, temperature. Capgemini, LTIMindtree,
   Accenture, Cognizant.
   https://www.glassdoor.sg/Interview/Capgemini-Interview-E3803-RVW99746333.htm [reported]
5. ML and DL basics: ML vs DL vs AI, regression vs classification, ARIMA, preprocessing, feature
   engineering, EDA, CNN/RNN. TCS, Accenture.
   https://www.glassdoor.com/Interview/Tata-Consultancy-Services-Interview-E13461-RVW98537480.htm [reported]
6. SQL, DBMS, OOP (fresher-heavy; Cognizant, TCS). https://www.glassdoor.co.in/Interview/Cognizant-Interview-E8014-RVW93303013.htm [reported]
7. LangChain/agents: Infosys (retrieval in LangChain), HCLTech (RAG, LangChain, agents round).
   https://static.glassdoor.com.br/Interview/HCLTech-Data-Science-Interview-Questions-EI_IE553909.0,7_KO8,20_IP3.htm [reported]
8. Cloud AI + MLOps: Accenture (Azure AI services, deployment, MLOps); TCS (SageMaker Studio questions).
   https://www.glassdoor.ca/Interview/Accenture-Interview-E4138-RVW100009957.htm [reported]
9. Fine-tuning (LoRA), open-source LLMs: Wipro first round. [reported, commercial] (Interview Query link above)
10. API integration, embeddings/vector DB details: no direct report found; appear only via follow-ups to projects. [inferred]

## 2. Example questions (paraphrased, by company)
- Infosys: describe your GenAI projects and architecture; what is retrieval in LangChain; which Llama 3.2
  parameters affect output; how to optimise RAG retrieval. [reported] https://www.glassdoor.co.in/Interview/Infosys-Interview-E7927-RVW103169118.htm and https://static.glassdoor.com.ar/Interview/Infosys-Interview-Questions-E7927_P68.htm
- Wipro: chunking, reranking, RAG eval metrics, LoRA, attention, open-source LLMs, handling hallucination.
  [reported, commercial] https://www.interviewquery.com/guides/wipro-ai-engineer ; https://dataford.io/interview-guides/wipro/genai-engineer
- TCS: ML vs DL vs AI; ARIMA; regression vs classification; preprocessing and EDA; swap without a temp
  variable; primality; Fibonacci; for a 2027-batch Prime candidate, resume-driven questions on an NLP
  pipeline and why no vector DB. [reported]
  https://leetcode.com/discuss/post/8400442/my-tcs-prime-interview-experience-2027-b-iwe0/ (snippet only)
- HCLTech: effect of increasing chunk size; loading PDFs when PDF loaders are blocked by the employer;
  phone screen on GenAI/ML/Python. [reported] (HCLTech Glassdoor link above)
- Capgemini: transformer and self-attention; RNN vs LSTM and why transformers won; RAG architecture;
  Pandas; easy Python. [reported]
- Accenture: transformers/LLMs, CV questions, Azure AI services, RAG, MLOps deployment, CNN/RNN,
  how to evaluate a generative model. [reported]
- Cognizant: biggest problems in enterprise GenAI adoption; a report where the interviewer wrongly said
  higher temperature lowers randomness (so do not argue; calmly state your reasoning). [reported]
- LTIMindtree: GenAI concepts test, then in-person round on your project's architecture and impact;
  transformers vs RNN. [reported] https://dataford.io/interview-guides/ltimindtree/genai-engineer (commercial)
- Tech Mahindra: no questions found. Only a 2023 GenAI Architect listing without content. Gap.

## 3. Depth versus product companies
- IT services: breadth, definitions, "why did you choose X", project ownership. Python is basic to
  medium. Reported evidence is mixed: some candidates say moderate, one TCS candidate said the interviewer
  dismissed AI work. [reported] Interviewer variance is high.
- Product companies and AI-native: deeper design, evals, scale, coding. See research/topics/interviews-big-tech.md. [inferred comparison]
- Practical implication: be able to explain each resume line to 3 follow-ups deep. [inferred]

## 4. HR / managerial round
- Reported TCS questions: why TCS, why hire you, would you accept a role outside your preferred domain,
  adaptability, learning style, package discussion, document verification. [reported]
  https://www.glassdoor.ca/Interview/Tata-Consultancy-Services-Interview-E13461-RVW101060107.htm
- Relocation willingness is described as near-mandatory at mass recruiters (TCS, Infosys, Wipro); HR rounds
  about 15-25 min. [reported, commercial prep site] https://jobrise.io/en/blog/hr-round-20-questions-guaranteed/
- Salary and notice period are standard topics. [reported] Bond and shift questions: not found in sources. Gap.
  Lateral candidates should expect notice-period and buyout questions. [inferred]
- Communication: clear, structured English; answer in problem-approach-result form; admit unknowns. [inferred]
  No company-published communication rubric found.
- Official TCS NQT page: test has Foundation and Advanced sections; score decides Prime/Digital/Ninja
  interviews; Prime/Digital need Advanced; candidates are judged mainly on the chosen skill plus usual
  interview. [confirmed] https://www.tcs.com/careers/india/tcs-all-india-nqt-hiring (seen via search result only)

## 5. Prep plan, 2-4 weeks [inferred]
Week 1: Python (lists/dicts/strings, Pandas), SQL joins/group by, ML and DL basics, bias-variance, metrics.
Week 2: LLM basics, transformers, prompting, embeddings, vector DB, RAG end to end (build one small app).
Week 3: LangChain/LlamaIndex, one cloud (Azure OpenAI or Bedrock), API integration, MLOps basics, evals.
Week 4: Rewrite 2 projects as 2-minute stories with architecture, trade-offs, metrics; mock HR answers
(why company, relocation, shifts, notice period); mock interviews aloud.
If only 2 weeks: skip week 3 detail, keep one cloud and one RAG project.
Fresher: weight Python, SQL, OOP, DBMS, project. Lateral (2-6 yrs): weight project depth, production
issues, cloud, notice period.

## 6. Certifications and platforms
- No source showed these firms asking about AI-900/AI-102/Databricks certs in interviews. Gap.
- TCS announced certifying 25,000+ employees on AWS generative AI services (Nov 2023). [confirmed via filing report]
  https://www.businesstoday.in/latest/corporate/story/tcs-partners-with-aws-on-generative-ai-practices-will-train-25000-employees-for-certifications-407308-2023-11-27
- NVIDIA blog: TCS 50,000+ AI associates; Wipro 225,000+ trained; Tech Mahindra 45,000+ reskilled;
  Infosys NVIDIA CoE. No certifications named. [reported, vendor blog] https://blogs.nvidia.com/blog/accelerating-india-ai-adoption/
- Microsoft: Cognizant, Infosys, TCS, Wipro deploy M365 Copilot; TCS and Wipro mention GitHub Copilot or
  GitHub tech; Azure OpenAI not named. [reported, vendor] https://news.microsoft.com/source/asia/2025/12/11/cognizant-infosys-tcs-and-wipro-emerge-as-frontier-firms-with-microsoft-deploying-copilot-and-agentic-ai-across-the-enterprise/
- Inference: a cloud AI cert (Azure, AWS) is a plausible tie-breaker, since employers train on these.
  [inferred]

## Questions bank by topic (15 most common) with hint answers
All hints are my own wording. RAG hints draw on https://www.datacamp.com/blog/rag-interview-questions [reported]; others [inferred].
1. Walk me through your project. Hint: problem, data, architecture, your role, one hard bug, measured result. [inferred]
2. ML vs DL vs AI? Hint: nested sets; ML learns from data, DL uses deep neural nets. [inferred]
3. Regression vs classification? Hint: continuous vs categorical target; name metrics for each. [inferred]
4. Overfitting and how to reduce it? Hint: regularisation, more data, early stopping, cross-validation. [inferred]
5. Python: list vs tuple, dict use, a simple coding task. Hint: mutability, hashing, practise primes/Fibonacci. [inferred]
6. SQL: joins, group by, second highest salary. Hint: use window functions or subquery. [inferred]
7. How does a transformer work / why beat RNNs? Hint: self-attention is parallel and captures long range. [inferred]
8. What is temperature? Hint: higher means more random sampling, lower more deterministic. [inferred]
9. What is RAG and why use it? Hint: retriever plus generator; fresher domain facts, fewer made-up answers. [reported, DataCamp]
10. How do you chunk documents; effect of size? Hint: small precise but loses context, large keeps context but dilutes focus; try overlap. [reported, DataCamp]
11. How to improve retrieval? Hint: hybrid sparse+dense search, reranking, query rewriting, metadata filters. [reported, DataCamp]
12. How to reduce hallucination? Hint: ground answers in context, require citations, post-checks, say "don't know". [reported, DataCamp]
13. What are embeddings and a vector DB? Hint: vectors capture meaning; DB finds nearest items. [reported, DataCamp]
14. How do you evaluate RAG or a generative model? Hint: retrieval precision/recall, answer faithfulness, human review, A/B tests. [reported, DataCamp]
15. LangChain basics and deploying with Azure OpenAI/Bedrock? Hint: chains, retrievers, prompts, API key via env, monitoring and cost. [inferred]
Also prepare HR: why this company, relocation, shifts, notice period, strengths, weakness. [inferred]

## Gaps (not publicly disclosed or not found)
- Official interview content from any of the nine firms; only TCS NQT structure found.
- Tech Mahindra, Accenture, LTIMindtree, Cognizant GenAI details; bond and shift questions.
- Full reads of Glassdoor/LeetCode/prep sites (blocked). Next: AmbitionBox, GeeksforGeeks experiences,
  Reddit r/developersIndia threads, retry Glassdoor links manually.
- Fresher vs lateral split is not clearly given in sources.

## Sources
- [reported] Infosys GenAI reports → https://www.glassdoor.co.in/Interview/Infosys-Interview-E7927-RVW103169118.htm
- [reported] Infosys March 2026 GenAI experience → https://static.glassdoor.com.ar/Interview/Infosys-Interview-Questions-E7927_P68.htm
- [reported, commercial] Wipro AI engineer → https://www.interviewquery.com/guides/wipro-ai-engineer
- [reported, commercial] Wipro / Infosys / LTIMindtree GenAI guides → https://dataford.io/interview-guides/wipro/genai-engineer
- [reported] Capgemini GenAI → https://www.glassdoor.sg/Interview/Capgemini-Interview-E3803-RVW99746333.htm
- [reported] Cognizant → https://www.glassdoor.co.in/Interview/Cognizant-Interview-E8014-RVW93303013.htm
- [reported] TCS AI/ML → https://www.glassdoor.com/Interview/Tata-Consultancy-Services-Interview-E13461-RVW98537480.htm
- [reported] TCS Prime 2027 → https://leetcode.com/discuss/post/8400442/my-tcs-prime-interview-experience-2027-b-iwe0/
- [reported] HCLTech → https://static.glassdoor.com.br/Interview/HCLTech-Data-Science-Interview-Questions-EI_IE553909.0,7_KO8,20_IP3.htm
- [reported] Accenture → https://www.glassdoor.ca/Interview/Accenture-Interview-E4138-RVW100009957.htm
- [reported, commercial] HR guide → https://jobrise.io/en/blog/hr-round-20-questions-guaranteed/
- [confirmed] TCS NQT → https://www.tcs.com/careers/india/tcs-all-india-nqt-hiring
- [confirmed] TCS AWS certification → https://www.businesstoday.in/latest/corporate/story/tcs-partners-with-aws-on-generative-ai-practices-will-train-25000-employees-for-certifications-407308-2023-11-27
- [reported] NVIDIA skilling → https://blogs.nvidia.com/blog/accelerating-india-ai-adoption/
- [reported] Microsoft Copilot deployments → https://news.microsoft.com/source/asia/2025/12/11/cognizant-infosys-tcs-and-wipro-emerge-as-frontier-firms-with-microsoft-deploying-copilot-and-agentic-ai-across-the-enterprise/
- [reported] RAG Q&A → https://www.datacamp.com/blog/rag-interview-questions
