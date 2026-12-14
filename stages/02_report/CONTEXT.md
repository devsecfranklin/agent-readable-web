# 02_report - synthesize empirical findings into reports

One job: update empirical observations in `report/` from verified traces while keeping theoretical proposals separate.

## Inputs

- Working (this run): `../01_trace/output/trace-run-summary.md`
- Working (this run): `../../report/final-report.md`
- Working (this run): `../../report/discovery-landscape-notes.md`
- Reference (every run): `../../_shared/research-standards.md`

Do NOT load: `../../data/submissions/`, `../../slides/`, or `../../docs/chrome-modern-web-guidance-comparison.md`.

## Process

1. If an input is missing or empty, stop and report which.
2. Draft empirical updates from `../01_trace/output/trace-run-summary.md`, tagging every claim with its trace source.
3. Keep empirical observations strictly separate from theoretical proposals (`../../docs/`).
4. Write `report-diff.md` to `output/`.

## Outputs

- `report-diff.md` -> `output/`

## Check

The author reviews `output/report-diff.md` to confirm zero extrapolated claims before editing `../../report/final-report.md` in place.
