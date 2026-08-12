#!/usr/bin/env python3

###################################################################################
## AUTHOR: Rhys T. White                                                         ##
## AFFILIATION: New Zealand Institute for Public Health and Forensic Science     ##
## TITLE: Clinical bacterial genomics hub-and-spoke schematic                    ##
## FIGURE TYPE: Reusable conceptual schematic                                    ##
## SCOPE: Cultured clinical bacterial isolates                                   ##
## LICENSE: MIT                                                                  ##
###################################################################################

# SPDX-License-Identifier: MIT
#
# Copyright (c) 2026 Rhys Thomas White
#
# Permission is hereby granted, free of charge, to any person obtaining a copy
# of this software and associated documentation files (the "Software"), to deal
# in the Software without restriction, including without limitation the rights
# to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
# copies of the Software, and to permit persons to whom the Software is
# furnished to do so, subject to the following conditions:
#
# The above copyright notice and this permission notice shall be included in all
# copies or substantial portions of the Software.
#
# THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
# IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
# FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
# AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
# LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
# OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
# SOFTWARE.

"""
Supplementary code: reproducible conceptual schematic generator

Title
-----
Clinical bacterial genomics hub-and-spoke schematic.

Figure type
-----------
Reusable conceptual schematic.

Purpose
-------
This script recreates a hub-and-spoke model for distributed genomic analysis
of cultured clinical bacterial isolates.

The figure is intended for reuse in research proposals, presentations, reports,
and scientific publications. It is a conceptual schematic rather than a
graphical abstract.

Scope
-----
The workflow represented here is deliberately narrow:

    cultured clinical bacterial isolates

The figure does not represent metagenomic sequencing, culture-independent
diagnostics, wastewater sequencing, viral genomic surveillance, or direct
sequencing from uncultured clinical material.

It also does not imply that the depicted network is currently a routine,
nationally funded surveillance programme.

Visual narrative
----------------
Panel A shows the network architecture:

1. Diagnostic laboratories generate cultured bacterial isolates.
2. Local sequencing provides rapid genomic triage close to the point of action.
3. PHF Science provides specialist genomics capability when finer resolution
   or broader genomic context is required.
4. The relationships between diagnostic laboratories and PHF Science are
   structurally equivalent and are therefore shown using neutral grey arrows.
5. The Wellington callout provides an empirical proof-of-concept example.

Panel B expands one spoke of the network:

1. Culture a clinical bacterial isolate.
2. Sequence and perform a rapid local screen.
3. Escalate sequence data and metadata when transmission is suspected.
4. Resolve the event using high-resolution phylogenomics.
5. Contextualise the result against relevant genomes.
6. Return an interpreted result to the diagnostic laboratory.
7. Use the result to support local infection prevention and control or
   public-health investigation.

PHF Science also supports participating laboratories through shared methods,
training, and quality assurance.

Evidence basis
--------------
The Wellington proof point refers to the published investigation of a
Klebsiella variicola neonatal intensive care unit outbreak.

Within 48 hours of notification, clinical isolates had been subcultured and
sequenced locally. The initial genomic results identified two previously
unseen ST6385 isolates and raised suspicion of transmission. Subsequent
high-resolution analysis at ESR confirmed the outbreak.

Reference:

    White RT, et al. The rapid detection of a neonatal unit outbreak of a
    wild-type Klebsiella variicola using decentralized Oxford Nanopore
    sequencing. Antimicrobial Resistance & Infection Control. 2025;14:6.
    doi:10.1186/s13756-025-01529-2

The callout is an empirical proof-of-concept example. It is not intended as a
guarantee that every future organism, laboratory, or investigation will achieve
the same turnaround time.

Design logic
------------
The visual language is deliberately restrained:

    blue    diagnostic laboratories and locally generated genomic data
    orange  PHF Science and specialist genomic interpretation
    green   demonstrated capability and local action
    grey    structurally equivalent hub-and-spoke relationships

The figure is snapped to a fixed layout grid. Text, boxes, arrows, and
inter-panel spacing use explicit coordinates rather than automatic layout.

Sentence case is preferred over all-capital labels to improve readability.
Oxford commas are used in prose where appropriate.

Outputs
-------
Running this script writes:

    clinical_bacterial_genomics_hub_spoke.svg
    clinical_bacterial_genomics_hub_spoke.png
    clinical_bacterial_genomics_hub_spoke.pdf

The files are written into the same directory as this script.

Dependencies and reproducibility
--------------------------------
Required:

    Python
    Matplotlib

The script uses Matplotlib's non-interactive Agg backend so it can be run on
headless compute systems.

The canonical repository build uses DejaVu Sans because it ships with
Matplotlib and therefore avoids dependence on locally installed proprietary or
system fonts.

Repository build tested with:

    Python:      3.10.14
    Matplotlib:  3.10.8
    backend:     Agg
    font:        DejaVu Sans

Figure dimensions:

    width:   17.4 cm
    height:  10.7 cm

The PDF and SVG exports preserve vector elements. The PNG is exported at
300 dpi.

Layout validation
-----------------
Before any output is written, the script performs two automated layout checks:

1. Text-overlap audit
   Detects intersections between visible text bounding boxes.

2. Box-containment audit
   Confirms that text assigned to a visual container remains inside the
   container with an additional safety margin.

The script raises RuntimeError and stops without generating outputs if either
audit fails. This is intentional: changes in fonts, package versions, wording,
or geometry should not silently create publication-quality layout defects.

Reproduction
------------
Run:

    python make_figure.py

Successful execution should report:

    Text-overlap audit: PASS
    Box-containment audit: PASS

followed by the generated output paths and a reproducibility manifest.

License
-------
This code is released under the MIT License.
"""

