# Architecture

Rick-Wiki Engine answers questions about an Obsidian vault. It finds the right notes with
hybrid search ranked by note metadata, then hands the full notes to an LLM that writes the
answer with citations.

Core principle: **the engine decides what the LLM reads; the LLM never searches.**
Ranking lives in code and config we own and can measure. Reading and writing the answer is
the LLM's job.

Keep this file in sync with the code: a change that alters a box or an arrow below updates
this diagram in the same commit.

## Overview

```mermaid
flowchart TB
    vault["Obsidian vault<br/>(markdown + frontmatter)"]
    sync["Sync step<br/>(not part of the engine)"]
    source["Source<br/>local: folder · cloud: Cloud Storage bucket"]

    subgraph engine["Engine (our code)"]
        direction TB
        idx["Index pipeline<br/>parse · chunk by heading · embed · store"]
        qry["Query pipeline<br/>embed query · keyword + vector search<br/>rank fusion · policies · load full notes"]
        ans["Answer<br/>LLM call with notes + citations"]
        qry --> ans
    end

    db[("Index store<br/>local: SQLite FTS5 + vectors<br/>cloud: Postgres + pgvector")]
    cfg["config/policies.yaml<br/>filters · boosts · dampening"]
    evalset["eval/questions.yaml<br/>questions + expected notes"]
    emb["Embedding model"]
    llm["Answer LLM<br/>Gemini or Claude (config)"]

    subgraph ifaces["Interfaces (thin layers)"]
        cli["CLI"]
        mcp["MCP server"]
        api["HTTP API"]
    end
    ui["Web UI<br/>phone + desktop"]

    vault --> sync --> source
    source -- "file changed" --> idx
    idx --> emb
    idx --> db
    qry --> db
    qry --> emb
    qry -- "full notes" --> source
    cfg --> qry
    ans --> llm
    cli --> qry
    mcp --> qry
    api --> qry
    ui --> api
    evalset -. "scores" .-> qry
```

## Components

| Component | Job | Local | Cloud (later) |
|---|---|---|---|
| Source | Where notes are read from | Vault folder | Private Cloud Storage bucket, `europe-west3` |
| Index pipeline | Parse frontmatter and body, chunk body by heading, embed chunks, write to the store | CLI command | Cloud Run, triggered by bucket events |
| Index store | Chunk text for keyword search, vectors, frontmatter as filter columns | SQLite (FTS5 + vectors) | Cloud SQL Postgres (full-text + pgvector) |
| Query pipeline | Keyword and vector search, reciprocal rank fusion, filters, boosts and dampening, load full notes | Python | Cloud Run |
| Policies | Filters, boosts, dampening as data, not code | `config/policies.yaml` | Same file, per environment |
| Answer | Send question + full notes to the LLM, return answer with citations | Gemini or Claude API | Vertex AI |
| Interfaces | CLI, MCP server, HTTP API over the same engine | All three | HTTP API + MCP |
| Web UI | Ask questions, read answers and cited notes | Local dev server | Cloud Run, behind auth |
| Eval | Questions with expected notes; scores the whole pipeline | `eval/run.py` | Same, against the cloud deployment |

Only two things are pluggable, because both have a real second implementation:
**Source** (folder or bucket) and **IndexStore** (SQLite or Postgres). See `src/rickwiki/model.py`.

## Query flow

```mermaid
sequenceDiagram
    participant U as Web UI / CLI / MCP
    participant E as Engine
    participant S as Index store
    participant M as Embedding model
    participant N as Source (notes)
    participant L as Answer LLM

    U->>E: question
    E->>M: embed question
    E->>S: keyword search (with filters)
    E->>S: vector search (with filters)
    E->>E: reciprocal rank fusion
    E->>E: policies: boost, dampen, follow supersedes
    E->>N: load top full notes
    E->>L: question + full notes
    L-->>E: answer with citations
    E-->>U: answer + links to notes
```

## Index flow

1. A note changes in the vault. Locally the engine reads the folder; in the cloud a sync
   step uploads it to the bucket, and the bucket emits an event.
2. The engine parses the note: frontmatter fields on one side, body on the other.
3. The body is split into chunks at headings.
4. Each chunk is embedded.
5. Chunks, vectors and frontmatter fields are written to the index store.
   Deleted notes are removed.

## Open questions

- Which embedding model? It is the one choice that is expensive to change later
  (see decision 0006).
- What is the web UI's role: search results, chat answers with citations, or both?
- Which policies (filters, boosts, dampening) do we start with?
- Multi-tenant readiness: worth a `tenant_id` from day one, or not until needed?
