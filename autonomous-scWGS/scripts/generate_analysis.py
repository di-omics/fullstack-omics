#!/usr/bin/env python3
"""Stage 4 -- generate the WGS analysis WGS analysis analysis (input.csv + nextflow runner).

  python scripts/generate_analysis.py
"""
import _bootstrap  # noqa: F401
from _bootstrap import OUTPUT_DIR

from autoscwgs.params import load_params
from autoscwgs.result import write_pipeline


def main() -> None:
    p = load_params()
    res = write_pipeline(p, OUTPUT_DIR)
    print(f"[result] the vendor WGS pipeline runner -> {res['pipeline']}")
    print(f"[result] the vendor WGS pipeline input   -> {res['input_csv']}")
    print("[result] Pipeline: the vendor the vendor WGS pipeline (Nextflow): Sentieon BWA MEM -> Dedup -> BQSR")
    print("[result]   -> DNAScope (WGS preparation model the vendor amplification model) -> SnpEff/ClinVar/dbSNP -> MultiQC.")
    print("[result] External deps: Java, Nextflow, Docker, AWS CLI, Sentieon license.")


if __name__ == "__main__":
    main()
