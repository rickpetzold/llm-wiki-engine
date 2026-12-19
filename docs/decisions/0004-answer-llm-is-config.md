---
type: decision
kind: ADR
title: "Answer LLM is configuration"
owner: rick
created_by: rick
created_at: 2026-12-04
status: active
visibility: private
scope: rick-wiki-engine
supersedes:
decided_by_on: rick, 2026-12-04
---

# 0004: Answer LLM is configuration

## Decision
The answer LLM is a config value: Gemini or Claude, both via Vertex AI in the cloud.
A self-hosted open model (e.g. Qwen on Cloud Run GPU) is an experiment, not the default.

## Why not self-host by default
- Little privacy gain: Vertex AI runs inside the same GCP project.
- An L4 GPU (24 GB) limits model size, and full notes mean long context.
- Scale-to-zero means cold starts; always-on costs several hundred dollars a month.

## Consequences
Switching models is one line of config. The self-hosted model is compared against the
API models on the eval set before it is ever used.
