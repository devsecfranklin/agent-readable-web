# Agent-Readable Web - the pipeline

The flow in one line: run empirical discovery traces, synthesize report findings, update paper and slides, sync discovery manifests.

| Stage | Job |
|---|---|
| [01_trace](stages/01_trace/CONTEXT.md) | Run harness and collect verbatim traces |
| [02_report](stages/02_report/CONTEXT.md) | Synthesize empirical findings into reports |
| [03_paper](stages/03_paper/CONTEXT.md) | Update paper and slides, compile PDFs |
| [04_manifests](stages/04_manifests/CONTEXT.md) | Sync discovery manifests and validate parity |

Each stage's own `CONTEXT.md` holds its exact inputs, outputs, and check.

- **Factory (stable, every run):** [_shared/research-standards.md](_shared/research-standards.md)
- **Product (new each run):** each stage's `output/`

Status is whatever exists on disk: a stage is complete when its `output/` holds its expected artifacts and `check.md` (if scripted/model-checked) starts with `pass`.
