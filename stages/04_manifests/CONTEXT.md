# 04_manifests - sync discovery manifests and validate parity

One job: keep `llms.txt`, `llms-full.txt`, `index.json`, `.well-known/agent.json`, `robots.txt`, and `SKILL.md` in parity with the repo.

## Inputs

- Working (this run): `../03_paper/output/build-summary.md`
- Working (this run): `../../llms.txt`
- Working (this run): `../../llms-full.txt`
- Working (this run): `../../index.json`
- Working (this run): `../../.well-known/agent.json`
- Working (this run): `../../SKILL.md`
- Reference (every run): `../../_shared/research-standards.md`

Do NOT load: `../../data/submissions/`, `../../data/traces/`, or compiled PDFs.

## Process

1. Stop if `../03_paper/output/check.md` does not start with `pass`.
2. Update `llms.txt`, `llms-full.txt`, `index.json`, `.well-known/agent.json`, and `SKILL.md` for any added, renamed, or updated artifacts.
3. Validate JSON syntax (`python3 -m json.tool index.json > /dev/null` and `.well-known/agent.json`) and Markdown links (`python3 -I _tools/links.py`).
4. Write `parity-report.md` to `output/`.

## Outputs

- `parity-report.md` -> `output/`

## Check

Run `python3 -I _tools/links.py` and JSON validation on `index.json` and `.well-known/agent.json`; write `output/check.md` with first line `pass` or `fail: <why>`.