from pathlib import Path
import platform

import matplotlib
matplotlib.use("Agg")

import matplotlib as mpl
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Circle
from matplotlib.transforms import Bbox


# ---------------------------------------------------------------------
# Output directory
# ---------------------------------------------------------------------

HERE = Path(__file__).resolve().parent

FIGURE_BASENAME = "clinical_bacterial_genomics_hub_spoke"

TESTED_WITH = {
    "Python": "3.10.14",
    "Matplotlib": "3.10.8",
    "backend": "Agg",
    "font": "DejaVu Sans",
}

FIGURE_WIDTH_CM = 17.4
FIGURE_HEIGHT_CM = 10.7
PNG_DPI = 300


# ---------------------------------------------------------------------
# Figure settings
# ---------------------------------------------------------------------

CM = 1 / 2.54

mpl.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 8.2,
    "pdf.fonttype": 42,
    "ps.fonttype": 42,
    "svg.fonttype": "none",
})

fig = plt.figure(
    figsize=(FIGURE_WIDTH_CM * CM, FIGURE_HEIGHT_CM * CM),
    facecolor="white",
)

ax = fig.add_axes([0, 0, 1, 1])
ax.set_xlim(0, 174)
ax.set_ylim(0, 107)
ax.axis("off")


# ---------------------------------------------------------------------
# Palette
# ---------------------------------------------------------------------

BLUE = "#236FA8"
ORANGE = "#D96C0B"
GREEN = "#2F8F4E"

TEXT = "#151515"
GREY = "#707070"
MID = "#A7A7A7"
LIGHT = "#E7E7E7"

BLUE_TINT = "#F5F9FC"
ORANGE_TINT = "#FDF8F3"
GREEN_TINT = "#F4FAF6"


boxed_text = []


# ---------------------------------------------------------------------
# Drawing helpers
# ---------------------------------------------------------------------

