# Research Assistant Work Plan: Web Readability & LLM Interaction Traces

> **Archived Source:** [https://github.com/Nate-win4/Honors-Project/issues/1](https://github.com/Nate-win4/Honors-Project/issues/1)  
> **Original Author:** `@devsecfranklin`  
> **Created:** 2026-11-11T22:12:41Z

---

Time Allocation: 10.0 Hours total

Core Research Objective: Evaluate and improve machine-readability on
bitsmasher.net, prototype compact semantic/ideogram encodings, and capture detailed multi-LLM interaction traces to measure interface efficiency.

Phase 1: Environment Setup & Baseline Logging (1.5 Hours)

- Establish personal GitHub repository/fork and verify API or web-interface access across target models (e.g., Gemini, Claude, OpenAI).
- Select target public pages on [bitsmasher.net](https://www.bitsmasher.net/lab/metrics/) (e.g., blog posts, research index, or project summaries).
- Run baseline ingest tests: prompt LLMs to extract core claims, outlines, and structural facts directly from the raw HTML.
- Record [baseline metrics: token usage](https://www.bitsmasher.net/lab/metrics/), prompt turnaround latency, and extraction fidelity or parsing errors.

Phase 2: Machine-Friendly Web Optimization (3.5 Hours)

Discovery Standards: Draft and prototype machine-readable discovery files for bitsmasher.net

These are the main files:

- [llms.txt](https://www.bitsmasher.net/llms.txt)
- [llms-full.txt](https://www.bitsmasher.net/llms-full.txt)
- [index.json](https://www.bitsmasher.net/index.json)
- [robots.txt](https://www.bitsmasher.net/robots.txt)

Phase 3: Multi-Model Evaluation & Session Capture (3.0 Hours)

Subject these representations to a suite of different LLMs. (create a github issue to answer these for duck.ai, ChatGPT, Gemini, CoPilot,  pick two or three)

- tell me about this file [www.bitsmasher.net/llms.txt](https://www.bitsmasher.net/llms.txt) what does this tell me about the website that I found it on?
- how does this information help the AI/LLM understand more about the website <www.bitsmasher.net/llms-full.txt>
- Paste the Full prompt histories and raw model responses into each issue.
- Context-window token counts and input-to-output ratios.
- Specific points of failure, hallucinations, or misinterpretations. (copy/paste any time the LLM does something strange)

Phase 4: Synthesis & Trace Delivery (2.0 Hours)

Filling out the template from @n0ctilucent

Aggregate session histories, prompt traces, and token metrics into a clean comparative dataset.
Document observations regarding model behavior, interface friction, and communication efficiency differences.
Deliver the logged artifacts and an initial summary of best practices for making web content machine-legible.

---

## Follow-Up Prompts & Comments

### Comment 1 (`@n0ctilucent`, 2026-11-12T21:25:43Z)

This work plan is well-scoped and maps cleanly to the `machine-web` repo structure already synced (see [PR #2](https://github.com/Nate-win4/Honors-Project/pull/2)). A few notes as you begin Phase 1:

**Phase 1 — Setup & Baseline**

- The three entry points listed in README (`/research/index.json`, `/research/`, `/skills/agent-discovery/SKILL.md`) are the right targets. For baseline comparison, also run raw-text extractions against the two dense technical posts linked in the README (infrastructure patching and cold storage replication).
- Record token counts *before* and *after* each model call — this gives you the input-to-output ratio metric required in Phase 3.

**Phase 2 — Machine-Friendly Optimization**

- The files already live on bitsmasher.net (`llms.txt`, `llms-full.txt`, `index.json`, `robots.txt`). Your task is not to create new ones, but to **evaluate their effectiveness**. Note which fields are present/missing in `index.json` and whether the current `llms.txt` follows the schema described in Phase 2 of RESULTS.md.
- If gaps exist, draft your own additions as separate markdown files under `phase-2-manifests/` for comparison.

**Phase 3 — Multi-Model Evaluation**

- Pick **ChatGPT**, **Claude**, and **Gemini** (the three models listed in the README). Free-tier is fine; just note authentication level.
- For each model/page pair run *both* conditions: baseline (URL or raw HTML) and structured (`llms.txt` entry + prompt). The scoring matrix in RESULTS.md is set up for 9 rows.
- **Store raw outputs verbatim** in `phase-3-evaluation/traces/` — even anomalous/hallucinated responses are valuable data, not waste.

**Phase 4 — Synthesis**

- The executive brief should directly answer the three research questions from README, using the quantitative gaps you measured in Phase 3 as evidence.
- Consider adding one paragraph on what this reveals for enterprises specifically (the "why it matters" hook).

**Open question:** Do you have access to API keys for any of these models that would let you run controlled A/B tests programmatically? If so, the token/latency metrics in the template can be populated with real numbers rather than estimates.
