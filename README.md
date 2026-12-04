# fullstack-omics

[![ci](https://github.com/di-omics/fullstack-omics/actions/workflows/ci.yml/badge.svg)](https://github.com/di-omics/fullstack-omics/actions/workflows/ci.yml)

> RESEARCH USE ONLY - not clinically validated.

2 method-agnostic, simulation-only workflow models:

| Module | Public scope |
|---|---|
| [`autonomous-scRNAseq/`](autonomous-scRNAseq) | scRNA-seq orchestration states and a runtime-configured analysis-adapter handoff |
| [`autonomous-scWGS/`](autonomous-scWGS) | single-cell WGS preparation states and a runtime-configured WGS analysis handoff |

The tracked configuration intentionally contains no executable wet-lab recipe,
supplier selection, control-plate map, acceptance threshold, or hardware program.
Simulation parameters are unitless and synthetic. A laboratory can connect its own
validated, ignored local profile and execution adapter without publishing those
controlled details here.

Each module includes a deterministic simulator, functional procurement checklist,
planning brief, command-line entry points, and tests. Hardware requests fail closed
unless a local validated profile explicitly names a laboratory-owned adapter.

## Quickstart

```bash
cd autonomous-scRNAseq   # or autonomous-scWGS
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python scripts/run_all.py --n 16
python tests/test_end_to_end.py
```

`run_all.py` prints each workflow state and a check line such as
`[PASS] synthetic workflow quality: 16/16 simulated samples at or above the unitless demonstration boundary`,
and writes its files to `output/`.

See the module READMEs for details. Code is licensed under the MIT License.
