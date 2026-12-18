# AI Engineering — Complete Learning Plan

Goal: learn AI engineering **properly** — understand how models work underneath, and be able to build, evaluate and ship real AI products.

**Language:** **Python for everything** (it's the main language of AI jobs and libraries). JavaScript appears only occasionally, as a short side-by-side for understanding (e.g. how a browser reads a streamed reply) — never a full project.
**Models:** Ollama (local, free) for most work; a cloud API where noted; Google Colab (free GPU) for training.

Legend: ✅ done · ⬜ to do · 🎯 interview / take-home favourite · ⭐ optional extra

---

## How to use this plan

There are **two tracks. Do them in parallel**, not one after the other:

| | Track A — Foundations | Track B — Applied AI Engineering |
|---|---|---|
| What | Math, ML, deep learning, how LLMs work inside | Building apps: prompts, tools, MCP, RAG, agents, production |
| Suggested split | ~1 of every 3 sessions | ~2 of every 3 sessions |

Why parallel: Track B keeps you motivated with working apps; Track A slowly makes you understand *why* they behave the way they do. By the end, they meet.

**The project loop (every project, no exceptions):**
1. **Build** — the tutor writes a small commented first version; you read every line
2. **Run** — see real output on your machine
3. **Extend** — *you* write the exercise features yourself (the tutor reviews, helps when stuck); from Month 2, add a few tests
4. **Break** — break it on purpose, read the logs, find out why
5. **Quiz** — the tutor asks 3–5 questions; you explain the concept back in your own words
6. **Design it** (from Week 3, ~20 min) — draw the project as an ASCII diagram (HLD), ask "what breaks at 1000 users?", name the trade-offs; look at how the code is split into classes/modules (LLD)
7. **Ship** — prepare README + `.gitignore`, then commit and push to your personal GitHub
8. **Journal** — add the entry to `JOURNAL.md`

**Safeguards (what usually goes wrong, and the rule against it):**
- **Forgetting old topics** → every week's catch-up day starts with 10 random interview questions from *earlier* weeks.
- **Moving on without understanding** → a checkpoint is passed only if you build it **without looking** and explain it out loud. Fail = repeat that week before moving on.
- **Falling behind and quitting** → log your hours in the journal. After Week 2, or whenever you're more than 1 week behind, switch to the "~2 hours/day" list for good — no guilt. Never skip the catch-up day to "save time".
- **The tutor doing the work for you** → in step 3 (Extend), the tutor gives hints and reviews but does **not** write your exercise code, even if asked to "just do it" — unless you've been stuck for 20+ minutes.
- **The field changes mid-plan** → before each phase, the tutor checks current docs/versions for the tools in it and updates this plan if something better has replaced them.
- **Evals too late** → the eval harness (EH) is built in Month 1 and reused by every project that measures quality.
- **A small model grading itself** → LLM-as-judge must always be a *stronger* model than the one being tested.
- **Surprise API bills** → set a hard monthly spending limit in the provider console before P5.
- **Surprise AWS bills** → before P36: turn on MFA for the root account, create a budget alarm (e.g. $5), and tear down everything after each AWS project.
- **Taking on too much** → AI only, one track. System design and AWS are not separate tracks: they live inside the projects ("Design it" step, P36 in Week 8).
- **Learning in a bubble** → Week 1: save 10 real AI-engineer job posts and map their skills to this plan; re-check in Month 4.

**Keep Track A practical:** learn math only to the level the next project needs, always through code you run.

**Teacher:** one AI tutor is the only resource — no videos, articles or courses. Concepts are taught by step-by-step builds you type and run, plots and diagrams, and interactive pages for visual intuition. Ask "explain it another way" any time. The tutor researches current docs for fast-changing tools and says when something is verified vs from memory.

**Schedule:** see **"6-Month Schedule"** at the bottom (~3 h/day, 6 days/week).

---

# TRACK A — FOUNDATIONS

## A1. Python for AI
- ✅ Python basics refresh: functions, classes, list/dict comprehensions, virtual envs, `uv`/pip
- ✅ **NumPy**: arrays, shapes, broadcasting, matrix multiply — *implement cosine similarity in NumPy*
- ✅ **Pandas**: load a CSV, filter, group, clean data
- ✅ **Matplotlib**: plot a loss curve, a histogram, a scatter of embeddings
- ⬜ **Jupyter / Colab** notebooks

## A2. Math you actually need (intuition first)
- ✅ **Linear algebra:** vectors, dot product, matrices, matrix multiplication, dimensions → *this is what embeddings and attention are*
- ⬜ **Calculus:** derivatives, gradients, chain rule → *this is how models learn (backpropagation)*
- ⬜ **Probability & statistics:** probability distributions, softmax, mean/variance, sampling, Bayes' rule → *this is how models pick the next token*
- ⬜ Mini-project: implement softmax, dot-product similarity and a gradient-descent line fit in NumPy

## A3. Classic machine learning
- ⬜ Concepts: supervised vs unsupervised, features/labels, train/validation/test split, overfitting/underfitting, regularisation, bias–variance
- ⬜ Models: linear & logistic regression, decision trees/random forests, k-means clustering, k-nearest neighbours
- ⬜ Metrics: accuracy, precision, recall, F1, confusion matrix, ROC-AUC
- ⬜ 🎯 Project: spam/ticket classifier with scikit-learn — (1) TF-IDF features, (2) embedding features from Ollama — compare metrics
- ⬜ Project: cluster 200 customer reviews by embeddings (k-means) and label each cluster with the LLM
- **Interview Qs:** Precision vs recall — which matters for spam? For cancer screening? What is overfitting and how do you detect it? Why do you need a test set?

## A4. Deep learning & PyTorch
- ⬜ Neurons, layers, activation functions, loss functions, gradient descent, backpropagation
- ⬜ **Build micrograd** (a tiny autograd engine) — built step by step, typing every line
- ⬜ **PyTorch basics:** tensors, autograd, `nn.Module`, training loop, GPU on Colab
- ⬜ Project: train an MLP on MNIST digits; plot loss; see overfitting happen
- ⬜ Concepts: batches, epochs, learning rate, optimisers (SGD, Adam), dropout, normalisation
- **Interview Qs:** What is backpropagation? What does the learning rate control? Why use mini-batches? What is a vanishing gradient?

## A5. Transformers & LLMs from scratch
- ⬜ **Tokenization:** build a BPE tokenizer; see why numbers and other languages tokenize strangely
- ⬜ **Embeddings & positional encoding**
- ⬜ **Attention & self-attention:** queries, keys, values, multi-head attention
- ⬜ **Build a small GPT** and train it on a text file
- ⬜ **Inference:** sampling, temperature, top-k/top-p, KV cache, why generation is slower than reading the prompt
- ⬜ Project: next-token explorer — show top-5 candidate tokens and probabilities at each step
- **Interview Qs:** Explain a transformer in 2 minutes. What is attention? Why is the context window limited (quadratic cost)? What is the KV cache?

## A6. How modern LLMs are made
- ⬜ Pre-training: data, scale, scaling laws, compute
- ⬜ Post-training: instruction tuning (SFT), RLHF, DPO, constitutional/AI feedback
- ⬜ Base vs instruct vs reasoning ("thinking") models; mixture-of-experts; distillation
- ⬜ Why models hallucinate; knowledge cutoff; sycophancy
- ⬜ Open-weight model ecosystem: Hugging Face Hub, model cards, licences, GGUF, quantization (Q4/Q8)
- ⬜ Project: run a model with Hugging Face `transformers` in Colab; compare it with the same model in Ollama
- **Interview Qs:** Base vs instruct model? What is RLHF / DPO? What are reasoning models and when are they worth the cost? What is quantization?

---

# TRACK B — APPLIED AI ENGINEERING

## B1. Talking to a model
- ✅ **P1. CLI chatbot with memory** — roles, stateless model, streaming
- ✅ **P2. Parameters playground** — temperature, top_p, max tokens, seed, stop sequences
- ✅ **P3. Structured extractor** — messy text → JSON; Pydantic validation; retry on failure
- ✅ **EH. Eval harness** — a tiny reusable script: run N test cases, score them, report accuracy + tokens + latency. Reused by P4, P19, AG7, P26, P32
- ⬜ **P4. Prompt engineering lab** — zero-shot → few-shot → chain-of-thought; measure accuracy of each
- ⬜ **P5. Cloud API + provider switch** — a cloud LLM API (set a spending limit first), keys in `.env`, rate limits, pricing, prompt caching; one `llm()` function for local or cloud
- ⬜ **P6. Reasoning models** — same hard problem with/without "thinking"; compare accuracy, tokens, cost
- **Interview Qs:** Context window? Why resend history? Temperature 0 vs 1? Reliable JSON? Few-shot vs zero-shot? Prompt injection? How is API cost calculated?

## B2. Tools & MCP
- ⬜ **P7. Simple MCP** — add/subtract server, a client that calls tools directly, and a chat where the model picks the tool
- ⬜ **P8. MCP + tool loop + logging** — full model → tool → model loop, JSONL tracing (tokens, latency, errors), debugging bad tool calls
- ⬜ **P9. Useful MCP server** — files/notes tools, MCP **resources** and **prompts**, safe file access, connect to an MCP client / MCP Inspector
- ⬜ **P10. MCP over HTTP + auth** — Streamable HTTP, multiple clients, token auth
- ⬜ **P11. Tool design lab** — same task with 3 vague tools vs 3 well-described tools vs 15 tools; measure how often the model picks right
- **Interview Qs:** What problem does MCP solve? Tools vs resources vs prompts? stdio vs HTTP? How do you secure tools? How many tools is too many?

## B3. Data for AI
- ⬜ **P12. Document parsing** — extract text from PDFs, HTML, Word, scanned images (OCR); tables; cleaning
- ⬜ **P13. Synthetic data & test sets** — generate realistic Q&A pairs from documents with an LLM; check their quality
- **Interview Qs:** How do you handle tables and scanned PDFs in RAG? How do you build an eval set when you have no labelled data?

## B4. RAG & retrieval
- ⬜ **P14. Simple RAG** — chunks, embeddings, cosine similarity, grounded prompt
- ⬜ **P15. Embeddings explorer** — similarity matrix, nearest neighbours, comparing embedding models
- ⬜ **P16. Vector search internals** — brute force vs HNSW on 50k vectors; speed vs recall
- ⬜ 🎯 **P17. Chat with your PDFs** — overlap chunking, Chroma/LanceDB, persistence, citations `[file, page]`
- ⬜ **P18. Better retrieval** — hybrid (BM25 + vectors), re-ranker, query rewriting, metadata filters
- ⬜ 🎯 **P19. RAG evaluation** — recall@K, faithfulness, LLM-as-judge (judge = stronger model), comparing settings
- ⬜ **P20. Context engineering** — long context vs RAG, conversation summarisation, prompt caching
- ⬜ ⭐ **P21. GraphRAG** — knowledge graph + retrieval for "connect the dots" questions
- **Interview Qs:** Chunk size & overlap? Why hybrid search? What is a re-ranker? How do you evaluate RAG? Retrieval vs generation failure? Is RAG still needed with huge context windows?

## B5. Agentic AI — workflows, agents & frameworks

**Why this order:** (1) build workflows and a minimal agent **from scratch** before any framework, (2) use the **simplest** pattern that works — often a workflow, not an agent, (3) most production failures come from **context** and **reliability**, not model intelligence, so practise context engineering, evals and safety limits, (4) build one **real agent end to end** for a problem you actually have, (5) only then pick **one** framework.

**Model note:** `qwen2.5:3b` is fine for single tool calls but struggles with multi-step agents. For this section use `qwen2.5:7b` (local; close heavy apps first — it needs ~5–6 GB free RAM and runs on CPU) and/or the cloud API from P5, and compare.

**Step 1 — Workflows (predefined code paths)**
- ⬜ **AG1. Workflow patterns lab** — one mini-project per pattern: prompt chaining, routing, parallelization, orchestrator–workers, evaluator–optimizer
- ⬜ **AG2. Workflow vs agent** — same task as a fixed workflow and as an agent; compare reliability, cost, latency (log everything)

**Step 2 — Agents from scratch (the model decides the steps)**
- ⬜ **AG3. Agent loop from scratch** — ReAct-style think → act → observe; termination conditions, max steps, token budget, tool errors fed back
- ⬜ **AG4. Agent context engineering** — trimming long tool results, a scratchpad/notes file, retrieving only what the current step needs; measure the effect on success rate
- ⬜ **AG5. Agent memory** — short-term (conversation) + long-term (facts in a vector store)
- ⬜ **AG6. Agent skills** — package instructions + scripts as "skills" the agent loads only when needed (progressive disclosure); compare with stuffing everything into the system prompt

**Step 3 — Making agents reliable**
- ⬜ **AG7. Agent evals** — a set of 20 tasks; measure task success rate, tool-choice accuracy, steps and cost per task; run it after every change; ⭐ try a small slice of a public agent benchmark (e.g. GAIA)
- ⬜ **AG8. Safety & human-in-the-loop** — approval gates before irreversible actions, rate-limit handling, retries, budgets, sandboxed file/code access

**Step 4 — Real agents**
- ⬜ 🎯 **AG9. Customer-support agent** — RAG + `check_order_status`, `create_ticket`, human escalation, guardrails, evals
- ⬜ **AG10. Your own agent** — solve a real problem you have (e.g. research assistant over your notes, file organiser, daily summary); MCP tools + evals + logs

**Step 5 — Frameworks (only now)**
- ⬜ **AG11. One framework, properly** — rebuild AG3/AG9 with **LangGraph** (most common in job posts) and compare with your hand-written version; then skim the vendor agent SDKs (e.g. OpenAI Agents SDK) (and glance at the JS Vercel AI SDK, for understanding) to see what each hides
- ⬜ ⭐ **AG12. Multi-agent** — orchestrator + specialist sub-agents; measure whether it beats one agent (often it doesn't); learn what the agent-to-agent (A2A) protocol adds on top of MCP
- ⬜ **AG13. How coding agents work** — build a tiny coding agent (read/write files, run tests in a sandbox), then learn to use real ones well: spec first, small steps, review every diff

- **Interview Qs:** Agent vs workflow — when to use which? Name the 5 workflow patterns. How do you stop an agent looping forever? Why do agents fail in production (context, reliability)? How do you evaluate an agent? What needs a human approval gate? Pros/cons of frameworks? When are multiple agents worth it? MCP vs A2A? What are agent skills? How does a coding agent work?

## B6. Multimodal
- ⬜ **P22. Vision** — read receipts/screenshots with a vision model → JSON
- ⬜ **P23. Speech** — Whisper speech-to-text → LLM → text-to-speech (voice assistant)
- **Interview Qs:** How does a model take an image as input? Latency challenges of voice assistants?

## B7. Fine-tuning
- ⬜ **P24. Concepts** — full fine-tuning vs LoRA/QLoRA, dataset formats, when fine-tuning beats prompting/RAG, distillation
- ⬜ **P25. LoRA fine-tune** — small model (Qwen 0.5B–1.5B) with Unsloth on Colab for a narrow task → export GGUF → run in Ollama
- ⬜ **P26. Evaluate base vs fine-tuned** — same test set; accuracy, speed, size
- ⬜ ⭐ **P27. Preference & reasoning tuning** — try DPO on a tiny dataset; see how GRPO-style RL teaches small models to reason
- **Interview Qs:** RAG vs fine-tuning? What is LoRA and why is it cheap? How much data is needed? Catastrophic forgetting?

## B8. Production
- ⬜ **P28. Web API + streaming UI** — FastAPI, Server-Sent Events, minimal HTML chat page (the only JS you'll write: a few lines to read the stream); good AI UX (show sources, feedback buttons, graceful failure messages)
- ⬜ **P29. Reliability & cost** — retries with backoff, caching (exact + semantic), token budgets, cost per request, fallback model
- ⬜ **P30. Observability** — self-hosted Langfuse: traces (including every agent step and tool call), token usage, latency, user feedback
- ⬜ **P31. Guardrails & security** — prompt injection (direct & indirect), PII redaction, output validation, OWASP Top 10 for LLMs; red-team your own app (try to break it, fix what breaks)
- ⬜ **P32. Evals in CI** — run the eval set on every git push (GitHub Actions); fail on regression
- ⬜ **P33. Docker & deployment** — containerise, deploy to a cloud service, secrets, health checks
- ⬜ **P34. Model serving** — serve an open model with vLLM (Colab GPU); batching, throughput vs latency
- ⬜ **P35. Model selection & quantization** — eval set on 3B vs 7B, Q4 vs Q8, local vs cloud; accuracy/speed/cost table
- ⬜ **P36. AWS for AI engineers** — account safety (root MFA, budget alarm), IAM users/roles/policies (least privilege), S3 for documents, call AWS from Python with `boto3`, call an LLM through **Amazon Bedrock** and add it as a provider in your P5 `llm()` function
- ⬜ **P37. Deploy on AWS** — ship the P28 app: Docker image → ECR → a container service (ECS Fargate or the simplest current option), documents in S3, keys in Secrets Manager, logs in CloudWatch; compare your own RAG with a managed one (Bedrock Knowledge Bases); tear it all down after
- **Interview Qs:** Streaming to a browser? Reducing latency & cost? Provider outage? What do you log? Debugging a user-reported bad answer? Prompt injection defences? Self-host vs API? What is vLLM? IAM role vs user? How do you store secrets on AWS? How would you deploy and scale an LLM app on AWS? Bedrock vs calling a provider's API directly?

## B9. Software engineering basics (don't skip — scheduled in Week 1, then practised every week)
- ⬜ Git & GitHub (branches, pull requests), writing READMEs — **every project goes public on GitHub; this is your portfolio**
- ⬜ Testing with pytest (unit tests for your tools and parsers), type hints
- ⬜ `asyncio`, HTTP/REST, environment variables, basic SQL, project layout with `uv` + `pyproject.toml`
- Interviewers judge your **code quality** as much as your AI knowledge.

---

# PUTTING IT TOGETHER

## C1. AI system design
One design per week from Week 12 (on the catch-up day), so it's practised for months, not crammed. Draw the architecture, estimate tokens/cost/latency, list failure modes, explain it in 15 minutes:
- ⬜ RAG over 10 million company documents with per-user permissions
- ⬜ Customer-support chatbot for an e-commerce site (1M users)
- ⬜ Coding assistant / code search for a large codebase
- ⬜ LLM gateway: routing, caching, rate limits, cost tracking for many teams
- ⬜ Document-processing pipeline (invoices/PDFs → structured data) at scale
- ⬜ Evaluation & monitoring platform for LLM features
- ⬜ Recommendation / semantic search for a product catalogue

**Checklist:** requirements → data flow → model choice → retrieval/storage → latency & cost → scaling → evals & monitoring → safety → trade-offs.

## C2. Take-home projects 🎯
Build **2** fully (T1 and T2 are scheduled): README, one-command run, tests, evals, logging, design write-up. T3–T7 are extra practice if time allows.

| # | Project | What they check |
|---|---|---|
| T1 | Document Q&A with citations | chunking, retrieval quality, evals, hallucination control |
| T2 | Support agent with tools | tool design, RAG + actions, guardrails |
| T3 | Resume ↔ job-description matcher | embeddings, structured extraction, explainable scoring |
| T4 | Meeting-notes summariser (long transcripts) | map-reduce summarisation, JSON action items |
| T5 | Natural-language → SQL over SQLite | schema in prompt, validation, read-only safety |
| T6 | Semantic product search API | hybrid search, filters, latency |
| T7 | Ticket classifier + router | prompting vs embeddings vs fine-tune, accuracy |

## C3. Capstone (portfolio piece)
One original project that combines **RAG + tools/MCP + evals + deployment + observability**, solving a real problem you care about. Public GitHub repo, live demo, short blog post explaining design decisions.

## C4. Interview preparation
- ⬜ Answer every "Interview Qs" in this file out loud (record yourself)
- ⬜ 2-minute story for each project: problem → design → result → what you'd improve
- ⬜ Mock interviews: concepts, live coding (e.g. "build a mini RAG in 45 minutes"), one system design
- ⬜ Coding interview practice (arrays, strings, hash maps) — **2 × 30 min per week from Month 3**, not crammed at the end

---

## Must-know concepts (quick answers)

| Question | Short answer |
|---|---|
| What is an LLM? | A transformer trained to predict the next token on huge text data, then tuned to follow instructions. |
| Token? | A piece of text (~¾ word). Cost, speed and limits are measured in tokens. |
| Attention? | Lets each token weigh all other tokens to decide what's relevant to its meaning. |
| Context window? | Max tokens the model can process (input + output) in one call. |
| Temperature? | Sampling randomness. 0 = most likely tokens, higher = more varied. |
| Base vs instruct model? | Base only continues text; instruct is post-trained (SFT + RLHF/DPO) to follow instructions. |
| Hallucination? | Confident false output. Reduce with RAG, "say I don't know", grounding checks, evals. |
| Embedding? | A vector representing meaning; similar texts → nearby vectors. |
| RAG? | Retrieve relevant docs, put them in the prompt, generate a grounded answer. |
| RAG vs fine-tuning? | RAG adds knowledge (easy to update). Fine-tuning changes behaviour/format/style. |
| LoRA? | Train a small set of added weights instead of the whole model → cheap and fast. |
| Quantization? | Fewer bits per weight (Q4/Q8) → smaller, faster, slightly less accurate. |
| Tool calling? | Model outputs a structured request; **your code** runs it and returns the result. |
| MCP? | Standard protocol for AI clients to discover and call tools from any server. |
| Agent vs workflow? | Workflow: fixed steps you designed. Agent: the LLM decides the steps in a loop. |
| Prompt injection? | Input (from users or documents) that tries to override your instructions. |
| Evaluating an LLM app? | Fixed test set + metrics (retrieval recall, LLM-as-judge, exact match) on every change. |
| Precision vs recall? | Precision: of what you flagged, how much was right. Recall: of what existed, how much you found. |
| Backpropagation? | Using the chain rule to compute how each weight affects the loss, then nudging weights to reduce it. |
| KV cache? | Storing attention keys/values of earlier tokens so each new token doesn't recompute them. |

---

# 6-MONTH SCHEDULE

**Pace:** ~3 hours/day, 6 days/week (~18 h/week, ~470 h total). Start: Week 1 = 16 Dec 2026.
**Each week:** ~2/3 Track B (build) · ~1/3 Track A (foundations) · 1 day = catch-up + journal + quiz.
**Rule:** the schedule is a guide. If a topic hasn't clicked, take an extra week — understanding beats the calendar. Use Week 26 as buffer.

### Month 1 — Basics & MCP (Weeks 1–4)
| Week | Track B (build) | Track A (foundations) |
|---|---|---|
| 1 | Setup: personal GitHub repo, save 10 job posts · **P1** CLI chatbot · **P2** parameters | A1 Python refresh + NumPy (cosine similarity) |
| 2 | **P3** structured extractor · **EH** eval harness | A1 Pandas + Matplotlib · A2 linear algebra (NumPy + interactive visuals) |
| 3 | **P4** prompt engineering lab (scored with EH) · **P5** cloud API + provider switch | A2 calculus: gradient-descent line fit |
| 4 | **P7** simple MCP · **P8** MCP tool loop + logging | A2 probability: softmax & sampling |

✅ **Checkpoint 1:** Without looking, build a chatbot that returns validated JSON and a model-driven MCP tool call; explain tokens, context window, temperature, dot product.

### Month 2 — MCP, data & RAG · Classic ML (Weeks 5–8)
| Week | Track B | Track A |
|---|---|---|
| 5 | **P9** useful MCP server · **P10** MCP over HTTP | A3 ML concepts: regression, train/test split, overfitting (scikit-learn) |
| 6 | **P12** document parsing · **P14** simple RAG · **P15** embeddings explorer | A3 🎯 ticket classifier: TF-IDF vs embeddings |
| 7 | 🎯 **P17** chat with your PDFs | A3 metrics (precision/recall/F1) · k-means clustering |
| 8 | **P13** synthetic test sets · **P6** reasoning models · **P11** tool design lab | **P36** AWS basics + Bedrock, then put P17 live (simplest current AWS option) · catch-up |

✅ **Checkpoint 2:** Without looking, build a PDF Q&A with citations; explain precision vs recall and overfitting.

### Month 3 — Advanced RAG · Deep learning (Weeks 9–12)
| Week | Track B | Track A |
|---|---|---|
| 9 | **P16** vector search internals · **P18** hybrid search + re-ranker | A4 build micrograd (tiny autograd engine) |
| 10 | 🎯 **P19** RAG evaluation | A4 bigram character model · PyTorch basics |
| 11 | **P20** context engineering | A4 MNIST MLP in PyTorch on Colab |
| 12 | 🎯 **Take-home T1** — Document Q&A with citations + evals (README, tests, GitHub) | Catch-up · start weekly system design (C1) |

✅ **Checkpoint 3:** Show recall@K numbers for your RAG; explain backpropagation and gradient descent.

### Month 4 — Agents · Transformers (Weeks 13–16)
| Week | Track B | Track A |
|---|---|---|
| 13 | **AG1** workflow patterns lab · **AG2** workflow vs agent | A5 build a BPE tokenizer |
| 14 | **AG3** agent loop from scratch · **AG4** agent context engineering · **AG5** memory | A5 build GPT (part 1): embeddings + attention |
| 15 | **AG6** agent skills · **AG7** agent evals | A5 build GPT (part 2): train it · next-token explorer |
| 16 | **AG8** safety & human-in-the-loop · 🎯 **AG9** customer-support agent | Catch-up · re-check job posts vs your skills |

✅ **Checkpoint 4:** Without looking, build a ReAct agent with 3 tools in under an hour; explain attention and the transformer in 2 minutes.

### Month 5 — Real agents, fine-tuning & production · Modern LLMs (Weeks 17–21)
| Week | Track B | Track A |
|---|---|---|
| 17 | **AG10** your own agent · **AG11** LangGraph | A6 how LLMs are trained: pre-training, SFT, RLHF/DPO |
| 18 | **P24–P26** LoRA fine-tune on Colab → Ollama → evaluate | A6 Hugging Face `transformers` in Colab |
| 19 | **P28** web API + streaming UI · **P29** reliability & cost · **P30** observability | A6 quantization, open models, reasoning models |
| 20 | **P31** guardrails · **P32** evals in CI · **P33** Docker + deploy | Catch-up |
| 21 | **P37** deploy on AWS · **P35** model selection · **P22** vision · **P23** speech · **P34** vLLM | Revision of all Track A |

✅ **Checkpoint 5:** A deployed app with streaming, tracing and CI evals; explain RAG vs fine-tuning and LoRA.

### Month 6 — Job-ready (Weeks 22–26)
| Week | Focus |
|---|---|
| 22 | 🎯 **Take-home T2** support agent (polish AG9) · **AG13** how coding agents work · finish remaining system designs |
| 23–24 | **C3 Capstone** — RAG + tools/MCP + evals + deployment on AWS + observability; public repo + demo + blog post (pick the idea in Month 4) |
| 25 | **C4** Interview prep: all "Interview Qs" out loud · 2-minute project stories |
| 26 | Mock interviews (concepts, live coding "mini RAG in 45 min", system design) — include **at least one with a real person** · **buffer** |

✅ **Final checkpoint:** 8+ projects on GitHub, 2 polished take-homes, 1 deployed capstone, and you can answer every question in this file without notes.

**Job search:** start sharing short posts about your projects from Month 4; start applying in Month 5 — don't wait for Week 26.

### If you only have ~2 hours/day
Skip: all ⭐ items, P6, P11, P13, P16, P23, P34, AG5, and ⭐ JS side-by-sides. Do 1 take-home + capstone. Everything else stays.

---

## Progress
- [x] P1 CLI chatbot (quiz 5/5)
- [x] P2 parameters playground (quiz 4/4)
- [x] A1 Python refresh + NumPy (quiz 3/3)
- [x] P3 structured extractor (quiz 4/4)
- [x] EH eval harness (quiz 4/4, extractor 1/10 → 10/10)
- [x] A1 Pandas + Matplotlib (quiz 3/3)
- [x] Plan change: AI-only focus; "Design it" step added to the loop; P36 AWS moved to Week 8
- [x] A2 linear algebra with pictures (quiz 3/3) — Week 2 done
- [ ] **Next up (Week 3):** P4 prompt engineering lab (scored with EH) · P5 cloud API + provider switch · A2 calculus
