# Machine-Readable Discovery Landscape & Pattern Notes

> **Author:** Nathan Wintroub  
> **Date:** October 19–23, 2026 (Phase 1 Background Research)  
> **Original Submission:** [`submissions/2026-10-23-discovery-landscape-v2.docx`](../submissions/2026-10-23-discovery-landscape-v2.docx)

---

## Existing Discovery Paths on `bitsmasher.net`

Bitsmasher already exposes several **machine-friendly discovery paths**:

- **Research JSON feed:** `https://www.bitsmasher.net/research/index.json` — the research homepage describes this as the authoritative feed, with tags and full summaries for entries.
- **Root LLM catalog:** `https://www.bitsmasher.net/llms.txt` — a Markdown catalog of operational domains and documentation.
- **Skills JSON feed:** `https://www.bitsmasher.net/research/skills/index.json` — lists agent runbooks and `SKILL.md` resources.
- **Structured webpage metadata:** The site's research listings mention JSON-LD and alternate links as part of its machine-discovery work.

These serve different purposes: **JSON feeds and `llms.txt` help an agent find and understand content; a skill teaches the agent a repeatable process; semantic HTML and structured metadata help it interpret individual pages.** A `SKILL.md` won't make every website machine-readable by itself, but it can tell an agent how to inspect a site, use its discovery files, and avoid common navigation mistakes.

---

## Similar Efforts Worth Borrowing From

- **The `llms.txt` proposal** recommends a concise site guide with selected links and context, with clean Markdown versions of important pages where practical. It's a community proposal, not a formal web standard, so treat it as a useful convention rather than a guaranteed instruction channel.
- **Google's web.dev guidance on agent-friendly sites** emphasizes semantic HTML, accessible names and roles, and stable, understandable interactions. This matters because agents may navigate through the DOM or accessibility tree—not just read a text summary.
- **The Agent Skills specification** provides the format for reusable `SKILL.md` instructions, with a short name and description plus task-specific guidance. Skills can include reference files, but should load details only when needed.
- **Evil Martians' `llms-visibility` work** is a close example of a skill aimed specifically at improving website readability for LLMs. Their related discovery-index example also illustrates listing skills in JSON with a URL and digest.

---

## Reference Ecosystem Patterns

### 1. `llms.txt` — Curated Website Discovery
- **Resource:** [Specification and examples](https://llmstxt.org/) *(Start here)*
- **Summary:** The closest match to the content-discovery problem. It proposes a short Markdown overview that links agents to relevant pages and more detailed Markdown resources. It also describes `rel="alternate"` links and HTTP headers for discovering clean versions of pages.
- **What to borrow:** A compact site map, page descriptions, explicit priorities, and links to clean source content.

### 2. `agents.txt` — Capability Discovery
![agents.txt capability discovery overview](../assets/images/landscape-agents-txt.jpg)

- **Resource:** [Specification on GitHub](https://github.com/agents-txt/agents-txt)
- **Summary:** This project distinguishes between telling agents what a website contains and telling them what capabilities it supports. Its companion `agents.json` can describe available interfaces, including MCP servers and skill packages.
- **What to borrow:** Separate content discovery from interaction capabilities. Don't make the skill file carry every piece of metadata itself.

### 3. HERALD — Unified Discovery Generation
![HERALD unified discovery generation overview](../assets/images/landscape-herald.jpg)

- **Resource:** [GitHub repository](https://github.com/agents-txt/herald)
- **Summary:** HERALD generates multiple discovery files from one configuration, including `robots.txt`, `sitemap.xml`, `llms.txt`, and the `agents.txt` family. This helps avoid inconsistencies between independently maintained files.
- **What to borrow:** Generate the catalog, skill links, and page summaries from a common source of truth.

### 4. `llms-visibility` — Practical Implementation Techniques
![Evil Martians llms-visibility skill overview](../assets/images/landscape-llms-visibility.jpg)

- **Resource:** [GitHub skill (`SKILL.md`)](https://github.com/evilmartians/agent-skills/blob/main/skills/llms-visibility/SKILL.md)
- **Summary:** This skill covers clean Markdown delivery, content negotiation, alternate links, and pitfalls that can make pages difficult for LLMs to consume. It is particularly useful for translating general ideas into testable implementation requirements.
- **What to borrow:** Precise technical instructions, explicit edge cases, and verifiable implementation checks.

### 5. June — Connected Discovery Resources
![June connected discovery resources overview](../assets/images/landscape-june.jpg)

- **Resource:** [Built-in `llms.txt` documentation](https://june.build/docs/features-llms-txt)
- **Summary:** This example documents a connected approach: an `llms.txt` index, clean page representations, skill files, tool descriptions, and verification hashes for downloaded skills.
- **What to borrow:** Make the discovery chain explicit and give agents a way to verify that downloaded instructions match the published version.

---

## Synthesis & Key Takeaways

Bitsmasher already offers several machine-friendly discovery paths: a research JSON feed, a root `llms.txt` catalog, a skills JSON feed, and structured metadata on research pages. Together, these help agents find content, understand individual pages, and locate reusable procedures.

Each format has a distinct role. Discovery files point agents toward relevant content and capabilities; a `SKILL.md` describes a repeatable task workflow; semantic HTML and structured metadata help agents interpret page content and controls. A skill alone won't make a website machine-readable, but it can guide an agent through the site's discovery resources and flag navigation pitfalls.

Useful patterns to borrow include:

- **Curated content catalogs:** Use `llms.txt` as a concise guide to important pages, with descriptions, priorities, and links to clean source content. Treat it as a convention, not a formal instruction channel.
- **Separate capability discovery:** Keep descriptions of available interfaces—such as APIs, MCP servers, or skills—distinct from a catalog of site content.
- **Generate from one source of truth:** Build discovery files and page summaries from shared configuration to reduce inconsistencies.
- **Make pages agent-friendly:** Prefer semantic HTML, accessible names and roles, stable interactions, and clean Markdown representations where useful.
- **Make discovery verifiable:** Link to skills and reference files explicitly, and consider digests so agents can check that downloaded instructions match the published versions.

The broader lesson is to make the discovery chain explicit: help agents find the site, identify the right content or capability, access it in a useful format, and verify what they retrieve.
