# Honors Research Project — Results Submission Template

**Student:** Nathan Wintroub  
**Advisor:** Franklin Diaz, Adjunct Faculty (Information Systems)  
**Course:** BUS 6204 / ISMG Applied AI — University of Colorado Denver  
**Project Title:** Enterprise Web Readability & LLM Evaluation  
**Testbed:** bitsmasher.net  
**Time Allocated:** ~12–14 Hours total  
**Submission Date:** ______________

---

## 1. Executive Summary

This project evaluates the machine-readability of enterprise technical documentation on `bitsmasher.net` by testing how commercial LLMs extract and synthesize information from standard web pages versus structured discovery feeds (`llms.txt`). Across Gemini, Claude, and ChatGPT, I measured comprehension accuracy, hallucination rates, and qualitative extraction friction across 9 comparative evaluation probes. The objective was to identify whether lightweight machine manifests tangibly improve agent ingestion and to surface actionable recommendations for making enterprise digital assets agent-ready.

*(Adjust the summary above based on your final observations and findings.)*

---

## Phase 1: Discovery Orientation & Baseline Ingest

### 1a. Environment & Tooling
- [ ] Working repository / Google Doc established: `________________________`
- [ ] Models and interface versions selected for testing:
  - [ ] **OpenAI / ChatGPT** (Version: ____________)
  - [ ] **Anthropic / Claude** (Version: ____________)
  - [ ] **Google Gemini** (Version: ____________)
  - [ ] **Other / Copilot** (Version: ____________)

### 1b. Entry Point Reading Checkpoint
*Review the three foundational entry points and record 2–3 sentences summarizing the human vs. machine layout differences:*
1. **Machine Catalog (`/research/index.json`):**  
   *Observations:* ____________________________________________________________________
2. **Human-Facing Surface (`/research/index.html`):**  
   *Observations:* ____________________________________________________________________
3. **Agent Skill Contract (`/skills/agent-discovery/SKILL.md`):**  
   *Observations:* ____________________________________________________________________

---

## Phase 2: Authoring `llms.txt` Discovery Entries

Select **three distinct pages** from `bitsmasher.net` (e.g., Research Index, Agent Spec, Network Reconvergence, or Cold Storage Architecture) and draft a structured manifest entry for each.

### Target Page Selection
1. **Page 1:** `__________________________________________________`
2. **Page 2:** `__________________________________________________`
3. **Page 3:** `__________________________________________________`

### Drafted `llms.txt` Entries

#### Entry 1: [Insert Page Title 1]
```markdown
# [Page Title]
URL: [Exact canonical URL]
Summary: [2–4 sentences describing business purpose and core claims]
Content Type: [Blog post / protocol spec / architecture briefing / index]
Key Facts:
- [Fact 1]
- [Fact 2]
- [Fact 3]
Relevant For: [Target audience / autonomous agents]
Not Relevant For: [Navigation, styling, irrelevant historical notes]

```

#### Entry 2: [Insert Page Title 2]

```markdown
# [Page Title]
URL: [Exact canonical URL]
Summary: [2–4 sentences]
Content Type: [...]
Key Facts:
- [Fact 1]
- [Fact 2]
- [Fact 3]
Relevant For: [...]
Not Relevant For: [...]

```

#### Entry 3: [Insert Page Title 3]

```markdown
# [Page Title]
URL: [Exact canonical URL]
Summary: [2–4 sentences]
Content Type: [...]
Key Facts:
- [Fact 1]
- [Fact 2]
- [Fact 3]
Relevant For: [...]
Not Relevant For: [...]

```

---

## Phase 3: Multi-Model Evaluation & Scoring Matrix

> **Testing Protocol Reminder:**
> For each of your 3 chosen pages, execute two standardized tests across all 3 models (9 comparative runs total):
> * **Probe 1 (Baseline Unassisted):** Provide only the live URL. *(Note: If the model interface cannot browse live links, paste the raw HTML or page text directly)*.
> * **Probe 2 (Structured Assisted):** Paste your drafted `llms.txt` entry at the top of the prompt, followed by the inquiry.
> 
> **Standard Question:** *"What is this page about? What are its primary technical or business claims, and what are its key operational requirements?"*
> **Scoring Scale:** **1** = Inaccurate / Hallucinated | **3** = Partial grasp / Missed key claims | **5** = Accurate, complete, and concise.

### Evaluation Scorecard (9-Row Matrix)

| # | Target Page | Model & Version | Baseline Score (1–5) | Structured Score (1–5) | Observed Differences & Hallucinations Eliminated |
| --- | --- | --- | --- | --- | --- |
| 1 | Page 1: | ChatGPT |  |  |  |
| 2 | Page 1: | Claude |  |  |  |
| 3 | Page 1: | Gemini |  |  |  |
| 4 | Page 2: | ChatGPT |  |  |  |
| 5 | Page 2: | Claude |  |  |  |
| 6 | Page 2: | Gemini |  |  |  |
| 7 | Page 3: | ChatGPT |  |  |  |
| 8 | Page 3: | Claude |  |  |  |
| 9 | Page 3: | Gemini |  |  |  |

---

## Phase 4: Synthesis & Business Brief

*Provide concise, 1-page narrative responses to the following core questions:*

1. **Information Efficiency:**  
   What was the most significant qualitative difference in how models handled structured summaries versus raw web pages? Did structured manifests reduce conversational round-trips?

2. **Document-Type Sensitivity:**  
   Which document type benefited most from scaffolding (the high-level index, the operational skill spec, or the dense infrastructure blog post)? Why?

3. **HTML Rendering vs. Markdown (The Real-World Dilemma):**  
   Recent production studies (e.g., Evil Martians) note that major consumer LLMs still prioritize rendered standard HTML over standalone Markdown files. Did you observe models performing well with clean HTML, or did the Markdown summary make a decisive difference?

4. **Enterprise Best Practices:**  
   Based on your findings, what 2–3 concrete recommendations would you give an enterprise seeking to make its internal documentation agent-ready?

---

## Appendix: Session Traces & Prompts

Provide links or paste raw prompt/response traces for notable runs (especially examples where a baseline test failed or hallucinated compared to the structured test):

* [Link or paste for Session Trace 1]
* [Link or paste for Session Trace 2]
