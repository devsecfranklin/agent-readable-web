# 03_paper - update paper and slides, compile PDFs

One job: synchronize `paper/` and `slides/` with verified report findings and verify clean LaTeX builds.

## Inputs

- Working (this run): `../02_report/output/report-diff.md`
- Working (this run): `../../paper/agent-readable-web-whitepaper.tex`
- Working (this run): `../../paper/mybib.bib`
- Working (this run): `../../slides/agent-readable-web.tex`
- Working (this run): `../../slides/SCRIPT.md`
- Reference (every run): `../../_shared/research-standards.md`

Do NOT load: `../../data/submissions/`, `../../data/traces/`, or `../../docs/`.

## Process

1. If an input is missing or empty, stop and report which.
2. Apply approved empirical updates to `../../paper/agent-readable-web-whitepaper.tex` and `../../slides/agent-readable-web.tex`.
3. Build `paper/` (`make -C paper`) and `slides/` (`cd slides && ./compile.sh`).
4. Write `build-summary.md` to `output/`.

## Outputs

- `build-summary.md` -> `output/`

## Check

Confirm both `paper/agent-readable-web-whitepaper.pdf` and `slides/agent-readable-web.pdf` compile with zero LaTeX errors and zero undefined citations; write `output/check.md` with first line `pass` or `fail: <why>`.
