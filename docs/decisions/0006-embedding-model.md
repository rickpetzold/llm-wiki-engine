---
type: decision
kind: ADR
title: "Embedding model"
owner: rick
created_by: rick
created_at: 2026-12-04
status: draft
visibility: private
scope: rick-wiki-engine
supersedes:
decided_by_on: rick, 2026-12-04
---

# 0006: Embedding model (open)

## Context
Changing the embedding model later means re-embedding every chunk. It is the most
lock-in-heavy choice in the system. Notes are in German and English.

## Options
- Vertex AI embeddings: managed, no hosting, a GCP skill.
- Small open multilingual model inside the engine container: no external dependency,
  nobody can deprecate it.

## Until decided
Store the model name with every vector, so a switch is a clean re-index.
