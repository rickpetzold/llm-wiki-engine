# Rick-Wiki Engine

Ask questions about my Obsidian vault from phone or desktop. The engine finds the right
notes with hybrid search ranked by note metadata, then an LLM answers from the full notes,
with citations.

Personal goal: learn Google Cloud properly by building and deploying this.

- Architecture: [docs/architecture.md](docs/architecture.md)
- Metadata schema: [docs/schema.md](docs/schema.md)
- Decisions: [docs/decisions/](docs/decisions/)

## Plan

Each phase ends with something measurable. Everything works locally before anything goes
to the cloud.

| Phase | What | Done when |
|---|---|---|
| 0 | Repo, architecture doc, decision records, interfaces | This repo exists ✓ |
| 1 | Eval set: 20–30 real questions with expected notes | `eval/questions.yaml` is filled |
| 2 | Engine core, local: parse, chunk, index (SQLite), search, fusion, policies, answer; CLI | First version scored; that score is the baseline |
| 3 | Tune: policies, embeddings, maybe reranker | Score beats the baseline |
| 4 | Interfaces: MCP server, HTTP API, web UI | I can ask my vault from my phone at home |
| 5 | Google Cloud: bucket + sync, Cloud SQL, Cloud Run, triggers, IAM, auth, Cloud Build | Eval scores the same in the cloud as locally |
| 6 | Experiments: self-hosted open model vs API models | Compared on the eval set |

## Working rules

- A change to a component updates `docs/architecture.md` in the same commit.
- An architectural choice gets a decision record in `docs/decisions/`, using the same
  schema as the vault (`type: decision`, `status`, `supersedes`).
- Ranking changes are judged by the eval score, not by feel.

## Development

```bash
uv sync
uv run pytest
```
