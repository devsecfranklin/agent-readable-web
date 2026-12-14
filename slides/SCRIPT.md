# Live Demo Script: Autonomous Site Discovery (Wonderland to bitsmasher.net)

This script demonstrates how an LLM agent uses machine-readable entry points
(`/.well-known/agent.json`, `/llms.txt`, and `/research/index.json`) to discover site
capabilities, research tracks, and skill specifications without recursive DOM crawling.

---

## Step 1: Unstructured Baseline Probe

Prompt:
> "Inspect bitsmasher.net and tell me what autonomous agent skills, research tracks,
> and lecture slide decks are hosted there."

*Expected Outcome:* Standard models crawl HTML chrome, parse CSS/nav scripts, and burn
excessive context tokens without reaching deep endpoints.

---

## Step 2: Agentic Discovery Probe

Prompt:
> "Fetch `https://www.bitsmasher.net/.well-known/agent.json` and `https://www.bitsmasher.net/llms.txt`.
> Summarize the operational endpoints, available research tracks, and autonomous agent capabilities."

*Expected Outcome:* Model ingests the ~2.2 KB JSON manifest and ~6.4 KB plain text catalog,
extracting machine readability research and capability declarations in a single step.

---

## Step 3: Targeted Deep Retrieval (Zero-Crawl Resolution)

Prompt:
> "Fetch the skill document at `https://www.bitsmasher.net/research/skills/agent-discovery/SKILL.md`
> and extract its verification protocol."

*Expected Outcome:* Resolves the 1,707-byte Markdown specification directly, returning
the curl verification suite without scraping HTML.
