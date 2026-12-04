# Progress

Status of each stage in `docs/ROADMAP.md`. Mark a stage done only with evidence.

Legend: `[x]` done · `[~]` in progress · `[ ]` not started

**Current stage:** 1 — Sign in and read mail (in progress).

Earlier lessons (business rules, first model calls, SQLite, extraction, model
comparison, the HTTP API) are recorded in `Local-AI-Project/learning/PROGRESS.md`.

- [x] 0 Project setup — 2026-12-02: repository, `uv` environment on Python 3.12, pinned
  packages, copied Quote Assistant code; 54 tests pass, `ruff check` passes (set up by
  Claude on request). Open: copied files do not pass `ruff format --check`.
- [~] 1 Sign in and read mail — 2026-12-04: `Message` type, `MailClient` protocol and
  `FakeMailClient` written, with 3 tests passing (57 total). Found by test that the
  fake shared its list with callers; fixed by copying in and out. Decided: shared
  mailbox, delegated `Mail.Read.Shared`, replies only for marketplace RFQs.
- [ ] 2 Async poller
- [ ] 3 Guards and classifier
- [ ] 4 Extraction pipeline and PDFs
- [ ] 5 Postgres and Docker Compose
- [ ] 6 Retrieval with evidence
- [ ] 7 Reply drafting with tools
- [ ] 8 MCP server and security
- [ ] 9 Graph workflow, middleware and multi-agent
- [ ] 10 Evals and the CI gate
- [ ] 11 Tracing and cost control
- [ ] 12 Review queue
- [ ] 13 AWS deployment
- [ ] 14 Optional extensions
