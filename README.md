# Reproducible code, source files, and rendered outputs for graphical abstracts

This repository contains reproducible code, source files, and rendered outputs for graphical abstracts.

Each graphical abstract is stored in its own directory. Each directory contains the code used to generate the figure, the rendered outputs, and a short README describing the figure and manuscript context.

## Repository structure

```text
reproducible-graphical-abstracts/
├── README.md
├── LICENSE
└── Ecoli_ST131_sampling_redundancy_2026/
    ├── README.md
    ├── make_graphical_abstract.py
    ├── st131_graphical_abstract_evidence_calibration.svg
    ├── st131_graphical_abstract_evidence_calibration.png
    └── st131_graphical_abstract_evidence_calibration.pdf
```

## How to reproduce a figure

Enter the relevant figure directory and run:

```bash
python make_graphical_abstract.py
```

The script regenerates the graphical abstract outputs in the same directory.

The SVG is the source-of-truth output. PNG and PDF files are generated from the SVG when the required converters are available.

For full SVG, PNG, and PDF generation, install:

```bash
python -m pip install Pillow CairoSVG
```

or, using conda:

```bash
conda install -c conda-forge pillow cairosvg
```

Some scripts include fallback behaviour for restricted computing environments. If optional packages or converters are unavailable, the script will still attempt to generate the SVG and will print instructions for enabling PNG/PDF export.

## Current graphical abstracts

### *Escherichia coli* ST131 sampling redundancy, 2026

Directory:

```text
Ecoli_ST131_sampling_redundancy_2026/
```

Associated manuscript:

**Sampling redundancy biases phylogenetic and temporal inference across four decades of drug-resistant *Escherichia coli* ST131 genomic surveillance**

## Licence

This repository is released under the MIT License.
