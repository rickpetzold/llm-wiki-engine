---
type: decision
kind: ADR
title: "Vault syncs to a private Cloud Storage bucket in Frankfurt"
owner: rick
created_by: rick
created_at: 2026-12-04
status: active
visibility: private
scope: rick-wiki-engine
supersedes:
decided_by_on: rick, 2026-12-04
---

# 0003: Vault syncs to a private Cloud Storage bucket in Frankfurt

## Context
The cloud engine cannot reach the vault on a laptop. A git host would add another party
holding the notes.

## Decision
- Private details are stripped from the vault before it syncs anywhere.
- Git stays local for history only.
- Vault files sync to a private Cloud Storage bucket in `europe-west3` (Frankfurt).
- Bucket events trigger re-indexing.

## Consequences
One provider and one permission model (IAM) for all data. Learning goals covered:
Cloud Storage, IAM, event triggers. Note: Cloud Run GPUs are not offered in Frankfurt,
so a self-hosted LLM would run in another EU region (see 0004).
