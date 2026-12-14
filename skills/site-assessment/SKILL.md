---
name: site-assessment
description: "Assess a website's marketing/UX funnel clarity and machine-readability posture, then synthesize an actionable implementation plan with llms.txt, agent.json, JSON-LD, and edge header specs."
---

# Website Assessment & Agent-Readability Synthesis

Reusable workflow for evaluating any live website's human UX funnel and agent-discovery posture using `agent-readable-web` patterns.

## Phase 1: Automated Baseline Probe

Run the project's deterministic scanner against the target origin (adjust `--paths` for key landing/service/pricing pages):

```bash
mkdir -p /tmp/<sitename>-staging
python3 _tools/assess_site.py https://example.com --paths / /services/ /about/ --from-sitemap 6 --include-text > /tmp/<sitename>-staging/scan.md
python3 _tools/assess_site.py https://example.com --paths / /services/ /about/ --from-sitemap 6 --include-text --format json > /tmp/<sitename>-staging/scan.json
```

Use `--format json` when chaining into downstream scripts. Address **all** items in `Prioritized Gaps` (P0 through P2) — do not fixate only on JSON-LD while ignoring `404`s on `/llms.txt` or `/.well-known/agent.json`:

- **P0:** `/llms.txt` and `/llms-full.txt`
- **P1:** `/.well-known/agent.json` and `Access-Control-Allow-Origin: *` across discovery endpoints
- **P2:** Schema.org JSON-LD (`application/ld+json`), `<link rel="llms">` discovery tag, and heading hierarchy (`h1`–`h3`)

## Phase 2: Strategic UX & Service Funneling Audit

Review the extracted titles, meta descriptions, headings, and key page copy for:

1. **Quantified Outcomes:** Replace vague authority claims with concrete buyer metrics (delivery timelines, SLA/cadence, audit readiness milestones, measurable risk reduction).
2. **Clear Entry Points:** Map offerings to explicit engagement models (e.g., Ongoing, Project-Based, Focused Workshops) with a 1-line decision rule so both human buyers and LLM procurement agents can route inquiries to the right CTA.

## Phase 3: Synthesize Machine-Readability Blueprint

### Guardrails

- **Repo Isolation:** Never write target-site data into `agent-readable-web` manifests (`index.json`, `llms.txt`, `AGENTS.md`). Target-site files belong strictly on the target site.
- **No Unnecessary Route Splits:** Do not propose splitting consolidated pages (e.g., `/services/`) into separate HTML routes just for `sitemap.xml`; model multi-service pages with a single `ProfessionalService` + `OfferCatalog` JSON-LD block using `#anchor` IDs.
- **Target-Repo Check:** Before proposing file edits, check whether the target site's source repository is locally present in the workspace.
  - **If not local:** Generate a ready-to-review **staging bundle** in `/tmp/<sitename>-staging/` (for example `/tmp/deffus-staging/`) containing `README.md`, `scan.md`, `scan.json`, `llms.txt`, `llms-full.txt`, `agent.json`, and `services-jsonld.html` instead of asking to edit live site files.
  - **If local:** Propose exact diffs against the target repo's static/public directory and layout/page files.

### Blueprint Deliverables

1. **`README.md` (Paradigm Overview, Deployment Guide & Signature):**
   - Explain the **agent-readable-web paradigm** (closing the human–machine interface gap via semiotic efficiency, why raw HTML scraping degrades LLM accuracy and token efficiency, and how `/llms.txt`, `/llms-full.txt`, `/.well-known/agent.json`, Schema.org JSON-LD, and `robots.txt` work together as complementary discovery layers).
   - Summarize the site's prioritized gaps (P0–P2), strategic UX/funneling recommendations, and exact deployment steps for the staged files.
   - Include a **Signature & Attribution** section crediting:
     - **Agent / Harness:** the agent or bot name (e.g., `Antigravity`, `OpenClaw` / `n0ctilucent`) and tools used (`_tools/assess_site.py`).
     - **Model:** the human-readable model name used for the assessment.
     - **Research Attribution:** `agent-readable-web` research project at the University of Colorado Denver (CU Denver Business School) & Bitsmasher Lab (`https://doi.org/10.5281/zenodo.24785754`).
2. **`/llms.txt` (`llmstxt.org` v2):**
   - `# H1 Site Name`
   - `> 1–2 sentence value proposition + location/focus`
   - `##` sections (`Core Pages`, `Services` / `Products`, `Engagement Models`, `Insights`, `Machine-Readable Surfaces`) listing each canonical URL with a concise 1-line description.
3. **Companion Surfaces:**
   - `/llms-full.txt`: Consolidated Markdown/plaintext corpus of core pages + quantified outcomes.
   - `/.well-known/agent.json`: Universal capability & contact manifest (see `.well-known/agent.json` in this repo).
   - **JSON-LD & `<head>`:** `ProfessionalService` / `Service` / `Article` schema and `<link rel="llms" href="/llms.txt">`.
4. **Edge Serving Contract:**
   - `Access-Control-Allow-Origin: *` across all discovery endpoints.
   - `Content-Type: text/plain; charset=utf-8` (or `text/markdown; charset=utf-8`) for `.txt`, `application/json` for `agent.json`, `application/feed+json` for `index.json`.
   - `Cache-Control: public, must-revalidate, max-age=3600`.

## Phase 4: Post-Deploy Verification Loop

After the target site deploys changes, verify live headers and status codes:

```bash
for ep in "/llms.txt" "/llms-full.txt" "/.well-known/agent.json" "/robots.txt" "/sitemap.xml"; do
  echo -n "https://example.com${ep} -> "
  curl -sI "https://example.com${ep}" | grep -Ei "^HTTP/|^content-type:|^access-control-allow-origin:" | tr '\r\n' ' '
  echo
done
```
