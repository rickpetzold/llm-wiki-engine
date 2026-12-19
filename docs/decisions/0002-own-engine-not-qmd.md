---
type: decision
kind: ADR
title: "Build our own engine instead of qmd"
owner: rick
created_by: rick
created_at: 2026-12-04
status: active
visibility: private
scope: rick-wiki-engine
supersedes:
decided_by_on: rick, 2026-12-04
---

# 0002: Build our own engine instead of qmd

## Context
qmd does hybrid search, MCP and a reranker, but: chunks by ~900 tokens with overlap,
filters only on a namespaced `qmd.metadata` block, has no tunable ranking policies, and
runs all models as local GGUF files (~2 GB), which is awkward on Cloud Run.

## Decision
Build our own engine. Borrow ideas from qmd (query expansion, reranker, score blending)
where the eval shows they help.

## Consequences
More code to write, but the policy layer, which is the point of the project, is ours.
