"""autonomous-scWGS -- autonomous single-cell genomics on a liquid handler/PyLabRobot deck.

First implemented protocol: single-cell WHOLE-GENOME sequencing (WGS) via whole-genome amplification (the vendor) + NEBNext Ultra II library prep (NEB), with a BD FACS
Melody sort up front. Runs end-to-end in the PyLabRobot simulator with no hardware.

(Repo name reflects the umbrella series "autonomous single-cell genomics"; this first
protocol is DNA/WGS, not RNA -- see README.)
"""

__version__ = "0.1.0"
