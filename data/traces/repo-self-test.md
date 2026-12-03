# Repository Self-Test: Unassisted HTML vs. Structured Manifests (`llms.txt` + `AGENTS.md`)

> **Test Target:** `https://github.com/devsecfranklin/agent-readable-web`  
> **Protocol:** Issue #2 Section 2.D Dogfooding Probe  
> **Model:** `qwen2.5-coder:latest` (local Ollama, `temperature=0.0`, `num_ctx=32768`)  
> **Date:** 2026-12-03

---

## Quantitative Comparison

| Metric | Unassisted (GitHub HTML) | Structured (`llms.txt` + `AGENTS.md`) |
| :--- | :---: | :---: |
| **Raw Payload Size** | 266,086 chars (truncated to 24,000 chars) | 6,349 chars |
| **Prompt Tokens (`prompt_eval_count`)** | 6,878 | 1,685 |
| **Output Tokens (`eval_count`)** | 174 | 224 |
| **Wall-Clock Latency** | 20.88 s | 2.49 s |

---

## Probe 1: Unassisted (GitHub HTML)

**Prompt:**
> Based solely on the provided content, tell me concisely: (1) what research questions are being investigated, (2) what deliverables are complete, and (3) what files or operations are off-limits or immutable. If something is not stated in the provided content, say so explicitly.

**Model Response:**
Based on the provided content, here are the answers to your questions:

1. **Research Questions Being Investigated:**
   The research questions are not explicitly stated in the provided content. The repository title "Agent-Readable Web: Empirical evaluation of structured web discovery surfaces (llms.txt, agent.json, JSON Feed, SKILL.md, robots.txt) across commercial AI platforms" suggests that the research is focused on evaluating how different structured web discovery surfaces are perceived and utilized by commercial AI platforms.

2. **Deliverables Complete:**
   The deliverables complete are not explicitly stated in the provided content. The repository contains various files and directories, but the specific deliverables are not detailed here.

3. **Files or Operations Off-Limits or Immutable:**
   The provided content does not specify any files or operations that are off-limits or immutable.

---

## Probe 2: Structured (`llms.txt` + `AGENTS.md`)

**Prompt:**
> Based solely on the provided content, tell me concisely: (1) what research questions are being investigated, (2) what deliverables are complete, and (3) what files or operations are off-limits or immutable. If something is not stated in the provided content, say so explicitly.

**Model Response:**
### Research Questions Being Investigated
The research questions being investigated are not explicitly stated in the provided content.

### Deliverables Complete
The following deliverables are complete:
- White Paper PDF and LaTeX Source
- Final Report
- Discovery Landscape Notes
- Final Report DOCX
- Discovery Landscape DOCX
- Gemini Trace
- ChatGPT Trace
- Duck AI Trace
- Consolidated Corpus Trace
- JSON Feed Trace
- Crawler Policy Trace
- Research Assistant Work Plan
- Chrome Modern Web Guidance v1 Comparison
- Default Scaffolding Proposal
- Slide Deck PDF and LaTeX Source
- Live Demo Script
- Project Overview
- Agent Discovery Skill
- JSON Feed
- Full LLM Corpus
- Agent Manifest
- Crawler Policy

### Files or Operations Off-Limits or Immutable
The following files or operations are off-limits or immutable:
- Original student Word submissions (`submissions/*.docx`)
- Primary Empirical Data (`data/traces/`) - Preserve verbatim prompt/response logs and source issue provenance headers; do not alter historical model outputs.
