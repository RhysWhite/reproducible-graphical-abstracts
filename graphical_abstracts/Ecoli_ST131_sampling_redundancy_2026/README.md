# *Escherichia coli* ST131 sampling redundancy graphical abstract

This directory contains reproducible code and rendered outputs for the graphical abstract associated with the manuscript:

**Sampling redundancy biases phylogenetic and temporal inference across four decades of drug-resistant *Escherichia coli* ST131 genomic surveillance**

## Purpose

The graphical abstract summarizes a sampling-aware framework for interpreting large public *Escherichia coli* ST131 genome collections. It highlights how archive redundancy can shape apparent diversity, lineage dominance, and temporal inference, and presents evidence calibration as a practical framework for antimicrobial-resistance genomic surveillance.

## Files

- `make_graphical_abstract.py` — self-contained Python script used to generate the graphical abstract.
- `st131_graphical_abstract_evidence_calibration.svg` — source-of-truth vector output.
- `st131_graphical_abstract_evidence_calibration.png` — high-resolution raster output.
- `st131_graphical_abstract_evidence_calibration.pdf` — PDF output.

## Reproducing the figure

Run:

```bash
python make_graphical_abstract.py
```

The script writes the SVG, PNG, and PDF outputs to this directory when the required converters are available. The SVG is the source-of-truth output.

The script includes embedded reproducibility notes, tested package versions, dependency checks, and fallback behaviour for restricted computing environments.

## Licence

MIT License.
