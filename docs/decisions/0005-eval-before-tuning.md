---
type: decision
kind: ADR
title: "Eval set before tuning"
owner: rick
created_by: rick
created_at: 2026-12-04
status: active
visibility: private
scope: rick-wiki-engine
supersedes:
decided_by_on: rick, 2026-12-04
---

# 0005: Eval set before tuning

## Decision
Before any ranking change, there is an eval set: 20 to 30 real questions about the vault,
each with the note(s) that should answer it. `eval/run.py` scores the pipeline
(is an expected note in the top 3? in the top 5?).

## Consequences
Every policy change, model swap or backend change is judged by the score, not by feel.
The first, simplest working version is the baseline.
