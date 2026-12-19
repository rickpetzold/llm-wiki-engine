---
type: decision
kind: ADR
title: "Hybrid retrieval with metadata-aware ranking"
owner: rick
created_by: rick
created_at: 2026-12-04
status: active
visibility: private
scope: rick-wiki-engine
supersedes:
decided_by_on: rick, 2026-12-04
---

# 0001: Hybrid retrieval with metadata-aware ranking

## Context
Plain vector RAG (fixed-size chunks, cosine similarity, top-k) misses exact terms, cuts
context arbitrarily and cannot tell a current note from an outdated one.

## Decision
- Split each note into frontmatter and body. Chunk the body by heading, not by token count.
- Index every chunk twice: keyword (BM25-style) and vector.
- Store frontmatter fields as filterable columns.
- At query time run both searches, merge with reciprocal rank fusion, then apply
  filters, boosts and dampening from note metadata.
- Hand the LLM the full notes, not chunks.

## Consequences
Ranking is our code and config, so it can be measured and tuned (see 0005).
Freshness and authority come from metadata written at input time, not from LLM guessing.
