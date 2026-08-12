###################################################################################
## AUTHOR: Rhys T. White                                                         ##
## AFFILIATION: New Zealand Institute for Public Health and Forensic Science     ##
## TITLE: Reproducible Graphical Abstract for Escherichia coli ST131             ##
## MANUSCRIPT: Sampling redundancy biases ST131 genomic surveillance inference   ##
## TARGET JOURNAL: Drug Resistance Updates                                       ##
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
Supplementary code: reproducible graphical abstract generator

Manuscript
----------
Sampling redundancy biases phylogenetic and temporal inference across four
decades of drug-resistant Escherichia coli ST131 genomic surveillance.

Target journal
--------------
Drug Resistance Updates.

Purpose
-------
This script recreates the finalized graphical abstract:

    Escherichia coli ST131: from genome volume to evidence calibration

The graphical abstract is deliberately translational rather than genomics-heavy.
It summarizes the manuscript's central message: large public ST131 genome
archives are structured records of surveillance activity and must be calibrated
before they are used to infer AMR emergence, expansion, or risk.

Visual narrative
----------------
1. Problem:
   Public ST131 genome archives are large but highly redundant.

2. Framework:
   Sampling-aware analysis calibrates the dataset before inference.

3. Interpretation:
   Some AMR-surveillance conclusions are robust after calibration, whereas
   finer timing and apparent lineage dominance require caution.

Outputs
-------
Running this script writes the following files:

    st131_graphical_abstract_evidence_calibration.svg
    st131_graphical_abstract_evidence_calibration.png
    st131_graphical_abstract_evidence_calibration.pdf
    make_graphical_abstract.py

Reproducibility notes
---------------------
- The SVG is the source of truth.
- The SVG is generated using the Python standard library.
- PNG and PDF outputs are rendered from the same SVG when CairoSVG,
  rsvg-convert, or Inkscape is available.
- Text wrapping uses Pillow/DejaVu Sans font metrics when Pillow is available;
  otherwise, the script uses an embedded deterministic text-width estimator.
- The title italicizes "Escherichia coli" using SVG <tspan> styling.
- The left-panel grid represents all 409 HC50 groups, with two highlighted to
  show the dominance of two public-genome clusters.

Dependencies and reproducibility
--------------------------------
This script is self-documenting: the tested package versions, recommended
installation commands, and reproducibility manifest logic are embedded below.

Required Python packages:
    none beyond the Python standard library for SVG output

Optional, recommended for font-metric text wrapping:
    Pillow

Recommended for PNG/PDF export:
    CairoSVG

CairoSVG dependencies commonly installed automatically:
    cairocffi
    cssselect2
    tinycss2
    defusedxml

Alternative command-line converters supported if CairoSVG is unavailable:
    rsvg-convert
    inkscape

System font:
    DejaVu Sans, usually available at
    /usr/share/fonts/truetype/dejavu/

Tested with:
    Python:     3.13.5
    Pillow:     12.2.0
    CairoSVG:   2.8.2
    cairocffi:  1.7.1
    cssselect2: 0.9.0
    tinycss2:   1.5.1
    defusedxml: 0.7.1

Recommended installation for full SVG/PNG/PDF export:
    python -m pip install Pillow CairoSVG

Minimal standard-library use:
    python make_graphical_abstract.py

With only the Python standard library, the script writes the SVG and uses an
embedded deterministic text-width estimator. Installing Pillow gives
font-metric text wrapping; installing CairoSVG enables PNG/PDF export.

On conda-based systems:
    conda install -c conda-forge pillow cairosvg

When run, the script prints a reproducibility manifest to the terminal,
including detected package versions and generated output files. No separate
requirements file or manifest file is required.

