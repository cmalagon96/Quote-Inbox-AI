# Aviation Quote Inbox

Reads supplier quotes and customer requests from a Microsoft Outlook mail folder, turns
quotes into checked records, finds the cheapest eligible offer for a request, and writes
a reply as a draft for a person to approve. It never sends mail.

This is a learning project built in stages. Each stage practises a skill that AI
engineering jobs ask for.

**Status:** stage 0 of 14 is done (project setup). No mail is read yet.

## Documents

- [`docs/PROJECT_BRIEF.md`](docs/PROJECT_BRIEF.md): what the system does and the rules
  it must keep.
- [`docs/ROADMAP.md`](docs/ROADMAP.md): the stages, each with a goal, what to hand in
  and how to tell it is done.
- [`docs/SKILLS_MAP.md`](docs/SKILLS_MAP.md): each job skill and the stage that proves
  it.
- [`learning/PROGRESS.md`](learning/PROGRESS.md): which stages are done.

## Layout

| Path | What it holds |
|---|---|
| `quote_inbox/` | New code for this project, one subpackage per layer: `interface`, `rules`, `data`, `mail`, `model` |
| `quote_assistant/` | Tested starting code copied from an earlier project: matching rules, the `Quote` schema, extraction checks, SQLite schema, a small HTTP API |
| `tests/` | Unit tests and the contract tests T01 to T10 |
| `evals/` | 22 fictional supplier emails, expected results and the eval runner |
| `data/` | Sample quotes and the expected results the contract tests use |
| `var/` | Real mail, the local database and sign-in tokens. Git ignores it |

## Setup

Requires Python 3.12 and [`uv`](https://docs.astral.sh/uv/). A local
[Ollama](https://ollama.com/) server is needed to run a model.

```bash
uv venv --python 3.12
uv pip install -r requirements.txt
cp .env.example .env.linux    # .env.mac on macOS
```

## Run

The copied HTTP API, on sample data:

```bash
.venv/bin/uvicorn quote_assistant.api:app --reload
```

The eval runner, against the local model:

```bash
.venv/bin/python -m evals.run_eval --help
```

## Test

```bash
.venv/bin/pytest
.venv/bin/ruff check .
```

The tests need no network and no model.

## Settings

Set these in `.env.linux` or `.env.mac`. Neither file is committed.

| Variable | Purpose |
|---|---|
| `MODEL_HOST` | Address of the local model server |
| `MODEL` | Model name, for example `qwen3.6:35b` |
| `ANTHROPIC_API_KEY` | Optional. A hosted model for the fictional eval emails only |
| `GRAPH_TENANT_ID`, `GRAPH_CLIENT_ID` | Microsoft sign-in, from stage 1 |
| `GRAPH_MAIL_FOLDER` | The one mail folder the application reads, from stage 1 |

## Privacy

This repository is public. Real mail is processed by local models only and is never
committed. Every email, supplier and customer in the tests and evals is fictional.

## Credits

The design starts from Dave Ebbelaar's course "AI Engineering Full Course - Build and
Deploy a Real AI App" and takes four topics from neonlearn's "AI Engineering Full
Course". No code from either course is used.
