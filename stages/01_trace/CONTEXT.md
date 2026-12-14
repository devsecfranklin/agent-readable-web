# 01_trace - run harness and collect verbatim traces

One job: execute `benchmark/api_harness.py` or log new empirical LLM discovery probes without altering historical traces.

## Inputs

- Working (this run): `../../benchmark/api_harness.py`
- Working (this run): `../../llms.txt`
- Working (this run): `../../index.json`
- Reference (every run): `../../_shared/research-standards.md`

Do NOT load: `../../data/submissions/`, `../../paper/`, `../../slides/`, or `../../docs/`.

## Process

1. If any input is missing or empty, stop and report which.
2. Run `python3 benchmark/api_harness.py` (or record verbatim manual probe logs) with full prompt, model, and timestamp metadata.
3. Preserve all existing files in `../../data/traces/` unchanged; write new run logs and summary to `output/`.

## Outputs

- `trace-run-summary.md` -> `output/`
- `raw-traces/` -> `output/`

## Check

Verify every new trace includes verbatim prompt/response pairs and platform metadata without modifying `../../data/traces/` or `../../data/submissions/`; write `output/check.md` with first line `pass` or `fail: <why>`.