def rounded_box(
    x,
    y,
    width,
    height,
    edge,
    linewidth=1.1,
    radius=2.2,
    face="white",
):
    patch = FancyBboxPatch(
        (x, y),
        width,
        height,
        boxstyle=f"round,pad=0,rounding_size={radius}",
        linewidth=linewidth,
        edgecolor=edge,
        facecolor=face,
        zorder=2,
    )
    ax.add_patch(patch)
    return patch


def arrow(
    x1,
    y1,
    x2,
    y2,
    colour,
    linewidth=1.2,
    style="-|>",
    scale=8.5,
):
    patch = FancyArrowPatch(
        (x1, y1),
        (x2, y2),
        arrowstyle=style,
        mutation_scale=scale,
        linewidth=linewidth,
        color=colour,
        shrinkA=0,
        shrinkB=0,
        zorder=1,
    )
    ax.add_patch(patch)
    return patch


def text(
    x,
    y,
    label,
    size=8.2,
    weight="normal",
    colour=TEXT,
    ha="left",
    va="center",
):
    return ax.text(
        x,
        y,
        label,
        fontsize=size,
        fontweight=weight,
        color=colour,
        ha=ha,
        va=va,
    )


def step_row(
    number_x,
    text_x,
    centre_y,
    number,
    heading,
    detail,
    accent,
):
    circle = Circle(
        (number_x, centre_y),
        2.1,
        edgecolor=accent,
        facecolor="white",
        linewidth=1.0,
        zorder=4,
    )
    ax.add_patch(circle)

    number_text = text(
        number_x,
        centre_y,
        str(number),
        size=7.2,
        weight="bold",
        colour=accent,
        ha="center",
    )

    heading_text = text(
        text_x,
        centre_y + 1.15,
        heading,
        size=8.0,
        weight="bold",
    )

    detail_text = text(
        text_x,
        centre_y - 1.30,
        detail,
        size=6.9,
        colour=GREY,
    )

    return [
        number_text,
        heading_text,
        detail_text,
    ]


# =====================================================================
# Panel A
# =====================================================================

text(8, 101.0, "A", size=10.8, weight="bold")
text(
    14,
    101.0,
    "Hub-and-spoke network",
    size=10.4,
    weight="bold",
)


# ---------------------------------------------------------------------
# Wellington proof point
# ---------------------------------------------------------------------

proof = rounded_box(
    104,
    90.8,
    62,
    12.0,
    GREEN,
    linewidth=1.0,
    radius=2.1,
    face=GREEN_TINT,
)

proof_text = [
    text(
        108,
        100.0,
        "Proven in Wellington",
        size=8.0,
        weight="bold",
        colour=GREEN,
    ),
    text(
        108,
        96.9,
        "Outbreak signal within 48 h",
        size=7.2,
    ),
    text(
        108,
        93.9,
        "with only two known cases",
        size=7.2,
    ),
]

boxed_text.append((proof, proof_text))


# ---------------------------------------------------------------------
# Diagnostic laboratory nodes
# ---------------------------------------------------------------------

NODE_WIDTH = 32
NODE_HEIGHT = 11

LEFT_X = 10
RIGHT_X = 132

TOP_Y = 75.5
BOTTOM_Y = 55.5


def diagnostic_node(x, y, focal=False):

    patch = rounded_box(
        x,
        y,
        NODE_WIDTH,
        NODE_HEIGHT,
        BLUE,
        linewidth=1.45 if focal else 1.0,
        radius=2.3,
        face=BLUE_TINT if focal else "white",
    )

    labels = [
        text(
            x + NODE_WIDTH / 2,
            y + 6.8,
            "Diagnostic lab",
            size=8.7,
            weight="bold",
            colour=BLUE,
            ha="center",
        ),
        text(
            x + NODE_WIDTH / 2,
            y + 3.0,
            "cultured bacterial isolates",
            size=6.2,
            colour=GREY,
            ha="center",
        ),
    ]

    boxed_text.append((patch, labels))


