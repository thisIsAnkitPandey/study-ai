# Job Posts — what companies ask for

Saved: Week 2 (Dec 2026), found with a web search. Some listings may be older or already closed, so open the links to check.
Recheck in Month 4: tick what I can do now.

Details marked *(summary)* come from the search summary, not the full post. Open the link to fill in the rest.

---

| # | Role — Company | Link | Notes *(summary)* |
|---|---|---|---|
| 1 | AI Engineer – LLMs, Agents & RAG — EY | [careers.ey.com](https://careers.ey.com/ey/job/AI-Engineer-LLMs,-Agents-&-RAG-HF/1267376001/) | LLMs, agents, RAG |
| 2 | AI Engineer – LLM, AI Agents — Strider (enterprise software) | [onstrider.com](https://www.onstrider.com/jobs/ai-engineer-90e69ec9) | LLM agents for enterprise software |
| 3 | AI Engineer (GenAI / LLMs / RAG) — DevUps | [torre.ai](https://torre.ai/post/Qwe1GNYw-devups-ai-engineer-genai-llms-rag) | GenAI, LLMs, RAG |
| 4 | AI Engineer, RAG — Eloquent AI | [jobs.dukecapitalpartners](https://jobs.dukecapitalpartners.duke.edu/companies/eloquent-ai/jobs/56052768-ai-engineer-rag) | RAG-focused |
| 5 | Generative AI Engineer — Infosys | [freehire.me](https://freehire.me/jobs/generative-ai-or-gen-ai-engineer-2026-infosys-t7hp2v53) | Agentic AI systems, **MCP** integrations, enterprise APIs; 5–8 yrs |
| 6 | Agent & Applied AI Engineer — (New York) | [indeed.com](https://www.indeed.com/viewjob?jk=8ccee57d111685a6) | Agents + applied AI |
| 7 | Applied AI Engineer — Asurion | [workday](https://asurion.wd5.myworkdayjobs.com/asurioncareers_us/job/us-work-at-home/applied-ai-engineer_asu0022047) | **Eval frameworks**: offline evals, LLM-as-judge, human review, production monitoring, used as the source of truth for shipping decisions |
| 8 | Applied AI Engineer, Codex Core Agent — OpenAI | [openai.com](https://openai.com/careers/applied-ai-engineer-codex-core-agent-san-francisco/) | Run **evals** for agent performance, regressions, failure modes (stretch role) |
| 9 | Senior Applied AI Engineer — Handshake | [zapply.jobs](https://zapply.jobs/jobs/2811dfb1-65ca-4879-85f7-51e99eb67bd9/) | Building an **evals platform** for data quality (senior) |
| 10 | Applied AI Engineer — Model ML | [modelml.com](https://modelml.com/open-positions/applied-ai-engineer) | Applied AI |

---

## Stretch: the big AI labs

| Role — Company | Link | Notes *(summary)* |
|---|---|---|
| Applied AI Engineer (Enterprise / Commercial / Startups / Public Sector) — **Anthropic** | [Commercial](https://job-boards.greenhouse.io/anthropic/jobs/5483945008) · [Startups, Physical AI](https://job-boards.greenhouse.io/anthropic/jobs/5454673008) · [Enterprise](https://www.welcometothejungle.com/en/companies/anthropic/jobs/applied-ai-engineer_new-york_grg2uwgm) | **4+ yrs** (enterprise often 6+); production LLM apps: prompting, **context engineering, agents, MCP, evals**; Python or TypeScript; customer-facing |
| Grok Engineer / Grok Field Engineer — **xAI** | [Lead Grok Engineer](https://job-boards.greenhouse.io/xai/jobs/4925855007) · [Grok Field Engineer](https://job-boards.greenhouse.io/xai/jobs/4914576007) | Senior 6+ yrs (field role 3+); Python / TypeScript (/ Rust); prompt engineering; take-home + technical screen |
| Forward Deployed Engineer — **OpenAI** | [FDE SF](https://openai.com/careers/forward-deployed-software-engineer-sf-san-francisco/) · [FDE Gov](https://openai.com/careers/forward-deployed-engineer-gov-washington-dc/) | **5+ yrs** (software FDE 7+); production Python/JS, LLM-powered systems; customer-facing; up to 50% travel |

**What the labs add on top of the regular posts:**
- **4–7+ years of experience** and **customer-facing** work (helping companies build on the models). This matches the plan's honest view: aim for an AI engineer job first, then the labs after 1–2 years.
- **TypeScript** appears as often as Python. My plan is Python-first, so add TypeScript later if I aim for these roles.
- The technical topics (context engineering, agents, MCP, evals) are all already in my plan.

**For an experienced software engineer with 0 years of AI experience:**
- The "X+ years" in these posts are mostly **total engineering years** ("5+ years of engineering experience"), not years of AI work. Some ask for 1–2 years on LLM systems *within* that.
- So the gap is usually **proof of AI skills**, not years: shipped LLM projects, ideally something real people use. That's what my portfolio, take-homes and AWS-deployed capstone are for.
- Most open AI-engineer roles are on the applied side (LLM APIs, RAG, evals, agents), which fits backend/full-stack engineers best. ML-research roles are a different track.

---

## Patterns across the search results

**Asked for again and again:**
- **Python**, including backend/APIs (FastAPI), plus uv/Poetry, type hints, async, testing
- **RAG**: chunking, embeddings, retrieval, reranking, vector DBs (FAISS, Pinecone, Weaviate, Milvus)
- **Agents**: tool/function calling, LangChain / **LangGraph** / CrewAI / AutoGen; agentic workflows mixing LLMs, tools and plain code
- **Evals**: test sets, catching regressions, LLM-as-judge, "write evals as you build"
- **Production**: Docker, a cloud (AWS / Azure / GCP), Git, CI/CD, monitoring/observability, cost + latency
- **Safety**: hallucination mitigation, guardrails, prompt injection
- **LLM APIs** (OpenAI, Anthropic) and **MCP**

**Experience asked:** from ~1–2 years up to 5+ years. Several say a **shipped project used by real people** matters more than certificates.

## How my plan covers this

| Skill from posts | Where in my plan |
|---|---|
| Python, uv, type hints, async, testing | A1, B9 |
| RAG, embeddings, reranking, vector DBs | A1 ✅ (cosine), P14–P19 |
| Tool calling, MCP | P7–P11 |
| Agents, LangGraph | AG1–AG13 (AG11 = LangGraph) |
| Evals, LLM-as-judge, regressions | **EH (next!)**, P19, AG7, P32 |
| FastAPI, Docker, deploy, CI/CD | P28, P32, P33 |
| Monitoring, cost/latency | P29, P30 |
| Guardrails, prompt injection | P31 |
| Cloud LLM APIs | P5 |
| AWS (IAM, S3, Bedrock, deploy) | **P36, P37** (added after this search) · capstone deployed on AWS |
| **Gap:** a managed vector DB (Pinecone etc.) | P16 builds the internals; try one hosted DB in P17/P18 |

**Sources:** [EY](https://careers.ey.com/ey/job/AI-Engineer-LLMs,-Agents-&-RAG-HF/1267376001/) · [Strider](https://www.onstrider.com/jobs/ai-engineer-90e69ec9) · [DevUps](https://torre.ai/post/Qwe1GNYw-devups-ai-engineer-genai-llms-rag) · [Eloquent AI](https://jobs.dukecapitalpartners.duke.edu/companies/eloquent-ai/jobs/56052768-ai-engineer-rag) · [Infosys](https://freehire.me/jobs/generative-ai-or-gen-ai-engineer-2026-infosys-t7hp2v53) · [Indeed NY](https://www.indeed.com/viewjob?jk=8ccee57d111685a6) · [Asurion](https://asurion.wd5.myworkdayjobs.com/asurioncareers_us/job/us-work-at-home/applied-ai-engineer_asu0022047) · [OpenAI](https://openai.com/careers/applied-ai-engineer-codex-core-agent-san-francisco/) · [Handshake](https://zapply.jobs/jobs/2811dfb1-65ca-4879-85f7-51e99eb67bd9/) · [Model ML](https://modelml.com/open-positions/applied-ai-engineer) · [KORE1 template](https://www.kore1.com/generative-ai-engineer-job-description-template/) · [Interview Kickstart](https://interviewkickstart.com/job-description/llm-engineer)
