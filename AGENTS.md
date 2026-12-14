# Agent-Readable Web

Research on web-native machine readability, semiotic efficiency, and empirical LLM discovery (`devsecfranklin/agent-readable-web`). See [llms.txt](llms.txt) for the machine-readable catalog.

## Where things live

| Folder / File | What it holds |
|---|---|
| `stages/` | 4-stage research pipeline (`01_trace` through `04_manifests`) |
| `_shared/` | factory: governance & epistemic rules ([research-standards.md](_shared/research-standards.md)) |
| `_tools/` | validation and assessment scripts (`links.py`, `index.py`, `assess_site.py`) |
| `skills/` | reusable agent skills (e.g., `site-assessment/SKILL.md`) |
| `benchmark/`, `data/` | evaluation harness (`api_harness.py`), empirical traces, immutable `.docx` submissions |
| `report/`, `paper/`, `slides/` | Markdown reports, LaTeX whitepaper, Beamer deck |
| `docs/` | forward-looking proposals and work plans |

## Route by what just happened

| If | Go to | Then stop at |
|---|---|---|
| orienting on the pipeline | [CONTEXT.md](CONTEXT.md) | stage list |
| starting a new eval run | [01_trace](stages/01_trace/CONTEXT.md) | stage 01 check |
| previous stage passed its check | next numbered stage in `stages/` | that stage's check |
| asked for status | scan `stages/*/output/` and any `check.md` | report what exists |

## The one rule

One agent loads only the current stage's `CONTEXT.md` and its named inputs. Nothing moves to the next stage until the current stage's check passes.