diagnostic_node(LEFT_X, TOP_Y, focal=True)
diagnostic_node(LEFT_X, BOTTOM_Y)
diagnostic_node(RIGHT_X, TOP_Y)
diagnostic_node(RIGHT_X, BOTTOM_Y)


# ---------------------------------------------------------------------
# PHF Science hub
# ---------------------------------------------------------------------

HUB_X = 66
HUB_Y = 61.5
HUB_WIDTH = 42
HUB_HEIGHT = 22.5

hub = rounded_box(
    HUB_X,
    HUB_Y,
    HUB_WIDTH,
    HUB_HEIGHT,
    ORANGE,
    linewidth=1.55,
    radius=3.0,
    face=ORANGE_TINT,
)

hub_text = [
    text(
        HUB_X + HUB_WIDTH / 2,
        HUB_Y + 15.8,
        "PHF Science",
        size=11.4,
        weight="bold",
        colour=ORANGE,
        ha="center",
    ),
    text(
        HUB_X + HUB_WIDTH / 2,
        HUB_Y + 10.9,
        "specialist genomics hub",
        size=7.8,
        colour=GREY,
        ha="center",
    ),
    text(
        HUB_X + HUB_WIDTH / 2,
        HUB_Y + 5.7,
        "high-resolution analysis",
        size=8.1,
        weight="bold",
        ha="center",
    ),
]

boxed_text.append((hub, hub_text))


# ---------------------------------------------------------------------
# Hub-and-spoke connections
#
# All arrows are neutral grey because the four diagnostic laboratory
# relationships are structurally equivalent.
# ---------------------------------------------------------------------

arrow(
    LEFT_X + NODE_WIDTH,
    TOP_Y + 5.5,
    HUB_X,
    HUB_Y + 16.0,
    MID,
    linewidth=1.0,
    style="<|-|>",
    scale=7.8,
)

arrow(
    LEFT_X + NODE_WIDTH,
    BOTTOM_Y + 5.5,
    HUB_X,
    HUB_Y + 6.5,
    MID,
    linewidth=0.9,
    style="<|-|>",
    scale=7.4,
)

arrow(
    HUB_X + HUB_WIDTH,
    HUB_Y + 16.0,
    RIGHT_X,
    TOP_Y + 5.5,
    MID,
    linewidth=0.9,
    style="<|-|>",
    scale=7.4,
)

arrow(
    HUB_X + HUB_WIDTH,
    HUB_Y + 6.5,
    RIGHT_X,
    BOTTOM_Y + 5.5,
    MID,
    linewidth=0.9,
    style="<|-|>",
    scale=7.4,
)


# ---------------------------------------------------------------------
# Network proposition
# ---------------------------------------------------------------------

text(
    87,
    49.3,
    (
        "Local speed at the endpoint. Specialist resolution, "
        "shared methods, and network context at the hub."
    ),
    size=7.8,
    colour=GREY,
    ha="center",
)

ax.plot(
    [8, 166],
    [44.3, 44.3],
    color=LIGHT,
    linewidth=0.8,
)


# =====================================================================
# Panel B
# =====================================================================

text(8, 40.2, "B", size=10.8, weight="bold")

text(
    14,
    40.2,
    "Workflow for cultured clinical bacterial isolates",
    size=10.0,
    weight="bold",
)


# ---------------------------------------------------------------------
# Workflow grid
# ---------------------------------------------------------------------

LAB_X = 8
LAB_WIDTH = 55

GUTTER_LEFT = 69
GUTTER_RIGHT = 105

PHF_X = 111
PHF_WIDTH = 55

BOX_Y = 12.0
BOX_HEIGHT = 24.0


# ---------------------------------------------------------------------
# Diagnostic laboratory workflow
# ---------------------------------------------------------------------

lab_box = rounded_box(
    LAB_X,
    BOX_Y,
    LAB_WIDTH,
    BOX_HEIGHT,
    BLUE,
    linewidth=1.25,
    radius=2.4,
    face=BLUE_TINT,
)

