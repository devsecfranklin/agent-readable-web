# Research Standards (Factory Reference)

Stable governance rules for `devsecfranklin/agent-readable-web` (Franklin E. Diaz & Nathan Wintroub, CU Denver Business School / Bitsmasher Lab).

1. **Semantic & Epistemic Boundaries**
   - Clearly distinguish completed empirical observations (`report/`, `data/traces/`, `paper/` Section 5 & Table 2) from theoretical proposals or future work (`docs/chrome-modern-web-guidance-comparison.md`, `docs/default-scaffolding-proposal.md`, `paper/` Section 7).
   - Never present unverified claims, inferred file contents, or extrapolated platform capabilities as confirmed empirical data.

2. **File & Directory Boundaries**
   - **Immutable Archives (`data/submissions/`):** Do not edit original student Word submissions (`data/submissions/*.docx`).
   - **Primary Empirical Data (`data/traces/`):** Preserve verbatim prompt/response logs and source issue provenance headers; do not alter historical model outputs.
   - **Synthesis & Publications (`report/`, `paper/`, `slides/`):** Keep LaTeX (`paper/`, `slides/`) and Markdown (`report/`) synchronized with verified empirical results.
   - **Proposals & Planning (`docs/`):** Place forward-looking architecture proposals and work plans here.
   - **Machine Discovery Layer:** Update `llms.txt`, `llms-full.txt`, `index.json`, `.well-known/agent.json`, `robots.txt`, and `SKILL.md` whenever primary artifacts are added, renamed, or removed.

3. **Documentation & Markup Standards**
   - Keep Markdown clean without bloated HTML wrappers or inline styles.
   - Validate JSON manifests (`index.json`, `.well-known/agent.json`) after any edit.

4. **No Destructive Operations**
   - Do not rewrite git history, force-push to `main`, or introduce unnecessary build daemons or databases.
   - Do not push to remotes or modify external GitHub issues/PRs without explicit maintainer confirmation.
