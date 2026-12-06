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
  - 2026-12-06: `messages` table (`quote_inbox/data/schema.sql`), `create_db` and
    `save_message` written by the learner; Claude added the return value to
    `save_message` on request. `fetch_messages` (`quote_inbox/interface/fetch.py`),
    `tests/test_data.py` and `tests/test_fetch.py` written by Claude on request.
    69 tests pass. `msal` 1.39.0 pinned and installed, `var/` created, app
    registration and `.env.mac` filled in. Not yet committed.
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

## Next session

Written 2026-12-06. Replace this section each time; the dated entries above are the
history.

**Pick up at:** the first sign-in. Create `quote_inbox/mail/auth.py`: load the client
id and tenant id from the environment, create an MSAL `PublicClientApplication`, run
the device-code flow for the scope `Mail.Read.Shared`, and print only whether a token
came back. Run it with `.venv/bin/python -m quote_inbox.mail.auth`. At the consent
screen, accept for yourself and leave "Consent on behalf of your organization"
unticked.

**Then, in order:**

1. Keep the token between runs with MSAL's `SerializableTokenCache`, saved under `var/`.
2. The real Graph client in `quote_inbox/mail/`, behind `MailClient`. It turns Graph's
   JSON into `Message` objects and looks up the folder id from the folder name.
3. A command-line entry point that calls `fetch_messages` with the real client and a
   database under `var/`.
4. Run it on the real folder. The output stays out of git.
5. A short note in `docs/` on the permission requested and why.
6. Commit the work on `stage-1-read-mail` (several files are uncommitted).

**Check before the first sign-in:**

- The app registration shows delegated `Mail.Read.Shared` and no application
  permission, and "Allow public client flows" is Yes. The learner reported these
  done; the first sign-in is the proof.
- The signed-in account has Full Access on the shared mailbox in Exchange.
- The old `.env` file can be deleted; settings are read from `.env.mac`.

**Roadmap questions for Stage 1 still to answer:**

- Where does the token live, how long does it last, and what happens when it expires?
- Which permission does this stage need, and which stage adds the next one?

**Ideas to revisit, because they caused trouble the first time:**

- A name is not a copy: `b = a` gives one list two names (the fake-client bug).
- What a protocol is: `MailClient` has no working code; any class with the same
  methods fits it.
- Data stored on `self` in `__init__` is how one method passes data to another.
- A test that passes is not proof: check that it can fail, and that it compares
  contents, not only counts.
- An error on one item stops a loop; earlier items already committed stay saved.
- `fetch.py` and its tests were written by Claude. The learner should be able to
  explain them before Stage 1 is marked done.

**Open, not blocking:** the company name in the system prompt at
`quote_assistant/model.py:31` is in a public commit. Decide whether to change it.
