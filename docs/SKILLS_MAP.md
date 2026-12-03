# Skills map

Every skill from the job-skills list, with the stage that proves it. The list and its
sources are in `Local-AI-Project/docs/AI_CAREER_RESEARCH.md`. Stages are described in
[`ROADMAP.md`](ROADMAP.md).

"Earlier" means the skill was already practised in `Local-AI-Project` and carries over
in the copied code.

## Software engineering base

| Skill | Stage |
|---|---|
| Python type hints, `pytest`, pinned dependencies | 0, then every stage |
| `asyncio` | 2 |
| HTTP APIs, FastAPI | Earlier; 12 |
| Calling model providers, timeouts, retries, rate limits | Earlier; 1, 2 |
| OAuth sign-in and token handling | 1 |
| SQL: joins, indexes, parameterized queries | Earlier; 5 |
| NumPy | 6 |
| Pandas | 10 |
| Git branches and pull requests | Every stage |
| Docker | 5 |
| CI with GitHub Actions | 10 |

## LLM application engineering

| Skill | Stage |
|---|---|
| Prompting and context engineering | Earlier; 3, 7, 9 |
| Structured outputs validated with Pydantic | Earlier; 3, 4, 7 |
| Local versus hosted models | Earlier; 3, 13 |
| Classification | 3 |
| Token counting and cost estimates | 3, 11 |
| Evals: held-out split, field checks, repeated runs | Earlier; 4, 10 |
| Evals: model-graded checks, regression gate | 10 |
| Embeddings and semantic search | 6 |
| RAG: chunking, vector database, hybrid search, citations | 6 |
| Telling a retrieval failure from a generation failure | 6 |
| Native tool calling | 7 |
| Bounded agent loops | 7 |
| MCP | 8 |
| Fixed workflow versus agent | 8 |
| Agent memory per conversation | 5, 9 |
| Middleware, conversation summarization | 9 |
| Graph workflows (LangGraph) | 9 |
| Multi-agent supervisor | 9 |
| A second agent framework (Pydantic AI) | 9 |
| Fine-tuning judgment, one LoRA run | 14 |

## Production and operations

| Skill | Stage |
|---|---|
| A trace per request | 11 |
| Token budgets, prompt caching, model routing | 11 |
| p95 latency, cost per successful result | 11 |
| Prompt injection | 8 |
| Least-privilege tool access | 1, 7, 8 |
| Guardrails on input and output | 3, 7, 8 |
| OWASP Top 10 for LLM and for agentic applications | 8 |
| Human review of uncertain output | 4, 7, 12 |
| Idempotency and retries | 2 |
| Ollama | Earlier; every stage |
| llama.cpp, vLLM, quantization, GGUF | 14 |

## Cloud (AWS)

| Skill | Stage |
|---|---|
| IAM, ECS Fargate, S3, CloudWatch, Budgets | 13 |
| Bedrock models | 13 |
| Secrets Manager | 13 |
| Infrastructure as code (Terraform or CDK) | 13 |
| Bedrock Guardrails, Knowledge Bases | 13, as a comparison with stages 6 and 8 |
| Bedrock AgentCore | 14 |
| Lambda, API Gateway, Step Functions, queues | 14 |
| S3 Vectors or OpenSearch | 14, as a comparison with Qdrant |

## Getting hired

| Item | Stage |
|---|---|
| A README written like a product spec | 0, updated at 10 and 13 |
| An eval report with named metrics | 10 |
| A live URL or recorded demo | 12 (recorded), 13 (live) |
| Cost and latency numbers | 11 |
| System design practice for RAG, evals and agents | 6, 8, 9, 10: the "questions" in each stage are interview questions |

## Not covered by this project

- Microsoft Azure AI services. The project uses Microsoft Graph for mail, which is not
  the same as Azure's AI services.
- Kubernetes. Know what it does; practise it only for MLOps roles.
- Training a model from scratch, and TensorFlow.

## Where the two courses help

Watch a chapter for the idea, then close it and build your own version from the stage
brief. The courses use different tools from this project in most places.

**Dave Ebbelaar, "AI Engineering Full Course - Build and Deploy a Real AI App"**
(3 h 10 min, with a free written handbook)

| Chapter | Time | Stage here | What differs |
|---|---|---|---|
| Project setup | 0:06:57 | 0 | Already done here |
| Gmail API access | 0:20:37 | 1 | Microsoft Graph and MSAL in place of Gmail |
| Gmail client | 0:36:23 | 1 | Same idea, different API |
| The poller | 0:45:27 | 2 | Async with delta queries |
| Database | 0:53:48 | 5 | Postgres in Docker in place of Supabase |
| First reply | 1:10:36 | 7 | A draft, never a sent reply |
| Knowledge base | 1:18:14 | 6 | Retrieval with embeddings and citations |
| AI pipeline | 1:23:21 | 3, 4, 7 | Local model by default; rules in code as in the course |
| Evals | 1:55:31 | 10 | Larger set, held-out split, CI gate |
| Server setup, Deploy with Docker | 2:08:41 | 5, 13 | Compose locally, then AWS in code |
| Admin dashboard | 2:44:54 | 12 | A review queue with evidence |

**neonlearn, "AI Engineering Full Course"** (8 h 31 min)

| Project | Time | Stage here | Note |
|---|---|---|---|
| 1. Chatbot: tokens, cost, context window, summarization | 0:13:35 | 3, 9, 11 | Token counting and summarization are the new parts |
| 2. Classifier: prompt and zero-shot local model | 2:55:53 | 3 | Both methods are compared in stage 3 |
| 3. Embeddings and semantic search | 3:32:48 | 6 | |
| 4. RAG with a vector store and citations | 3:58:35 | 6 | Qdrant here, Chroma there |
| 5. Agent with tools | 5:26:02 | 7 | |
| 6. Structured output | 6:39:55 | Earlier | Already practised |
| 7. Memory with checkpointers and Postgres | 6:55:55 | 5, 9 | New |
| 8. Middleware | 7:22:32 | 9 | New |
| 9. LangGraph write, review, revise loop | 7:35:03 | 9 | New |
| 10. Multi-agent supervisor | 8:16:00 | 9 | New |
