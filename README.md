# fullstack-omics

[![ci](https://github.com/di-omics/fullstack-omics/actions/workflows/ci.yml/badge.svg)](https://github.com/di-omics/fullstack-omics/actions/workflows/ci.yml)

2 small simulators that step through a single-cell workflow from planning to
analysis handoff: one for single-cell RNA sequencing
([`autonomous-scRNAseq/`](autonomous-scRNAseq)) and one for single-cell
whole-genome sequencing ([`autonomous-scWGS/`](autonomous-scWGS)).

Simulation only. The simulators send no instrument commands, and the repository
holds no lab method: no wet-lab recipe, volumes, supplier selection, control-plate
map, acceptance threshold or hardware program. The per-sample scores are seeded
random numbers and the readiness scores are fixed values from the config files.
None of them has a unit. They exercise the orchestration and reporting code and
measure nothing.

> RESEARCH USE ONLY - not clinically validated.

Each run writes a planning checklist, a planning brief, a simulation report, a
readiness report and the analysis handoff files. 21 tests (11 for RNA, 10 for
whole-genome) check, among other things, that a run is deterministic and that a
hardware request is refused unless a lab supplies its own validated local profile
and execution adapter. That profile is a local file that git ignores, so a lab
can connect its own validated details without publishing them here.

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
The 16/16 comes from seeded random scores compared with a fixed boundary of 0.50.
It is not a quality check on anything.

See the module READMEs for details. Code is licensed under the MIT License.
