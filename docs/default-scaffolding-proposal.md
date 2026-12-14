# Proposal: Default Scaffolding for Machine-Readable Content at Scale

> **Archived Source:** [https://github.com/Nate-win4/Honors-Project/issues/4](https://github.com/Nate-win4/Honors-Project/issues/4)  
> **Original Author:** `@n0ctilucent`  
> **Created:** 2026-11-12T21:42:38Z

---

## Problem Statement

The Evil Martians analysis notes that consumer LLM browsing agents still read raw HTML by default. Both our `llms.txt` research and Chrome's Modern Web Guidance share the same bottleneck: **they require sites to proactively publish machine-readable content**. Adoption won't scale if every site owner has to write scaffolding by hand.

This issue proposes a **"default scaffolding"** approach — machine-readable manifests that appear on *any* site with zero ongoing effort from the owner.

---

## Core Proposal: Zero-Config Scaffolding

### 1. Auto-Generated `llms.txt` via Server-Side Hook

A lightweight generator runs on the server and produces a live, aggregated manifest from whatever content already exists — no manual writing required.

Each entry includes:

- Canonical URL
- Title + auto-generated summary (from heading structure, meta tags)
- Content type (`article`, `documentation`, `product-page`)
- Last modified date
- Links to any existing structured data (JSON-LD, OpenGraph, schema.org)

**Why this matters:** Sites don't need to maintain anything. The system reverse-engineers machine-readability from what's already there.

### 2. `/.well-known/llms.json` — Machine-to-Machine Protocol

Analogous to `<link rel="manifest">` for PWAs, but for agents:

```json
{
  "name": "Site Name",
  "description": "Auto-generated summary",
  "version": "1.0",
  "entries": [
    {
      "path": "/research/",
      "summary": "...",
      "type": "documentation",
      "content_hashes": {"index.html": "sha256:abc..."}
    }
  ]
}
```

**Key advantage:** Agents detect changes via content hashes instead of re-parsing full text. Cheap, reliable, no duplicate work.

### 3. Progressive Disclosure via `<link rel="llms">`

A standard link tag that agents can discover:

```html
<link rel="llms" href="/.well-known/llms.json">
```

Mirrors how `<link rel="icon">` works for browsers — zero effort from the user, just presence detection. Any agent that supports `Accept: application/llms+json` negotiation gets structured content; others get nothing (graceful degradation).

### 4. Universal Cache/Mirror Layer

For sites that don't or can't serve scaffolding (the remaining uninstrumented-HTML problem):

- Community-crawled mirror that auto-generates `llms.json` on demand
- Response header: `Machine-Readable: https://mirror.example.org/cached/sha256:...`
- Agents hitting the original URL with no scaffolding know to check the mirror

Analogous to Wayback Machine discovery but agent-targeted.

### 5. `scaffold-cli` — One-Time Generator

```bash
npx scaffold-cli generate https://bitsmasher.net --output /llms.json
npx scaffold-cli generate ./my-docs/ --output .well-known/llms.json
```

For the bitsmasher testbed, we'd pre-generate and ship scaffolding for all pages — solving the "empty directory" problem at deployment time.

---

## Comparison: Current vs. Proposed

| | Manual `llms.txt` (current) | Default Scaffolding (proposed) |
|---|---|---|
| **Owner effort** | Write + maintain per-page entries | Zero after initial setup |
| **Freshness** | Decays as site updates | Always current (live crawl or hook) |
| **Adoption barrier** | High — requires knowledge + writing | Near-zero — just install a script or serve the file |
| **Change detection** | Agents must diff full text | Content hashes in JSON enable cheap comparison |
| **Coverage** | Only scaffolded pages | Every page on the site |

---

## Testable Hypothesis for Phase 4

> Sites serving both manual `llms.txt` (human curation) and auto-generated `/.well-known/llms.json` (freshness + coverage) will outperform sites with either alone. Curation quality compensates for generator blind spots while JSON enables change detection.

### Proposed Experiment on bitsmasher.net

Run Phase 4 evaluations with all three configurations:

1. Manual `llms.txt` only (baseline from Issue #1)
2. Auto-generated `/.well-known/llms.json` only
3. Both together — **the predicted winner**

Measure: LLM comprehension accuracy, token efficiency, hallucination rate, time-to-insight.

---

## Open Questions for Team Review

1. **JSON vs. markdown format for the default manifest?** JSON enables hash comparison and programmatic consumption; markdown is human-readable and matches our current `llms.txt` convention. Should we standardize on one or both?
2. **Who maintains the mirror layer?** Is this a research tool, a community project, or something that needs hosting infrastructure?
3. **Agent discovery protocol — who negotiates?** `<link rel="llms">`, `Accept: application/llms+json` header, or something else entirely? Do agents actually implement content negotiation at this level?
4. **Privacy implications of auto-generated summaries?** If the system reverse-engineers site content without explicit consent, is that a problem for the research or for deployment?
5. **Relationship to Chrome MWG and `llms.txt` RFC efforts?** Are these complementary standards or competing ones? How do we avoid fragmenting the ecosystem further?

---

## Next Steps

- [ ] Team reviews and comments on each open question
- [ ] Decide format direction: JSON, markdown, or both
- [ ] Prototype the auto-generator for bitsmasher.net testbed
- [ ] Add to Phase 4 evaluation plan if team agrees hypothesis is worth testing
- [ ] Draft a proposal doc for `llms.txt` working group if this represents a viable extension

---

## References

- Evil Martians `llms-visibility`: consumer browsing agents default to raw HTML reads
- Chrome Modern Web Guidance v1.0: [blog post](https://developer.chrome.com/blog/modern-web-guidance-v1) — shares our bottleneck but solves it differently (pushed skills vs. pulled manifests)
- Our current `llms.txt` research: [Issue #1](https://github.com/Nate-win4/Honors-Project/issues/1), [Issue #3](https://github.com/Nate-win4/Honors-Project/issues/3) — MWG comparison
- PWAs for reference: `<link rel="manifest">` pattern that solved the same problem for service workers