lab_text = [
    text(
        LAB_X + 5,
        BOX_Y + 20.5,
        "Diagnostic lab",
        size=9.0,
        weight="bold",
        colour=BLUE,
    )
]

lab_text += step_row(
    LAB_X + 7,
    LAB_X + 13,
    BOX_Y + 15.2,
    1,
    "Culture",
    "clinical bacterial isolate",
    BLUE,
)

lab_text += step_row(
    LAB_X + 7,
    LAB_X + 13,
    BOX_Y + 9.6,
    2,
    "Sequence and screen",
    "rapid local analysis",
    BLUE,
)

lab_text += step_row(
    LAB_X + 7,
    LAB_X + 13,
    BOX_Y + 4.0,
    3,
    "Escalate",
    "suspected transmission",
    BLUE,
)

boxed_text.append((lab_box, lab_text))


# ---------------------------------------------------------------------
# PHF Science workflow
# ---------------------------------------------------------------------

phf_box = rounded_box(
    PHF_X,
    BOX_Y,
    PHF_WIDTH,
    BOX_HEIGHT,
    ORANGE,
    linewidth=1.25,
    radius=2.4,
    face=ORANGE_TINT,
)

phf_text = [
    text(
        PHF_X + 5,
        BOX_Y + 20.5,
        "PHF Science",
        size=9.0,
        weight="bold",
        colour=ORANGE,
    )
]

phf_text += step_row(
    PHF_X + 7,
    PHF_X + 13,
    BOX_Y + 15.2,
    4,
    "Resolve",
    "high-resolution phylogenomics",
    ORANGE,
)

phf_text += step_row(
    PHF_X + 7,
    PHF_X + 13,
    BOX_Y + 9.6,
    5,
    "Contextualise",
    "compare relevant genomes",
    ORANGE,
)

phf_text += step_row(
    PHF_X + 7,
    PHF_X + 13,
    BOX_Y + 4.0,
    6,
    "Return",
    "interpreted result",
    ORANGE,
)

boxed_text.append((phf_box, phf_text))


# ---------------------------------------------------------------------
# Data exchange
# ---------------------------------------------------------------------

DATA_Y = 28.0
RETURN_Y = 19.7

arrow(
    GUTTER_LEFT,
    DATA_Y,
    GUTTER_RIGHT,
    DATA_Y,
    BLUE,
    linewidth=1.6,
    scale=9.5,
)

text(
    (GUTTER_LEFT + GUTTER_RIGHT) / 2,
    DATA_Y + 3.2,
    "sequence data + metadata",
    size=7.5,
    weight="bold",
    colour=BLUE,
    ha="center",
)

arrow(
    GUTTER_RIGHT,
    RETURN_Y,
    GUTTER_LEFT,
    RETURN_Y,
    ORANGE,
    linewidth=1.6,
    scale=9.5,
)

text(
    (GUTTER_LEFT + GUTTER_RIGHT) / 2,
    RETURN_Y - 3.2,
    "interpretation + context",
    size=7.5,
    weight="bold",
    colour=ORANGE,
    ha="center",
)


# ---------------------------------------------------------------------
# Local action
# ---------------------------------------------------------------------

action = rounded_box(
    8,
    5.4,
    158,
    4.8,
    GREEN,
    linewidth=1.0,
    radius=1.8,
    face=GREEN_TINT,
)

action_text = text(
    87,
    7.8,
    (
        "Act locally  •  IPC or public health investigation  •  "
        "confirm or exclude transmission, and target response"
    ),
    size=6.9,
    weight="bold",
    colour=GREEN,
    ha="center",
)

boxed_text.append((action, [action_text]))


# ---------------------------------------------------------------------
# Network benefits
# ---------------------------------------------------------------------

benefits = [
    (28, "Faster local response"),
    (69, "National context"),
    (110, "Shared capability"),
    (150, "Greater resilience"),
]

