# Agent-Readable Web

> *Machine-Readable Content & Empirical LLM Discovery Evaluation*

**DOI:** [10.5281/zenodo.24785754](https://doi.org/10.5281/zenodo.24785754)

[![ORCID](https://img.shields.io/badge/ORCID-0000--0003--4586--8500-brightgreen)](https://orcid.org/0000-0003-4586-8500)

---

## Overview

This project investigates the **human-machine interface gap**: how commercial AI platforms consume, interpret, and verify machine-readable discovery artifacts published on a real-world technical site — and how differences in live file access, structured feeds, and crawler policies affect answer accuracy.

The broader theoretical motivation stems from **pasigraphy** and **semiotic efficiency** — using compact, structured representations to exchange information between humans and machines more reliably than raw HTML parsing allows.

---

## Research Questions

1. **Information Efficiency:** How do structured discovery files (`llms.txt`, `llms-full.txt`, `index.json`, `robots.txt`) help AI systems understand a website's purpose and contents?
2. **Retrieval & Verification:** How do AI platforms behave when they can versus cannot directly retrieve and verify a target file?
3. **Platform Variance:** How do consumer AI platforms differ in technical depth, specificity, and epistemic caution when given identical prompts?
4. **Enterprise Applicability:** What architectural patterns make an organization's web documentation and knowledge base agent-ready?

---

## Testbed & Evaluated Artifacts

**Site:** [bitsmasher.net](https://www.bitsmasher.net) — a live technical research archive spanning infrastructure, security, networking, cryptography, agent protocols, and lab operations.

### Discovery Files Evaluated

| # | File | Purpose | Live URL |
|---|------|---------|----------|
| 1 | `llms.txt` | Curated site overview and discovery guide for LLMs | https://www.bitsmasher.net/llms.txt |
| 2 | `llms-full.txt` | Consolidated full-text documentation feed | https://www.bitsmasher.net/llms-full.txt |
| 3 | `index.json` | Machine-readable structured research catalog | https://www.bitsmasher.net/research/index.json |
| 4 | `robots.txt` | Automated crawler access rules and sitemap pointer | https://www.bitsmasher.net/robots.txt |

Additional reference artifacts surveyed in the discovery landscape phase:
- Human-facing research index: https://www.bitsmasher.net/research/
- Skills JSON feed: https://www.bitsmasher.net/research/skills/index.json
- Agent instruction pattern (`SKILL.md`): https://www.bitsmasher.net/research/skills/agent-discovery/SKILL.md

---

## Completed Evaluation

- **Platforms Tested:** Duck AI, ChatGPT, and Gemini
- **Protocol:** Two standardized questions asked for each of the 4 discovery files across all 3 platforms (**24 prompts total**):
  1. *"What does this file tell me about the website that I found it on?"*
  2. *"How does this information help an AI or LLM understand more about the website?"*

### Summary of Key Findings

- **Same prompt, different depth:** Duck AI remained high-level and cautious, ChatGPT balanced website-specific evidence with readability, and Gemini offered the deepest technical framing (e.g., RAG, token efficiency, publishing pipelines).
- **Detail ≠ verified accuracy:** Higher technical verbosity sometimes outpaced what a model actually verified on the live site; acknowledging unverified claims proved critical.
- **Complementary file roles:** `llms.txt` (discovery), `llms-full.txt` (consolidated content), `index.json` (structured metadata), and `robots.txt` (crawler policy) solve distinct parts of the agent discovery chain.
- **Retrieval gates answer quality:** Platforms unable to fetch a live file fell back to generic explanations of what the format *typically* contains rather than what Bitsmasher's file actually contained.

Read the full write-ups, white paper draft, and presentation:
- **[White Paper Draft PDF](paper/agent-readable-web-whitepaper.pdf)** ([LaTeX source](paper/agent-readable-web-whitepaper.tex) | [BibTeX](paper/mybib.bib) | [Makefile](paper/Makefile)) — *Engineering the Agent-Readable Web* (5-page two-column working draft, v0.1)
- **[Final Report](report/final-report.md)** — Empirical comparison of Duck AI, ChatGPT, and Gemini across all 4 files
- **[Discovery Landscape & Pattern Notes](report/discovery-landscape-notes.md)** — Phase 1 survey of `llms.txt`, `agents.txt`, HERALD, Evil Martians `llms-visibility`, and June
- **[Slide Deck PDF](slides/agent-readable-web.pdf)** ([LaTeX source](slides/agent-readable-web.tex) | [Live Demo Script](slides/SCRIPT.md)) — *Engineering the Agent-Readable Web* (7-slide Beamer presentation)

## Overview

This project investigates the **human-machine interface gap**: how commercial AI platforms consume, interpret, and verify machine-readable discovery artifacts published on a real-world technical site — and how differences in live file access, structured feeds, and crawler policies affect answer accuracy.

The broader theoretical motivation stems from **pasigraphy** and **semiotic efficiency** — using compact, structured representations to exchange information between humans and machines more reliably than raw HTML parsing allows.

---

## Research Questions

1. **Information Efficiency:** How do structured discovery files (`llms.txt`, `llms-full.txt`, `index.json`, `robots.txt`) help AI systems understand a website's purpose and contents?
2. **Retrieval & Verification:** How do AI platforms behave when they can versus cannot directly retrieve and verify a target file?
3. **Platform Variance:** How do consumer AI platforms differ in technical depth, specificity, and epistemic caution when given identical prompts?
4. **Enterprise Applicability:** What architectural patterns make an organization's web documentation and knowledge base agent-ready?

---

## Testbed & Evaluated Artifacts

**Site:** [bitsmasher.net](https://www.bitsmasher.net) — a live technical research archive spanning infrastructure, security, networking, cryptography, agent protocols, and lab operations.

### Discovery Files Evaluated

| # | File | Purpose | Live URL |
|---|------|---------|----------|
| 1 | `llms.txt` | Curated site overview and discovery guide for LLMs | https://www.bitsmasher.net/llms.txt |
| 2 | `llms-full.txt` | Consolidated full-text documentation feed | https://www.bitsmasher.net/llms-full.txt |
| 3 | `index.json` | Machine-readable structured research catalog | https://www.bitsmasher.net/research/index.json |
| 4 | `robots.txt` | Automated crawler access rules and sitemap pointer | https://www.bitsmasher.net/robots.txt |

Additional reference artifacts surveyed in the discovery landscape phase:
- Human-facing research index: https://www.bitsmasher.net/research/
- Skills JSON feed: https://www.bitsmasher.net/research/skills/index.json
- Agent instruction pattern (`SKILL.md`): https://www.bitsmasher.net/research/skills/agent-discovery/SKILL.md

---

## Completed Evaluation

- **Platforms Tested:** Duck AI, ChatGPT, and Gemini
- **Protocol:** Two standardized questions asked for each of the 4 discovery files across all 3 platforms (**24 prompts total**):
  1. *"What does this file tell me about the website that I found it on?"*
  2. *"How does this information help an AI or LLM understand more about the website?"*

### Summary of Key Findings

- **Same prompt, different depth:** Duck AI remained high-level and cautious, ChatGPT balanced website-specific evidence with readability, and Gemini offered the deepest technical framing (e.g., RAG, token efficiency, publishing pipelines).
- **Detail ≠ verified accuracy:** Higher technical verbosity sometimes outpaced what a model actually verified on the live site; acknowledging unverified claims proved critical.
- **Complementary file roles:** `llms.txt` (discovery), `llms-full.txt` (consolidated content), `index.json` (structured metadata), and `robots.txt` (crawler policy) solve distinct parts of the agent discovery chain.
- **Retrieval gates answer quality:** Platforms unable to fetch a live file fell back to generic explanations of what the format *typically* contains rather than what Bitsmasher's file actually contained.

Read the full write-ups, white paper draft, and presentation:
- **[White Paper Draft PDF](paper/agent-readable-web-whitepaper.pdf)** ([LaTeX source](paper/agent-readable-web-whitepaper.tex) | [BibTeX](paper/mybib.bib) | [Makefile](paper/Makefile)) — *Engineering the Agent-Readable Web* (5-page two-column working draft, v0.1)
- **[Final Report](report/final-report.md)** — Empirical comparison of Duck AI, ChatGPT, and Gemini across all 4 files
- **[Discovery Landscape & Pattern Notes](report/discovery-landscape-notes.md)** — Phase 1 survey of `llms.txt`, `agents.txt`, HERALD, Evil Martians `llms-visibility`, and June
- **[Slide Deck PDF](slides/agent-readable-web.pdf)** ([LaTeX source](slides/agent-readable-web.tex) | [Live Demo Script](slides/SCRIPT.md)) — *Engineering the Agent-Readable Web* (7-slide Beamer presentation)
