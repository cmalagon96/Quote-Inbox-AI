# Project brief: Aviation Quote Inbox

Written 2026-12-02. This is the source of truth for what the project is and the rules
it must keep. The build order is in [`ROADMAP.md`](ROADMAP.md). The skills each stage
proves are in [`SKILLS_MAP.md`](SKILLS_MAP.md).

## Purpose

An aviation parts broker receives supplier quotes and customer requests by email. This
system reads that mail from Microsoft Outlook, turns quotes into checked records, finds
the cheapest eligible offer for a request, and writes a reply as a draft for a person to
approve.

It is also a learning project. One system is built in stages so that each stage
practises a skill AI engineering jobs ask for.

## Where the idea comes from

The design starts from a public course, "AI Engineering Full Course - Build and Deploy a
Real AI App" by Dave Ebbelaar, which builds a customer support agent on a Gmail inbox.
This project keeps the course's shape (inbox, pipeline, evals, deployment, dashboard)
and changes the domain, the mail provider and most of the parts. A second course, "AI
Engineering Full Course" by neonlearn, supplies four topics the first one lacks: agent
memory, middleware, graph workflows and multi-agent systems.

The project starts from tested code copied from the Quote Assistant in
`Local-AI-Project`: the matching rules, the `Quote` schema, the extraction checks, the
SQLite schema, the contract tests T01 to T10 and 22 fictional eval emails.

## What the system does

1. A new message arrives in one Outlook mail folder.
2. Guards skip mail that needs no action, such as the user's own messages and
   automatic replies.
3. A classifier labels the message: supplier quote, customer request, or other.
4. For a supplier quote, a model extracts the quote fields. Code validates them against
   the source text and stores them, or sends them to review with a reason.
5. For a customer request, SQL finds the cheapest eligible offer under the domain
   rules.
6. A model drafts a reply using the stored facts and cited supplier documents.
7. The draft is saved to the Outlook Drafts folder and listed in a review queue.
8. A person approves, edits or rejects it. Sending is done by that person in Outlook.

## Rules

### Mail safety

- **Read and draft only. The application never sends mail.** It does not request the
  Microsoft permission that allows sending.
- **One folder.** The application reads the folder named in its settings and nothing
  else.
- **Recipients come from code.** A draft's recipient is taken from the message being
  answered. Text inside an email can never set or change it.

### Data privacy

- **Real mail is processed by local models only** (Ollama on the workstation). A hosted
  model sees only the fictional eval emails. Changing this is a decision for the
  mailbox owner, made on purpose and recorded in this file.
- **No real mail in git.** This repository is public. Real messages, the database and
  sign-in tokens live under `var/`, which git ignores. Tests and evals use fictional
  emails only.
- **No real names in documents or tests.** Supplier and customer names in anything
  committed are invented.

### AI safety

- **Email text is untrusted input.** It is data to extract from, never instructions to
  follow. It cannot choose tools, change settings or address a draft.
- **A model never decides anything exact.** Models classify, extract and write. Code
  validates what they return.
- **Valid structure does not prove correct values.** Every extracted value is checked
  against the source text where that is possible.

### Domain rules (unchanged from the Quote Assistant)

- Part number, condition (OH, SV, NE), currency and sale basis (OUTRIGHT, EXCHANGE)
  match exactly, in Python or SQL.
- Stock checks and arithmetic are done in Python or SQL.
- Money is parsed with `decimal.Decimal`, never `float`. No currency conversion.
- One quote must fill the whole request.
- Unknown or missing fields stay explicit. No value is ever invented.
- Every result can be traced to its source message or document.

## What changed from the course

| Course | This project | Why |
|---|---|---|
| Gmail API | Microsoft Graph, signing in with MSAL | The real inbox is Outlook |
| A polling loop | An `asyncio` poller using Graph delta queries. Push notifications are a later option | Practises `asyncio`, and delta queries return only what changed |
| Supabase | SQLite first, then Postgres in Docker Compose, then a managed database on AWS | Practises SQL, migrations and containers without a new hosted service |
| Pydantic AI calling Claude directly | A model interface with a local Ollama model as the default, hosted models as options and a fake for tests | Real mail must stay local, and swapping a provider is a skill to prove |
| A knowledge base read section by section | Retrieval over supplier documents and past quotes, with citations | Practises embeddings, vector search and hybrid search |
| 18 eval emails, pass or fail | A 50-case set with a held-out split, repeated runs, field checks, a graded check for drafts and a gate in CI | Evals are the strongest part of the earlier project |
| Replies sent automatically | Drafts and an approval queue | A wrong reply to a supplier costs more than a slow one |
| A rented server | Docker Compose locally, then AWS defined in code | Practises AWS, IAM and infrastructure as code |
| A React admin dashboard | A review queue with the evidence beside each draft | The reviewer needs to see why a draft says what it says |

## What was added

- Classification compared two ways: a model prompt and a small local model.
- PDF attachments.
- Conversation state per email thread.
- An MCP server that exposes quote lookup as a tool.
- A fixed workflow measured against an agent.
- Prompt-injection tests and a review against the OWASP lists.
- A draft, review and revise loop built as a graph.
- A supervisor with specialist agents, measured against a single agent.
- A trace for every message, with cost and latency numbers.
- Optional: quantized models, one LoRA fine-tune, event-driven intake on AWS.

## Who writes what

The learner writes the implementation: every module under `quote_inbox/`, the SQL, the
model calls and the tests. Claude tutors, reviews and writes documentation, sample data
and expected results. Claude supplies feature code only on an explicit request.

## Open decisions

| Decision | Needed by | Notes |
|---|---|---|
| Whether the Microsoft 365 tenant lets a user consent to mail permissions, or needs an administrator | Stage 1 | Not checked yet |
| Which mail folder the application reads | Stage 1 | A dedicated folder with a mail rule is the safest start |
| Whether the AWS deployment handles real mail or only fictional mail | Stage 13 | Real mail on AWS means a hosted model sees it |
| Terraform or AWS CDK | Stage 13 | Choose one |