for x, label in benefits:
    text(
        x,
        2.1,
        label,
        size=7.35,
        weight="bold",
        ha="center",
    )


# =====================================================================
# Layout validation
# =====================================================================

fig.canvas.draw()
renderer = fig.canvas.get_renderer()


# ---------------------------------------------------------------------
# Text-to-text overlap audit
# ---------------------------------------------------------------------

all_text = [
    item
    for item in ax.texts
    if item.get_visible()
]

overlaps = []

for i, first in enumerate(all_text):

    first_box = first.get_window_extent(renderer=renderer)

    for second in all_text[i + 1:]:

        second_box = second.get_window_extent(renderer=renderer)

        intersection = Bbox.intersection(
            first_box,
            second_box,
        )

        if (
            intersection is not None
            and intersection.width > 1
            and intersection.height > 1
        ):
            overlaps.append(
                (
                    first.get_text(),
                    second.get_text(),
                )
            )


# ---------------------------------------------------------------------
# Text containment audit
# ---------------------------------------------------------------------

containment_failures = []

for patch, labels in boxed_text:

    x = patch.get_x()
    y = patch.get_y()

    width = patch.get_width()
    height = patch.get_height()

    lower_left = ax.transData.transform(
        (x, y)
    )

    upper_right = ax.transData.transform(
        (x + width, y + height)
    )

    safe_box = Bbox.from_extents(
        lower_left[0] + 3,
        lower_left[1] + 3,
        upper_right[0] - 3,
        upper_right[1] - 3,
    )

    for label in labels:

        label_box = label.get_window_extent(
            renderer=renderer
        )

        contained = (
            label_box.x0 >= safe_box.x0
            and label_box.x1 <= safe_box.x1
            and label_box.y0 >= safe_box.y0
            and label_box.y1 <= safe_box.y1
        )

        if not contained:
            containment_failures.append(
                label.get_text()
            )


# ---------------------------------------------------------------------
# Fail loudly if layout changes unexpectedly
# ---------------------------------------------------------------------

if overlaps:
    raise RuntimeError(
        "Text-overlap audit failed:\n"
        + "\n".join(
            f"  {first!r} overlaps {second!r}"
            for first, second in overlaps
        )
    )

if containment_failures:
    raise RuntimeError(
        "Box-containment audit failed:\n"
        + "\n".join(
            f"  {label!r}"
            for label in containment_failures
        )
    )


print("Text-overlap audit: PASS")
print("Box-containment audit: PASS")


# =====================================================================
# Export
# =====================================================================

png_path = HERE / "clinical_bacterial_genomics_hub_spoke.png"
svg_path = HERE / "clinical_bacterial_genomics_hub_spoke.svg"
pdf_path = HERE / "clinical_bacterial_genomics_hub_spoke.pdf"

fig.savefig(
    png_path,
    dpi=PNG_DPI,
    bbox_inches=None,
    pad_inches=0,
    facecolor="white",
)

fig.savefig(
    svg_path,
    bbox_inches=None,
    pad_inches=0,
    facecolor="white",
)

fig.savefig(
    pdf_path,
    bbox_inches=None,
    pad_inches=0,
    facecolor="white",
)

plt.close(fig)

print(f"PNG: {png_path}")
print(f"SVG: {svg_path}")
print(f"PDF: {pdf_path}")

print()
print("Reproducibility manifest")
print("------------------------")
print(f"Python: {platform.python_version()}")
print(f"Matplotlib: {mpl.__version__}")
print(f"Backend: {matplotlib.get_backend()}")
print(f"Font: {mpl.rcParams['font.family'][0]}")
print(
    f"Figure size: {FIGURE_WIDTH_CM:.1f} × "
    f"{FIGURE_HEIGHT_CM:.1f} cm"
)
print(f"PNG resolution: {PNG_DPI} dpi")
print("Outputs:")
print(f"  {svg_path.name}")
print(f"  {png_path.name}")
print(f"  {pdf_path.name}")
