# Clinical bacterial genomics hub-and-spoke schematic

This directory contains reproducible code and rendered outputs for a reusable conceptual schematic of distributed genomic analysis for **cultured clinical bacterial isolates**.

The figure is intended for use in research proposals, presentations, reports, and scientific publications. It is **not a graphical abstract**.

## Purpose

The schematic illustrates a hub-and-spoke model in which diagnostic laboratories retain the speed and operational flexibility of local bacterial whole-genome sequencing, while PHF Science provides specialist genomic analysis, broader genomic context, shared methods, training, and quality assurance.

The central concept is:

**Local speed at the endpoint. Specialist resolution, shared methods, and network context at the hub.**

## Scope

The figure deliberately represents a narrow workflow:

**Cultured clinical bacterial isolates.**

It does not represent:

- metagenomic sequencing;
- culture-independent clinical sequencing;
- direct sequencing from uncultured clinical material;
- wastewater sequencing;
- viral genomic surveillance; or
- a claim that the depicted network is already a routine, nationally funded surveillance programme.

The schematic should therefore be interpreted as a reusable model for distributed analysis of cultured bacterial isolates, rather than as a general representation of all pathogen genomics.

## Figure structure

### Panel A: hub-and-spoke network

Diagnostic laboratories form the spokes of the network.

Each laboratory can generate genomic information locally from cultured bacterial isolates. PHF Science acts as the specialist genomics hub when higher-resolution analysis or broader genomic context is required.

The relationships between PHF Science and the diagnostic laboratories are shown using neutral grey bidirectional connections because the participating laboratory relationships are structurally equivalent.

The panel highlights four intended network-level benefits:

- faster local response;
- national context;
- shared capability; and
- greater resilience.

### Panel B: workflow within one spoke

The lower panel expands a single laboratory-to-hub relationship into seven conceptual steps:

1. **Culture** a clinical bacterial isolate.
2. **Sequence and screen** locally to obtain rapid genomic information.
3. **Escalate** sequence data and metadata when transmission is suspected.
4. **Resolve** the event using high-resolution phylogenomics.
5. **Contextualise** the result against relevant genomes.
6. **Return** an interpreted result to the diagnostic laboratory.
7. **Act locally** to support infection prevention and control or public health investigation.

The workflow is deliberately asymmetric in analytical depth. Rapid analysis occurs close to the point of action, while specialist high-resolution analysis is available through the hub when required.

## Wellington proof of concept

The green callout refers to a published neonatal intensive care unit investigation in Wellington involving *Klebsiella variicola*.

Within 48 hours of notification, clinical isolates had been subcultured and sequenced locally. Initial genomic results identified two previously unseen ST6385 isolates and raised suspicion of transmission. Subsequent high-resolution analysis at ESR confirmed the outbreak.

This example demonstrates the potential value of combining rapid local sequencing with specialist off-site analysis. It is **not** intended to imply that every organism, laboratory, or investigation will achieve the same turnaround time.

### Reference

White RT, Manning BJ, Bloomfield MG, et al. The rapid detection of a neonatal unit outbreak of a wild-type *Klebsiella variicola* using decentralized Oxford Nanopore sequencing. *Antimicrobial Resistance & Infection Control*. 2025;14:6. doi:10.1186/s13756-025-01529-2.

## Visual language

The figure uses a deliberately restrained visual hierarchy:

- **Blue** represents diagnostic laboratories and locally generated genomic data.
- **Orange** represents PHF Science and specialist genomic interpretation.
- **Green** represents demonstrated capability and local action.
- **Grey** represents structurally equivalent hub-and-spoke relationships.

Sentence case is used wherever practical to improve readability.

The layout is based on a fixed coordinate grid so that boxes, arrows, labels, and whitespace remain aligned between renders.

## Files

- `make_figure.py` - self-contained Python script used to generate the schematic.
- `CODE_WALKTHROUGH.md` - detailed, line-referenced guide to the plotting code.
- `clinical_bacterial_genomics_hub_spoke.svg` - editable vector output.
- `clinical_bacterial_genomics_hub_spoke.pdf` - publication-quality vector PDF.
- `clinical_bacterial_genomics_hub_spoke.png` - 300 dpi raster output.

The **Python script is the source of truth**. All rendered outputs are generated directly from the same Matplotlib figure.

## Reproducing the figure

From this directory, run:

```bash
python make_figure.py
```

A successful build reports:

```text
Text-overlap audit: PASS
Box-containment audit: PASS
```

and generates:

```text
clinical_bacterial_genomics_hub_spoke.svg
clinical_bacterial_genomics_hub_spoke.png
clinical_bacterial_genomics_hub_spoke.pdf
```

## Tested environment

The canonical repository build was generated using:

```text
Python:      3.10.14
Matplotlib:  3.10.8
Backend:     Agg
Font:        DejaVu Sans
Figure size: 17.4 x 10.7 cm
PNG:         300 dpi
```

The script uses Matplotlib's non-interactive `Agg` backend so that the figure can be regenerated on headless computing systems.

DejaVu Sans is used because it is distributed with Matplotlib and therefore avoids reliance on proprietary or locally installed system fonts.

## Automated layout checks

The script performs two checks before writing any output files.

### Text-overlap audit

The rendered bounding box of every visible text element is compared with every other text element.

If two text elements overlap, the script raises a `RuntimeError` and stops.

### Box-containment audit

Text associated with a visual container is checked against the rendered bounds of that container, including an additional internal safety margin.

If any assigned text extends outside its container, the script raises a `RuntimeError` and stops.

These checks are intended to detect layout changes caused by edits to wording, font metrics, package versions, or figure geometry before a defective figure is exported.

## Reuse

The schematic is designed to be reusable.

For a new application or presentation, the preferred approach is to modify `make_figure.py` and regenerate the outputs rather than editing the rendered PNG manually.

If wording, fonts, dimensions, or geometry are changed, the automated layout checks should be retained and rerun.

Any reuse should preserve the figure's scope. The model specifically concerns genomic analysis of **cultured clinical bacterial isolates**.

## Licence

MIT License.