License
-------
This supplementary code is released under the MIT License. See the license
notice below.
"""


from pathlib import Path
from xml.sax.saxutils import escape
import importlib.metadata as importlib_metadata
import platform
import shutil
import subprocess
import sys

# ---------------------------------------------------------------------------
# Dependency checks and reproducibility metadata
# ---------------------------------------------------------------------------
# The SVG can be generated with the Python standard library alone.
# Pillow is optional and used for font-metric text wrapping when available.
# CairoSVG is optional and used for PNG/PDF export when available.
REQUIRED_PACKAGES = {}

RECOMMENDED_PACKAGES = {
    "Pillow": "PIL",
    "CairoSVG": "cairosvg",
}

OPTIONAL_REPORTED_PACKAGES = [
    "cairocffi",
    "cssselect2",
    "tinycss2",
    "defusedxml",
]

# Tested package versions are embedded here so the script is self-contained.
# These are not hard requirements; they are the versions used to generate the
# submitted graphical abstract and are printed in the reproducibility manifest.
TESTED_WITH = {
    "Python": "3.13.5",
    "Pillow": "12.2.0",
    "CairoSVG": "2.8.2",
    "cairocffi": "1.7.1",
    "cssselect2": "0.9.0",
    "tinycss2": "1.5.1",
    "defusedxml": "0.7.1",
}

RECOMMENDED_INSTALLATION = {
    "pip": "python -m pip install Pillow CairoSVG",
    "conda": "conda install -c conda-forge pillow cairosvg",
}


def _package_version(distribution_name):
    """Return installed package version, or a readable fallback string."""
    try:
        return importlib_metadata.version(distribution_name)
    except importlib_metadata.PackageNotFoundError:
        return "not installed"


def _check_required_packages():
    """Check required packages.

    There are no non-standard-library requirements for SVG generation. This
    function is retained so the script structure remains explicit and auditable.
    """
    return None


def _runtime_versions():
    """Collect Python, package, and converter versions used for this run."""
    versions = {
        "Python": platform.python_version(),
        "Platform": platform.platform(),
    }

    for distribution_name in REQUIRED_PACKAGES:
        versions[distribution_name] = _package_version(distribution_name)

    for distribution_name in RECOMMENDED_PACKAGES:
        versions[distribution_name] = _package_version(distribution_name)

    for distribution_name in OPTIONAL_REPORTED_PACKAGES:
        versions[distribution_name] = _package_version(distribution_name)

    versions["rsvg-convert"] = shutil.which("rsvg-convert") or "not found"
    versions["inkscape"] = shutil.which("inkscape") or "not found"

    return versions


def _import_optional_cairosvg():
    """Return the CairoSVG module if available; otherwise return None."""
    try:
        import cairosvg
        return cairosvg
    except ModuleNotFoundError:
        return None


def _run_command(command):
    """Run a command-line converter and return True if it succeeds."""
    try:
        subprocess.run(command, check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        return True
    except (FileNotFoundError, subprocess.CalledProcessError):
        return False


def _render_png_pdf_from_svg(svg_path, png_path, pdf_path):
    """Render PNG/PDF from SVG using the best available converter.

    Preferred:
        1. CairoSVG Python package
        2. rsvg-convert command-line tool
        3. Inkscape command-line tool

    If no converter is available, the SVG remains the exact source-of-truth
    output and the function returns a clear status message.
    """
    cairosvg = _import_optional_cairosvg()

    if cairosvg is not None:
        cairosvg.svg2png(
            url=str(svg_path),
            write_to=str(png_path),
            output_width=2400,
            output_height=1440,
        )
        cairosvg.svg2pdf(url=str(svg_path), write_to=str(pdf_path))
        return "PNG and PDF rendered with CairoSVG."

    rsvg_convert = shutil.which("rsvg-convert")
    if rsvg_convert:
        png_ok = _run_command([
            rsvg_convert,
            "-w", "2400",
            "-h", "1440",
            "-f", "png",
            "-o", str(png_path),
            str(svg_path),
        ])
        pdf_ok = _run_command([
            rsvg_convert,
            "-f", "pdf",
            "-o", str(pdf_path),
            str(svg_path),
        ])
        if png_ok and pdf_ok:
            return "PNG and PDF rendered with rsvg-convert."

    inkscape = shutil.which("inkscape")
    if inkscape:
        png_ok = _run_command([
            inkscape,
            str(svg_path),
            "--export-type=png",
            f"--export-filename={png_path}",
            "-w", "2400",
        ])
        pdf_ok = _run_command([
            inkscape,
            str(svg_path),
            "--export-type=pdf",
            f"--export-filename={pdf_path}",
        ])
        if png_ok and pdf_ok:
            return "PNG and PDF rendered with Inkscape."

    return (
        "SVG created, but PNG/PDF were not rendered because CairoSVG, "
        "rsvg-convert, and Inkscape were not available. Install conversion "
        "support with: python -m pip install Pillow CairoSVG"
    )


def _build_reproducibility_manifest(output_files, conversion_status):
    """Build a reproducibility manifest string for terminal output."""
    versions = _runtime_versions()

    lines = [
        "Reproducibility manifest",
        "========================",
        "",
        "Figure:",
        "  Escherichia coli ST131: from genome volume to evidence calibration",
        "",
        "Manuscript:",
        "  Sampling redundancy biases phylogenetic and temporal inference across",
        "  four decades of drug-resistant Escherichia coli ST131 genomic surveillance",
        "",
        "Recommended installation:",
        f"  pip:   {RECOMMENDED_INSTALLATION['pip']}",
        f"  conda: {RECOMMENDED_INSTALLATION['conda']}",
        "",
        "Tested package versions:",
    ]

    for key, value in TESTED_WITH.items():
        lines.append(f"  {key}: {value}")

    lines.extend(["", "Detected runtime versions:"])
    for key, value in versions.items():
        lines.append(f"  {key}: {value}")

    lines.extend(
        [
            "",
            "Conversion status:",
            f"  {conversion_status}",
            "",
            "Generated files:",
        ]
    )

    for path in output_files:
        if path.exists():
            lines.append(f"  {path.name}")
        else:
            lines.append(f"  {path.name} [not generated]")

    lines.extend(
        [
            "",
            "Notes:",
            "  The SVG is the source of truth.",
            "  PNG and PDF are rendered from the SVG when a converter is available.",
            "  Text wrapping uses Pillow/DejaVu Sans metrics when Pillow is available.",
            "  If Pillow is unavailable, embedded deterministic text-width estimates are used.",
            "  No separate requirements file or manifest file is required.",
            "",
        ]
    )

    return "\n".join(lines)


_check_required_packages()

try:
    from PIL import ImageFont
    PILLOW_AVAILABLE = True
except ModuleNotFoundError:
    ImageFont = None
    PILLOW_AVAILABLE = False

# ---------------------------------------------------------------------------
# Output paths
# ---------------------------------------------------------------------------
# The prefix is intentionally kept stable so the script recreates the exact
# finalized graphical abstract files. Change only out_dir if you want the same
# files written somewhere else.
# ---------- paths ----------
out_dir = Path(__file__).resolve().parent
out_dir.mkdir(parents=True, exist_ok=True)
prefix = 'st131_graphical_abstract_evidence_calibration'
svg_path = out_dir / f'{prefix}.svg'
png_path = out_dir / f'{prefix}.png'
pdf_path = out_dir / f'{prefix}.pdf'
py_path  = out_dir / Path(__file__).name

# ---------------------------------------------------------------------------
# Canvas
# ---------------------------------------------------------------------------
# 1800 x 1080 gives a clean 5:3 landscape composition. The PNG export below is
# rendered at 2400 x 1440 for higher-resolution review/submission handling.
# ---------- canvas ----------
W, H = 1800, 1080

# ---------- fonts ----------
FONT_REG = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
FONT_BOLD = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'

# ---------------------------------------------------------------------------
# Colour palette
# ---------------------------------------------------------------------------
# This is a colour-blind-conscious palette using high-contrast scientific figure
# colours:
#   - NAVY: overall structure, main callouts, trust/authority
#   - TEAL/BLUE: calibration and analytic workflow
#   - GREEN: conclusions supported after calibration
#   - VERMILLION/ORANGE: conclusions needing caution
#
# The palette avoids relying on red/green contrast alone; labels and spatial
# grouping carry the interpretation even without colour perception.
# ---------- palette ----------
BG = '#FFFFFF'
NAVY = '#004B73'
TEAL = '#0072B2'
TEAL_DARK = '#005B8E'
TEAL_SOFT = '#EAF4FB'
GREEN = '#009E73'
GREEN_SOFT = '#EAF7F2'
AMBER = '#D55E00'
AMBER_SOFT = '#FFF2E8'
SLATE = '#425A6B'
MUTED = '#667A89'
TEXT = '#133040'
BORDER = '#D6E2EA'
PANEL = '#FAFCFD'
SHADOW = '#EEF3F6'
BAR_BG = '#DCE7EE'
BAR_LIGHT = '#8FC7D9'

# ---------------------------------------------------------------------------
# Figure text
# ---------------------------------------------------------------------------
# Keeping all wording in one dictionary makes the graphic easy to edit without
# hunting through coordinate code. The values below are the finalized wording.
# ---------- content ----------
CONTENT = {
    'title': 'Escherichia coli ST131: from genome volume to evidence calibration',
    'subtitle': 'Sampling-aware genomics distinguishes robust AMR signals from archive-driven artefacts',
    'topline': 'A framework for interpreting large public ST131 genome collections',
    'p1_title': '1 | The archive is not the population',
    'p2_title': '2 | Calibrate the dataset',
    'p3_title': '3 | AMR surveillance consequence',
    'cards': [
        ('16,713', 'public ST131 genomes'),
        ('409', 'HC50 groups'),
        ('85.2%', 'of genomes in just 2 groups')
    ],
    'archive_caption': 'Only 2 of 409 HC50 groups dominate the public archive, showing how a few oversampled groups can shape the apparent population.',
    'steps': [
        ('Audit redundancy', 'Measure how strongly the archive is dominated by repeated sampling of a few groups.'),
        ('Partition clades', 'Analyse Clades A, B, and C separately instead of forcing one ST131-wide timeline.'),
        ('Mask recombination', 'Reduce phylogenetic distortion from non-clonal signal in the core genome.'),
        ('Stress-test timing', 'Use diversity-guided subsampling to identify which conclusions remain stable.')
    ],
    'supported_title': 'Supported after calibration',
    'supported': [
        'Major clade structure',
        'Clade-specific timelines',
        'Late-1980s/early-1990s emergence of FQ-resistant Clade C',
        'Later expansion of already resistant sublineages'
    ],
    'caution_title': 'Needs caution',
    'caution': [
        'Fine node dates',
        'Skyline detail',
        'Local substructure',
        'Archive counts as a proxy for prevalence'
    ],
    'synthesis_label': 'Main message',
    'synthesis': 'Redundancy-aware analysis strengthens the broad evolutionary signal, but shows that finer timing and apparent lineage dominance are shaped by archive composition.',
    'public_health_label': 'AMR surveillance implication',
    'public_health': 'For AMR surveillance, representativeness must be measured, not assumed.',
    'banner_main': 'Treat public AMR genome collections as structured evidence, not population samples.',
    'banner_sub': 'Audit redundancy, preserve missing diversity, and match dataset design to the evolutionary question.'
}

# ---------------------------------------------------------------------------
# Text measurement and wrapping
# ---------------------------------------------------------------------------
# SVG text does not automatically wrap. These helper functions use PIL font
# metrics to wrap each phrase before inserting it into the SVG. This prevents
# text spilling outside boxes when the figure is regenerated.
# ---------- text fitting ----------
# Approximate DejaVu Sans character widths, expressed as a fraction of font size.
# Used only when Pillow is unavailable. This keeps SVG generation possible on
# restricted systems where users cannot install Python packages.
_NARROW_CHARS = set(".,;:!|ilI'` ")
_WIDE_CHARS = set("MW@#%&")
_DIGIT_CHARS = set("0123456789")
_UPPER_CHARS = set("ABCDEFGHIJKLMNOPQRSTUVWXYZ")
_LOWER_CHARS = set("abcdefghijklmnopqrstuvwxyz")


def _fallback_text_width(txt, size, bold=False):
    """Estimate text width using deterministic built-in character metrics."""
    width = 0.0
    for char in str(txt):
        if char in _NARROW_CHARS:
            width += 0.34 * size
        elif char in _WIDE_CHARS:
            width += 0.92 * size
        elif char in _DIGIT_CHARS:
            width += 0.62 * size
        elif char in _UPPER_CHARS:
            width += 0.68 * size
        elif char in _LOWER_CHARS:
            width += 0.55 * size
        elif char in "-–—→/()[]":
            width += 0.48 * size
        else:
            width += 0.58 * size
    if bold:
        width *= 1.04
    return width


def get_font(size, bold=False):
    """Load DejaVu Sans via Pillow when available; otherwise return None."""
    if not PILLOW_AVAILABLE:
        return None
    try:
        return ImageFont.truetype(FONT_BOLD if bold else FONT_REG, size)
    except OSError:
        return ImageFont.load_default()


def measure(txt, size, bold=False):
    """Measure text width/height using Pillow if possible, otherwise fallback."""
    font = get_font(size, bold)
    if font is None:
        return _fallback_text_width(txt, size, bold), size * 1.05
    box = font.getbbox(str(txt))
    return box[2] - box[0], box[3] - box[1]

def wrap_text(txt, size, max_width, bold=False):
    words = txt.split()
    if not words:
        return ['']
    lines = []
    cur = words[0]
    for w in words[1:]:
        trial = cur + ' ' + w
        if measure(trial, size, bold)[0] <= max_width:
            cur = trial
        else:
            lines.append(cur)
            cur = w
    lines.append(cur)
    out = []
    for line in lines:
        if measure(line, size, bold)[0] <= max_width:
            out.append(line)
            continue
        chunk = ''
        for ch in line:
            test = chunk + ch
            if not chunk or measure(test, size, bold)[0] <= max_width:
                chunk = test
            else:
                out.append(chunk)
                chunk = ch
        if chunk:
            out.append(chunk)
    return out

def fit_text(txt, max_width, max_height, start_size, min_size=10, bold=False, line_spacing=1.24, max_lines=None):
    for size in range(start_size, min_size - 1, -1):
        lines = wrap_text(txt, size, max_width, bold)
        if max_lines is not None and len(lines) > max_lines:
            continue
        lh = size * line_spacing
        if len(lines) * lh <= max_height:
            return size, lines, lh
    size = min_size
    lines = wrap_text(txt, size, max_width, bold)
    if max_lines is not None:
        lines = lines[:max_lines]
    return size, lines, size * line_spacing

# Bullet helper:
# - wraps each bullet with a hanging indent
# - increases spacing between bullet items
# - shrinks only if needed to keep everything inside the box
def fit_bullets(items, max_width, max_height, start_size, min_size=10):
    for size in range(start_size, min_size - 1, -1):
        lh = size * 1.22
        bullet_gap = measure('•', size)[0] + 10
        item_gap = size * 0.70
        total = 0
        rendered = []
        for item in items:
            lines = wrap_text(item, size, max_width - bullet_gap - 6)
            rendered.append(lines)
            total += len(lines) * lh + item_gap
        if total <= max_height:
            return size, rendered, lh, item_gap, bullet_gap
    size = min_size
    lh = size * 1.22
    bullet_gap = measure('•', size)[0] + 10
    item_gap = size * 0.70
    rendered = []
    for item in items:
        lines = wrap_text(item, size, max_width - bullet_gap - 6)
        rendered.append(lines)
    return size, rendered, lh, item_gap, bullet_gap

def draw_bullets(x, y, wrapped_items, size, line_h, item_gap, bullet_gap, fill=TEXT):
    yy = y
    for lines in wrapped_items:
        text(x, yy, '•', size, fill=fill)
        multiline(x + bullet_gap, yy, lines, size, line_h, fill=fill)
        yy += len(lines) * line_h + item_gap

# ---------------------------------------------------------------------------
# SVG drawing primitives
# ---------------------------------------------------------------------------
# These functions are intentionally simple wrappers around SVG elements. Keeping
# them compact makes the layout code readable and reproducible.
# ---------- svg helpers ----------
svg = []
def add(s): svg.append(s)
def f(x): return f'{x:.1f}'

def rect(x, y, w, h, fill, stroke='none', sw=1, rx=20, opacity=1.0):
    add(f'<rect x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(h)}" rx="{f(rx)}" fill="{fill}" stroke="{stroke}" stroke-width="{f(sw)}" opacity="{opacity}"/>')

def line(x1, y1, x2, y2, stroke, sw=2, dash=None, opacity=1.0):
    dash_attr = f' stroke-dasharray="{dash}"' if dash else ''
    add(f'<line x1="{f(x1)}" y1="{f(y1)}" x2="{f(x2)}" y2="{f(y2)}" stroke="{stroke}" stroke-width="{f(sw)}" opacity="{opacity}"{dash_attr}/>')

def circle(cx, cy, r, fill, stroke='none', sw=1):
    add(f'<circle cx="{f(cx)}" cy="{f(cy)}" r="{f(r)}" fill="{fill}" stroke="{stroke}" stroke-width="{f(sw)}"/>')

def text(x, y, txt, size, fill=TEXT, bold=False, anchor='start'):
    weight = '700' if bold else '400'
    add(f'<text x="{f(x)}" y="{f(y)}" font-family="DejaVu Sans" font-size="{f(size)}" font-weight="{weight}" fill="{fill}" text-anchor="{anchor}">{escape(txt)}</text>')

def multiline(x, y, lines, size, line_h, fill=TEXT, bold=False, anchor='start'):
    for i, ln in enumerate(lines):
        text(x, y + i * line_h, ln, size, fill=fill, bold=bold, anchor=anchor)

def draw_text_box(x, y, w, h, txt, start_size, fill=TEXT, bold=False, anchor='start', valign='top', min_size=10, max_lines=None):
    size, lines, lh = fit_text(txt, w, h, start_size, min_size=min_size, bold=bold, max_lines=max_lines)
    total_h = len(lines) * lh
    if valign == 'middle':
        y0 = y + (h - total_h) / 2 + size
    else:
        y0 = y + size
    if anchor == 'start':
        x0 = x
    elif anchor == 'middle':
        x0 = x + w / 2
    else:
        x0 = x + w
    multiline(x0, y0, lines, size, lh, fill=fill, bold=bold, anchor=anchor)
    return size, lines, lh

# ---------------------------------------------------------------------------
# Global layout
# ---------------------------------------------------------------------------
# The figure uses three equal-width panels plus a bottom recommendation banner.
# All key positions are controlled here to make later refinements safe.
# ---------- layout ----------
margin = 60
panel_gap = 28
panel_top = 190
panel_h = 590
panel_w = (W - 2 * margin - 2 * panel_gap) / 3
panel_x = [margin, margin + panel_w + panel_gap, margin + 2 * (panel_w + panel_gap)]
inner = 26
bottom_y = 824
bottom_h = 138

# ---------- start svg ----------
add(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">')
rect(0, 0, W, H, BG)

# ---------------------------------------------------------------------------
# Header
# ---------------------------------------------------------------------------
# The title is built manually so "Escherichia coli" can be italicized while
# remaining inline with the rest of the sentence. The title width is measured
# first so the full sentence is centered as one unit.
# header
italic_part = 'Escherichia coli'
normal_part = ' ST131: from genome volume to evidence calibration'
title_size = 32
title_w = measure(italic_part, title_size, bold=True)[0] + measure(normal_part, title_size, bold=True)[0]
title_x = W / 2 - title_w / 2
add(f'<text x="{f(title_x)}" y="{f(74)}" font-family="DejaVu Sans" font-size="{f(title_size)}" font-weight="700" fill="{NAVY}" text-anchor="start"><tspan font-style="italic">Escherichia coli</tspan><tspan font-style="normal"> ST131: from genome volume to evidence calibration</tspan></text>')
text(W / 2, 110, CONTENT['subtitle'], 19, fill=SLATE, anchor='middle')
text(W / 2, 138, CONTENT['topline'], 14, fill=MUTED, anchor='middle')
line(margin, 164, W - margin, 164, BORDER, sw=2)

# ---------------------------------------------------------------------------
# Panel shells
# ---------------------------------------------------------------------------
# Each panel gets a subtle shadow plus a white rounded rectangle. The faint
# internal accent line used in earlier drafts has been removed in .
# panel shells
for x in panel_x:
    rect(x + 6, panel_top + 8, panel_w, panel_h, SHADOW, rx=28)
    rect(x, panel_top, panel_w, panel_h, PANEL, stroke=BORDER, sw=1.8, rx=28)


# subtle between-panel chevrons
def chevron(cx, cy, scale=1.0, color='#AFC8D2'):
    line(cx - 5*scale, cy - 12*scale, cx + 5*scale, cy, color, sw=2.0)
    line(cx + 5*scale, cy, cx - 5*scale, cy + 12*scale, color, sw=2.0)

chevron(panel_x[0] + panel_w + panel_gap/2, panel_top + panel_h/2, 0.9)
chevron(panel_x[1] + panel_w + panel_gap/2, panel_top + panel_h/2, 0.9)

# ---------------------------------------------------------------------------
# Panel 1: archive imbalance
# ---------------------------------------------------------------------------
# Purpose:
#   Show that the public archive is large but not evenly representative.
#   The metric cards communicate scale; the bars show concentration; the exact
#   409-square grid makes "2 of 409" visually striking.
# ---------- PANEL 1 ----------
p1x, p1y = panel_x[0], panel_top
text(p1x + inner, p1y + 36, CONTENT['p1_title'], 22, fill=NAVY, bold=True)
line(p1x + inner, p1y + 52, p1x + panel_w - inner, p1y + 52, BORDER, sw=1.4)

card_gap = 14
card_w = (panel_w - 2 * inner - 2 * card_gap) / 3
card_h = 92
card_y = p1y + 76
for i, (big, small) in enumerate(CONTENT['cards']):
    cx = p1x + inner + i * (card_w + card_gap)
    rect(cx, card_y, card_w, card_h, '#FFFFFF', stroke=BORDER, sw=1.2, rx=16)
    draw_text_box(cx + 8, card_y + 10, card_w - 16, 34, big, 26, fill=NAVY, bold=True, anchor='middle', valign='middle')
    draw_text_box(cx + 10, card_y + 46, card_w - 20, 28, small, 12, fill=SLATE, anchor='middle', valign='middle')

box_x = p1x + inner
box_y = card_y + card_h + 22
box_w = panel_w - 2 * inner
box_h = 332
rect(box_x, box_y, box_w, box_h, '#FFFFFF', stroke=BORDER, sw=1.2, rx=18)
text(box_x + 18, box_y + 28, 'Archive concentration', 17, fill=NAVY, bold=True)

def draw_bar(y, label, pct, fill):
    label_w = 148
    bar_x = box_x + 18 + label_w
    bar_w = box_w - label_w - 38
    bar_h = 20
    draw_text_box(box_x + 18, y - 3, label_w - 8, 24, label, 13, fill=TEXT, max_lines=1)
    rect(bar_x, y, bar_w, bar_h, BAR_BG, rx=10)
    rect(bar_x, y, bar_w * pct / 100.0, bar_h, fill, rx=10)
    px = min(bar_x + bar_w * pct / 100.0 + 8, bar_x + bar_w - 8)
    anchor = 'start' if px < bar_x + bar_w - 44 else 'end'
    if anchor == 'end':
        px = bar_x + bar_w - 8
    text(px, y + 15, f'{pct:.1f}%', 13, fill=NAVY, bold=True, anchor=anchor)

draw_bar(box_y + 56, 'HC50 group 7', 73.5, NAVY)
draw_bar(box_y + 96, 'HC50 group 22', 11.7, TEAL)
draw_bar(box_y + 136, 'All remaining groups', 14.8, BAR_LIGHT)

grid_y = box_y + 186
text(box_x + 18, grid_y + 6, '2 of 409 groups dominate the archive', 14, fill=TEAL_DARK, bold=True)

# Exact 409-group grid, optimized to use the available space.
# Rather than forcing a fixed number of columns, the loop tests several row
# widths and chooses the largest square size that fits the reserved grid zone.
# This keeps the display compact while still representing all 409 HC50 groups.
total_groups = 409
grid_zone_w = 205
grid_zone_h = 110
best = None
for candidate_cols in range(18, 33):
    candidate_rows = (total_groups + candidate_cols - 1) // candidate_cols
    gap_ratio = 0.28
    candidate_box = min(
        grid_zone_w / (candidate_cols + (candidate_cols - 1) * gap_ratio),
        grid_zone_h / (candidate_rows + (candidate_rows - 1) * gap_ratio)
    )
    score = candidate_box
    if best is None or score > best[0]:
        best = (score, candidate_cols, candidate_rows, gap_ratio)

box_size, cols, rows, gap_ratio = best
box_gap = box_size * gap_ratio
gx, gy = box_x + 18, grid_y + 20

for idx in range(total_groups):
    r = idx // cols
    c = idx % cols
    fill = '#E5EEF3'
    if idx == 0:
        fill = NAVY
    elif idx == 1:
        fill = TEAL
    rect(gx + c * (box_size + box_gap), gy + r * (box_size + box_gap), box_size, box_size, fill, rx=max(0.8, box_size * 0.18))

grid_draw_w = cols * box_size + (cols - 1) * box_gap
caption_x = gx + grid_draw_w + 16
caption_w = box_w - (caption_x - box_x) - 18
draw_text_box(caption_x, grid_y + 16, caption_w, 96, CONTENT['archive_caption'], 13, fill=MUTED, min_size=11)

take_y = p1y + panel_h - 56
rect(p1x + inner, take_y, panel_w - 2 * inner, 38, NAVY, rx=12)
draw_text_box(p1x + inner + 10, take_y + 3, panel_w - 2 * inner - 20, 28, 'Genome number ≠ evolutionary representation', 18, fill='#FFFFFF', bold=True, anchor='middle', valign='middle', min_size=13)

# ---------------------------------------------------------------------------
# Panel 2: evidence calibration workflow
# ---------------------------------------------------------------------------
# Purpose:
#   Translate the methods into a clean four-step framework. This panel is the
#   bridge between the archive problem and the AMR-surveillance interpretation.
# ---------- PANEL 2 ----------
p2x, p2y = panel_x[1], panel_top
text(p2x + inner, p2y + 36, CONTENT['p2_title'], 23, fill=NAVY, bold=True)
line(p2x + inner, p2y + 52, p2x + panel_w - inner, p2y + 52, BORDER, sw=1.4)

grid_x = p2x + inner
grid_y = p2y + 78
gap = 16
cell_w = (panel_w - 2 * inner - gap) / 2
cell_h = 174
for idx, (head, body) in enumerate(CONTENT['steps']):
    row = idx // 2
    col = idx % 2
    x = grid_x + col * (cell_w + gap)
    y = grid_y + row * (cell_h + gap)
    rect(x, y, cell_w, cell_h, '#FFFFFF', stroke=BORDER, sw=1.2, rx=18)
    circle(x + 22, y + 22, 14, TEAL_SOFT, stroke=TEAL, sw=1.1)
    text(x + 22, y + 27, str(idx + 1), 14, fill=TEAL_DARK, bold=True, anchor='middle')
    draw_text_box(x + 42, y + 10, cell_w - 54, 24, head, 17, fill=NAVY, bold=True, min_size=13, max_lines=2)
    draw_text_box(x + 16, y + 44, cell_w - 32, 102, body, 15, fill=SLATE, min_size=12)

# Bottom callout in panel 2.
# This deliberately converts the four method boxes into a single take-home:
# calibrated evidence.
cal_y = p2y + panel_h - 116
rect(p2x + inner, cal_y, panel_w - 2 * inner, 96, '#FFFFFF', stroke=BORDER, sw=1.2, rx=18)
rect(p2x + inner + 14, cal_y + 12, panel_w - 2 * inner - 28, 30, NAVY, rx=12)
draw_text_box(p2x + inner + 20, cal_y + 14, panel_w - 2 * inner - 40, 22, 'Calibrated evidence', 21, fill='#FFFFFF', bold=True, anchor='middle', valign='middle', min_size=16)
draw_text_box(p2x + inner + 16, cal_y + 50, panel_w - 2 * inner - 32, 28, 'audit → partition → mask → stress-test', 16, fill=TEAL_DARK, bold=False, anchor='middle', valign='middle', min_size=12)

# ---------------------------------------------------------------------------
# Panel 3: surveillance consequence
# ---------------------------------------------------------------------------
# Purpose:
#   Make the Drug Resistance Updates take-home explicit:
#   sampling-aware analysis strengthens broad AMR evolutionary signals, while
#   warning that fine timing and apparent prevalence can be archive-conditioned.
# ---------- PANEL 3 ----------
p3x, p3y = panel_x[2], panel_top
text(p3x + inner, p3y + 36, CONTENT['p3_title'], 23, fill=NAVY, bold=True)
line(p3x + inner, p3y + 52, p3x + panel_w - inner, p3y + 52, BORDER, sw=1.4)

comp_y = p3y + 78
comp_h = 330
comp_gap = 16
comp_w = (panel_w - 2 * inner - comp_gap) / 2
lx = p3x + inner
rx = lx + comp_w + comp_gap
rect(lx, comp_y, comp_w, comp_h, GREEN_SOFT, stroke=BORDER, sw=1.2, rx=18)
rect(rx, comp_y, comp_w, comp_h, AMBER_SOFT, stroke=BORDER, sw=1.2, rx=18)
text(lx + 16, comp_y + 24, 'Supported after', 16, fill=GREEN, bold=True)
text(lx + 16, comp_y + 42, 'calibration', 16, fill=GREEN, bold=True)
text(rx + 16, comp_y + 28, CONTENT['caution_title'], 18, fill=AMBER, bold=True)

size_l, items_l, lh_l, gap_l, bullet_gap_l = fit_bullets(CONTENT['supported'], comp_w - 28, comp_h - 74, 15, 12)
draw_bullets(lx + 14, comp_y + 78, items_l, size_l, lh_l, gap_l, bullet_gap_l, fill=TEXT)

size_r, items_r, lh_r, gap_r, bullet_gap_r = fit_bullets(CONTENT['caution'], comp_w - 28, comp_h - 74, 16, 12)
draw_bullets(rx + 14, comp_y + 72, items_r, size_r, lh_r, gap_r, bullet_gap_r, fill=TEXT)

syn_y = comp_y + comp_h + 12
rect(p3x + inner, syn_y, panel_w - 2 * inner, 78, TEAL_SOFT, stroke=BORDER, sw=1.1, rx=18)
draw_text_box(p3x + inner + 14, syn_y + 10, panel_w - 2 * inner - 28, 16, CONTENT['synthesis_label'], 14, fill=TEAL_DARK, bold=True, max_lines=1)
draw_text_box(p3x + inner + 14, syn_y + 28, panel_w - 2 * inner - 28, 40, CONTENT['synthesis'], 15, fill=TEAL_DARK, min_size=12)

ph_y = syn_y + 88
rect(p3x + inner, ph_y, panel_w - 2 * inner, 70, NAVY, rx=18)
draw_text_box(p3x + inner + 14, ph_y + 10, panel_w - 2 * inner - 28, 14, CONTENT['public_health_label'], 14, fill='#D6EBF0', bold=True, max_lines=1)
draw_text_box(p3x + inner + 14, ph_y + 28, panel_w - 2 * inner - 28, 28, CONTENT['public_health'], 16, fill='#FFFFFF', bold=True, min_size=12)

# ---------------------------------------------------------------------------
# Bottom recommendation banner
# ---------------------------------------------------------------------------
# This is the main translational conclusion. It should remain short, strong,
# and directly relevant to AMR surveillance practice.
# ---------- banner ----------
rect(margin, bottom_y, W - 2 * margin, bottom_h, NAVY, rx=24)
draw_text_box(margin + 28, bottom_y + 16, W - 2 * margin - 56, 34, CONTENT['banner_main'], 24, fill='#FFFFFF', bold=True, anchor='middle', valign='middle', min_size=17)
draw_text_box(margin + 36, bottom_y + 74, W - 2 * margin - 72, 36, CONTENT['banner_sub'], 19, fill='#E3F1F6', anchor='middle', valign='middle', min_size=14)
text(W - margin, H - 18, 'Code-generated SVG | Sampling redundancy biases phylogenetic and temporal inference across four decades of drug-resistant Escherichia coli ST131 genomic surveillance', 12, fill=MUTED, anchor='end')

add('</svg>')
# ---------------------------------------------------------------------------
# Export
# ---------------------------------------------------------------------------
# The SVG is the source of truth. PNG and PDF are rendered from the same SVG so
# all formats remain visually consistent.
svg_text = '\n'.join(svg)
svg_path.write_text(svg_text, encoding='utf-8')
conversion_status = _render_png_pdf_from_svg(svg_path, png_path, pdf_path)
py_path.write_text(Path(__file__).read_text(encoding='utf-8'), encoding='utf-8')

output_files = [svg_path, png_path, pdf_path, py_path]

print('Created graphical abstract outputs:')
print(f'  SVG: {svg_path}')

if png_path.exists():
    print(f'  PNG: {png_path}')
else:
    print('  PNG: not generated')

if pdf_path.exists():
    print(f'  PDF: {pdf_path}')
else:
    print('  PDF: not generated')

print(f'  Supplementary code: {py_path}')
print(f'\nConversion status: {conversion_status}')

if not PILLOW_AVAILABLE:
    print('\nPillow is not installed; SVG generation used embedded deterministic text-width estimates.')
    print('For font-metric text wrapping, install:')
    print('  python -m pip install Pillow')

if 'not rendered' in conversion_status:
    print('\nTo enable PNG/PDF export, run one of:')
    print(f"  {RECOMMENDED_INSTALLATION['pip']}")
    print(f"  {RECOMMENDED_INSTALLATION['conda']}")

print()
print(_build_reproducibility_manifest(output_files, conversion_status))
