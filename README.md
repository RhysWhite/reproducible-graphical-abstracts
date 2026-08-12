# Reproducible scientific figures

This repository contains reproducible code, source files, and rendered outputs for scientific figures created for publications, research proposals, presentations, and related scientific communication.

The repository includes more than one figure type. Figures are therefore organised by purpose rather than treating every visual as a graphical abstract.

## Repository structure

```text
reproducible-scientific-figures/
├── README.md
├── LICENSE
├── graphical_abstracts/
│   └── Ecoli_ST131_sampling_redundancy_2026/
│       ├── README.md
│       ├── make_graphical_abstract.py
│       ├── st131_graphical_abstract_evidence_calibration.svg
│       ├── st131_graphical_abstract_evidence_calibration.png
│       └── st131_graphical_abstract_evidence_calibration.pdf
└── schematics/
    └── clinical_bacterial_genomics_hub_spoke/
        ├── README.md
        ├── CODE_WALKTHROUGH.md
        ├── make_figure.py
        ├── clinical_bacterial_genomics_hub_spoke.svg
        ├── clinical_bacterial_genomics_hub_spoke.png
        └── clinical_bacterial_genomics_hub_spoke.pdf
```

## Figure categories

### Graphical abstracts

The `graphical_abstracts/` directory contains figures designed specifically to summarise the central message or analytical framework of a manuscript.

Current graphical abstracts:

- ***Escherichia coli* ST131 sampling redundancy, 2026**
  - associated manuscript: *Sampling redundancy biases phylogenetic and temporal inference across four decades of drug-resistant Escherichia coli ST131 genomic surveillance*;
  - directory: `graphical_abstracts/Ecoli_ST131_sampling_redundancy_2026/`.

### Schematics

The `schematics/` directory contains reusable conceptual, workflow, or system figures that are not tied to the graphical-abstract format.

Current schematics:

- **Clinical bacterial genomics hub-and-spoke model**
  - conceptual model for distributed genomic analysis of cultured clinical bacterial isolates;
  - shows rapid local sequencing, specialist PHF Science analysis, bidirectional data and interpretation flow, and local action;
  - directory: `schematics/clinical_bacterial_genomics_hub_spoke/`.

## Reproducing figures

Each figure directory contains its own README describing the figure, dependencies, outputs, and reproduction instructions.

Enter the relevant directory and run its source script. For example:

```bash
cd schematics/clinical_bacterial_genomics_hub_spoke
python make_figure.py
```

or:

```bash
cd graphical_abstracts/Ecoli_ST131_sampling_redundancy_2026
python make_graphical_abstract.py
```

Dependencies and output-generation methods can differ between figures, so the README and embedded documentation within each figure directory should be treated as authoritative for that figure.

## Reproducibility

Where practical, figure directories retain:

- the code used to construct the figure;
- vector and raster outputs;
- the software environment or tested package versions;
- explanatory documentation;
- provenance for data or evidence represented in the figure; and
- validation checks intended to detect layout or rendering problems.

The aim is to preserve both the final visual and the reasoning required to reproduce or adapt it.

## Reuse

Figures may be adapted for later publications, proposals, reports, or presentations where scientifically appropriate.

The preferred approach is to modify the reproducible source code and regenerate the outputs rather than manually altering the rendered image.

Any scientific scope, evidence limitations, or interpretation constraints documented within an individual figure directory should be preserved when that figure is reused.

## Licence

This repository is released under the MIT License.
