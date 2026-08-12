# Code walkthrough: clinical bacterial genomics hub-and-spoke schematic

This document explains the final `make_figure.py` source used to generate the schematic.

The walkthrough is tied to the **actual line numbers of the current script**. If the Python file changes substantially, this document should be regenerated or updated so that the references remain correct.

The intended audience includes readers with little or no Python or Matplotlib experience.

## What the program does

At a high level, the script performs five jobs:

1. defines a reproducible Matplotlib environment;
2. defines the visual vocabulary used by the schematic;
3. draws the hub-and-spoke network in panel A;
4. draws the detailed isolate workflow in panel B; and
5. checks the layout before exporting PNG, SVG, and PDF files.

The figure itself contains no analysed dataset. The positions, labels, colours, and relationships are explicitly encoded in the Python source.

## Coordinate system

Matplotlib normally thinks in plotting coordinates. This script deliberately uses a simple fixed design grid instead.

The drawing area runs from `x = 0` to `174` and from `y = 0` to `107`. The figure width is 17.4 cm, so the horizontal coordinate system is convenient for aligning objects to a publication-width layout.

Increasing `x` moves an object to the right. Increasing `y` moves it upward.

The script therefore behaves more like a reproducible vector-layout program than a conventional data plot.

## Source map

| Part | Lines | Purpose |
|---|---:|---|
| Header, licence, and module documentation | 1-200 | Records authorship, scope, evidence basis, dependencies, and reproduction instructions. |
| Imports and backend | 201-216 | Loads Python and Matplotlib components and forces the headless `Agg` backend. |
| Reproducibility constants and canvas | 217-261 | Defines output location, package metadata, figure dimensions, font settings, and coordinate system. |
| Palette | 262-282 | Defines the restrained blue, orange, green, and grey visual hierarchy. |
| Drawing helpers | 283-406 | Defines reusable functions for boxes, arrows, text, and numbered workflow steps. |
| Panel A | 407-644 | Draws the network overview, Wellington proof point, diagnostic laboratories, PHF Science hub, and network proposition. |
| Panel B | 645-895 | Draws the detailed culture-to-action workflow for one spoke. |
| Layout validation | 896-1016 | Detects text collisions and text escaping from assigned containers. |
| Export and manifest | 1017-1067 | Saves PNG, SVG, and PDF outputs and reports the runtime environment. |

## 1. Header, licence, and scientific scope

**Lines 1-200** contain the executable shebang, metadata banner, MIT licence notice, and module-level documentation.

None of these lines draw anything. Their purpose is provenance. A future reader can identify who made the figure, what it represents, what it does not represent, why the Wellington example appears, and how the files were generated.

```text
   1 | #!/usr/bin/env python3
   2 |
   3 | ###################################################################################
   4 | ## AUTHOR: Rhys T. White                                                         ##
   5 | ## AFFILIATION: New Zealand Institute for Public Health and Forensic Science     ##
   6 | ## TITLE: Clinical bacterial genomics hub-and-spoke schematic                    ##
   7 | ## FIGURE TYPE: Reusable conceptual schematic                                    ##
   8 | ## SCOPE: Cultured clinical bacterial isolates                                   ##
   9 | ## LICENSE: MIT                                                                  ##
  10 | ###################################################################################
  11 |
  12 | # SPDX-License-Identifier: MIT
  13 | #
  14 | # Copyright (c) 2026 Rhys Thomas White
  15 | #
  16 | # Permission is hereby granted, free of charge, to any person obtaining a copy
  17 | # of this software and associated documentation files (the "Software"), to deal
  18 | # in the Software without restriction, including without limitation the rights
  19 | # to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
  20 | # copies of the Software, and to permit persons to whom the Software is
  21 | # furnished to do so, subject to the following conditions:
  22 | #
  23 | # The above copyright notice and this permission notice shall be included in all
  24 | # copies or substantial portions of the Software.
  25 | #
  26 | # THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
  27 | # IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
  28 | # FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
  29 | # AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
  30 | # LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
  31 | # OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
  32 | # SOFTWARE.
  33 |
  34 | """
  35 | Supplementary code: reproducible conceptual schematic generator
  36 |
  37 | Title
  38 | -----
  39 | Clinical bacterial genomics hub-and-spoke schematic.
  40 |
  41 | Figure type
  42 | -----------
  43 | Reusable conceptual schematic.
  44 |
  45 | Purpose
  46 | -------
  47 | This script recreates a hub-and-spoke model for distributed genomic analysis
  48 | of cultured clinical bacterial isolates.
  49 |
  50 | The figure is intended for reuse in research proposals, presentations, reports,
  51 | and scientific publications. It is a conceptual schematic rather than a
  52 | graphical abstract.
  53 |
  54 | Scope
  55 | -----
  56 | The workflow represented here is deliberately narrow:
  57 |
  58 |     cultured clinical bacterial isolates
  59 |
  60 | The figure does not represent metagenomic sequencing, culture-independent
  61 | diagnostics, wastewater sequencing, viral genomic surveillance, or direct
  62 | sequencing from uncultured clinical material.
  63 |
  64 | It also does not imply that the depicted network is currently a routine,
  65 | nationally funded surveillance programme.
  66 |
  67 | Visual narrative
  68 | ----------------
  69 | Panel A shows the network architecture:
  70 |
  71 | 1. Diagnostic laboratories generate cultured bacterial isolates.
  72 | 2. Local sequencing provides rapid genomic triage close to the point of action.
  73 | 3. PHF Science provides specialist genomics capability when finer resolution
  74 |    or broader genomic context is required.
  75 | 4. The relationships between diagnostic laboratories and PHF Science are
  76 |    structurally equivalent and are therefore shown using neutral grey arrows.
```

The most important scientific constraint in this documentation is the scope statement: the model concerns **cultured clinical bacterial isolates**. This prevents the schematic from being misread as a generic architecture for all pathogen sequencing.

## 2. Imports and non-interactive rendering

**Lines 201-216** import the libraries required to build and validate the figure.

```text
 201 | from pathlib import Path
 202 | import platform
 203 |
 204 | import matplotlib
 205 | matplotlib.use("Agg")
 206 |
 207 | import matplotlib as mpl
 208 | import matplotlib.pyplot as plt
 209 | from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Circle
 210 | from matplotlib.transforms import Bbox
 211 |
 212 |
 213 | # ---------------------------------------------------------------------
 214 | # Output directory
 215 | # ---------------------------------------------------------------------
 216 |
```

`Path` handles file locations. `platform` is used in the reproducibility manifest. Matplotlib supplies the drawing functions.

The important line is:

```python
matplotlib.use("Agg")
```

This forces a non-interactive rendering backend. The script therefore does not need a desktop display, which is important when it is run on jynx or another headless compute system.

## 3. Output location and reproducibility constants

**Lines 217-238** define where files are written and record the tested environment.

```text
 217 | HERE = Path(__file__).resolve().parent
 218 |
 219 | FIGURE_BASENAME = "clinical_bacterial_genomics_hub_spoke"
 220 |
 221 | TESTED_WITH = {
 222 |     "Python": "3.10.14",
 223 |     "Matplotlib": "3.10.8",
 224 |     "backend": "Agg",
 225 |     "font": "DejaVu Sans",
 226 | }
 227 |
 228 | FIGURE_WIDTH_CM = 17.4
 229 | FIGURE_HEIGHT_CM = 10.7
 230 | PNG_DPI = 300
 231 |
 232 |
 233 | # ---------------------------------------------------------------------
 234 | # Figure settings
 235 | # ---------------------------------------------------------------------
 236 |
 237 | CM = 1 / 2.54
 238 |
```

`HERE` resolves to the directory containing `make_figure.py`. This means the rendered outputs are always written beside the source script regardless of the directory from which Python is invoked.

`TESTED_WITH`, `FIGURE_WIDTH_CM`, `FIGURE_HEIGHT_CM`, and `PNG_DPI` make important reproduction settings explicit instead of hiding them inside plotting commands.

## 4. Font, canvas, and coordinate grid

**Lines 239-261** configure the font and create the blank drawing surface.

```text
 239 | mpl.rcParams.update({
 240 |     "font.family": "DejaVu Sans",
 241 |     "font.size": 8.2,
 242 |     "pdf.fonttype": 42,
 243 |     "ps.fonttype": 42,
 244 |     "svg.fonttype": "none",
 245 | })
 246 |
 247 | fig = plt.figure(
 248 |     figsize=(FIGURE_WIDTH_CM * CM, FIGURE_HEIGHT_CM * CM),
 249 |     facecolor="white",
 250 | )
 251 |
 252 | ax = fig.add_axes([0, 0, 1, 1])
 253 | ax.set_xlim(0, 174)
 254 | ax.set_ylim(0, 107)
 255 | ax.axis("off")
 256 |
 257 |
 258 | # ---------------------------------------------------------------------
 259 | # Palette
 260 | # ---------------------------------------------------------------------
 261 |
```

DejaVu Sans is used because it ships with Matplotlib and is therefore reproducible across systems.

`pdf.fonttype = 42` and `ps.fonttype = 42` retain TrueType fonts in vector outputs instead of converting normal text into less convenient font formats.

The axes are deliberately hidden because this is a schematic rather than a quantitative graph.

The two `set_xlim` and `set_ylim` calls establish the fixed layout grid used by every subsequent coordinate.

## 5. Colour system

**Lines 262-282** define the palette.

```text
 262 | BLUE = "#236FA8"
 263 | ORANGE = "#D96C0B"
 264 | GREEN = "#2F8F4E"
 265 |
 266 | TEXT = "#151515"
 267 | GREY = "#707070"
 268 | MID = "#A7A7A7"
 269 | LIGHT = "#E7E7E7"
 270 |
 271 | BLUE_TINT = "#F5F9FC"
 272 | ORANGE_TINT = "#FDF8F3"
 273 | GREEN_TINT = "#F4FAF6"
 274 |
 275 |
 276 | boxed_text = []
 277 |
 278 |
 279 | # ---------------------------------------------------------------------
 280 | # Drawing helpers
 281 | # ---------------------------------------------------------------------
 282 |
```

The colour system has semantic meaning:

- blue = diagnostic laboratories and locally generated data;
- orange = PHF Science and specialist interpretation;
- green = demonstrated capability and local action; and
- grey = structurally equivalent network relationships.

The very pale tints are used as card backgrounds so that colour reinforces grouping without overwhelming the text.

## 6. Reusable drawing functions

The helper functions begin at **line 283**.

### `rounded_box()` - lines 283-306

```text
 283 | def rounded_box(
 284 |     x,
 285 |     y,
 286 |     width,
 287 |     height,
 288 |     edge,
 289 |     linewidth=1.1,
 290 |     radius=2.2,
 291 |     face="white",
 292 | ):
 293 |     patch = FancyBboxPatch(
 294 |         (x, y),
 295 |         width,
 296 |         height,
 297 |         boxstyle=f"round,pad=0,rounding_size={radius}",
 298 |         linewidth=linewidth,
 299 |         edgecolor=edge,
 300 |         facecolor=face,
 301 |         zorder=2,
 302 |     )
 303 |     ax.add_patch(patch)
 304 |     return patch
 305 |
 306 |
```

This function draws the rounded rectangular cards used throughout the figure. Passing the coordinates and dimensions through one function keeps border thickness, corner radius, layering, and fill behaviour consistent.

### `arrow()` - lines 307-331

```text
 307 | def arrow(
 308 |     x1,
 309 |     y1,
 310 |     x2,
 311 |     y2,
 312 |     colour,
 313 |     linewidth=1.2,
 314 |     style="-|>",
 315 |     scale=8.5,
 316 | ):
 317 |     patch = FancyArrowPatch(
 318 |         (x1, y1),
 319 |         (x2, y2),
 320 |         arrowstyle=style,
 321 |         mutation_scale=scale,
 322 |         linewidth=linewidth,
 323 |         color=colour,
 324 |         shrinkA=0,
 325 |         shrinkB=0,
 326 |         zorder=1,
 327 |     )
 328 |     ax.add_patch(patch)
 329 |     return patch
 330 |
 331 |
```

This function creates either one-way or bidirectional connections. The `style` argument controls the arrowheads. `zorder=1` ensures that arrows sit underneath the cards rather than drawing across their text.

### `text()` - lines 332-353

```text
 332 | def text(
 333 |     x,
 334 |     y,
 335 |     label,
 336 |     size=8.2,
 337 |     weight="normal",
 338 |     colour=TEXT,
 339 |     ha="left",
 340 |     va="center",
 341 | ):
 342 |     return ax.text(
 343 |         x,
 344 |         y,
 345 |         label,
 346 |         fontsize=size,
 347 |         fontweight=weight,
 348 |         color=colour,
 349 |         ha=ha,
 350 |         va=va,
 351 |     )
 352 |
 353 |
```

This wrapper standardises font size, weight, colour, alignment, and vertical positioning.

### `step_row()` - lines 354-406

```text
 354 | def step_row(
 355 |     number_x,
 356 |     text_x,
 357 |     centre_y,
 358 |     number,
 359 |     heading,
 360 |     detail,
 361 |     accent,
 362 | ):
 363 |     circle = Circle(
 364 |         (number_x, centre_y),
 365 |         2.1,
 366 |         edgecolor=accent,
 367 |         facecolor="white",
 368 |         linewidth=1.0,
 369 |         zorder=4,
 370 |     )
 371 |     ax.add_patch(circle)
 372 |
 373 |     number_text = text(
 374 |         number_x,
 375 |         centre_y,
 376 |         str(number),
 377 |         size=7.2,
 378 |         weight="bold",
 379 |         colour=accent,
 380 |         ha="center",
 381 |     )
 382 |
 383 |     heading_text = text(
 384 |         text_x,
 385 |         centre_y + 1.15,
 386 |         heading,
 387 |         size=8.0,
 388 |         weight="bold",
 389 |     )
 390 |
 391 |     detail_text = text(
 392 |         text_x,
 393 |         centre_y - 1.30,
 394 |         detail,
 395 |         size=6.9,
 396 |         colour=GREY,
 397 |     )
 398 |
 399 |     return [
 400 |         number_text,
 401 |         heading_text,
 402 |         detail_text,
 403 |     ]
 404 |
 405 |
 406 | # =====================================================================
```

`step_row()` constructs one numbered workflow item in panel B. Each step is built from a small numbered circle, a bold action heading, and a lighter explanatory line.

## 7. Panel A: hub-and-spoke network

Panel A spans approximately **lines 407-644**.

### Panel heading - starts at line 407

```text
 407 | # Panel A
 408 | # =====================================================================
 409 |
 410 | text(8, 101.0, "A", size=10.8, weight="bold")
 411 | text(
 412 |     14,
 413 |     101.0,
 414 |     "Hub-and-spoke network",
 415 |     size=10.4,
 416 |     weight="bold",
 417 | )
 418 |
 419 |
 420 | # ---------------------------------------------------------------------
```

### Wellington proof point - starts at line 421

The green callout is visually separate from the model because it is an empirical proof-of-concept example rather than another structural component of the network.

```text
 421 | # Wellington proof point
 422 | # ---------------------------------------------------------------------
 423 |
 424 | proof = rounded_box(
 425 |     104,
 426 |     90.8,
 427 |     62,
 428 |     12.0,
 429 |     GREEN,
 430 |     linewidth=1.0,
 431 |     radius=2.1,
 432 |     face=GREEN_TINT,
 433 | )
 434 |
 435 | proof_text = [
 436 |     text(
 437 |         108,
 438 |         100.0,
 439 |         "Proven in Wellington",
 440 |         size=8.0,
 441 |         weight="bold",
 442 |         colour=GREEN,
 443 |     ),
 444 |     text(
 445 |         108,
 446 |         96.9,
 447 |         "Outbreak signal within 48 h",
 448 |         size=7.2,
 449 |     ),
 450 |     text(
 451 |         108,
 452 |         93.9,
 453 |         "with only two known cases",
 454 |         size=7.2,
 455 |     ),
 456 | ]
 457 |
 458 | boxed_text.append((proof, proof_text))
 459 |
 460 |
 461 | # ---------------------------------------------------------------------
```

### Diagnostic laboratory nodes - starts at line 462

The laboratory boxes are created from one reusable function. Only the first box receives the subtle blue tint used to orient the eye; the network relationships themselves remain structurally equivalent.

```text
 462 | # Diagnostic laboratory nodes
 463 | # ---------------------------------------------------------------------
 464 |
 465 | NODE_WIDTH = 32
 466 | NODE_HEIGHT = 11
 467 |
 468 | LEFT_X = 10
 469 | RIGHT_X = 132
 470 |
 471 | TOP_Y = 75.5
 472 | BOTTOM_Y = 55.5
 473 |
 474 |
 475 | def diagnostic_node(x, y, focal=False):
 476 |
 477 |     patch = rounded_box(
 478 |         x,
 479 |         y,
 480 |         NODE_WIDTH,
 481 |         NODE_HEIGHT,
 482 |         BLUE,
 483 |         linewidth=1.45 if focal else 1.0,
 484 |         radius=2.3,
 485 |         face=BLUE_TINT if focal else "white",
 486 |     )
 487 |
 488 |     labels = [
 489 |         text(
 490 |             x + NODE_WIDTH / 2,
 491 |             y + 6.8,
 492 |             "Diagnostic lab",
 493 |             size=8.7,
 494 |             weight="bold",
 495 |             colour=BLUE,
 496 |             ha="center",
 497 |         ),
 498 |         text(
 499 |             x + NODE_WIDTH / 2,
 500 |             y + 3.0,
 501 |             "cultured bacterial isolates",
 502 |             size=6.2,
 503 |             colour=GREY,
 504 |             ha="center",
 505 |         ),
 506 |     ]
 507 |
 508 |     boxed_text.append((patch, labels))
 509 |
 510 |
 511 | diagnostic_node(LEFT_X, TOP_Y, focal=True)
 512 | diagnostic_node(LEFT_X, BOTTOM_Y)
 513 | diagnostic_node(RIGHT_X, TOP_Y)
 514 | diagnostic_node(RIGHT_X, BOTTOM_Y)
 515 |
 516 |
 517 | # ---------------------------------------------------------------------
```

### PHF Science hub - starts at line 518

```text
 518 | # PHF Science hub
 519 | # ---------------------------------------------------------------------
 520 |
 521 | HUB_X = 66
 522 | HUB_Y = 61.5
 523 | HUB_WIDTH = 42
 524 | HUB_HEIGHT = 22.5
 525 |
 526 | hub = rounded_box(
 527 |     HUB_X,
 528 |     HUB_Y,
 529 |     HUB_WIDTH,
 530 |     HUB_HEIGHT,
 531 |     ORANGE,
 532 |     linewidth=1.55,
 533 |     radius=3.0,
 534 |     face=ORANGE_TINT,
 535 | )
 536 |
 537 | hub_text = [
 538 |     text(
 539 |         HUB_X + HUB_WIDTH / 2,
 540 |         HUB_Y + 15.8,
 541 |         "PHF Science",
 542 |         size=11.4,
 543 |         weight="bold",
 544 |         colour=ORANGE,
 545 |         ha="center",
 546 |     ),
 547 |     text(
 548 |         HUB_X + HUB_WIDTH / 2,
 549 |         HUB_Y + 10.9,
 550 |         "specialist genomics hub",
 551 |         size=7.8,
 552 |         colour=GREY,
 553 |         ha="center",
 554 |     ),
 555 |     text(
 556 |         HUB_X + HUB_WIDTH / 2,
 557 |         HUB_Y + 5.7,
 558 |         "high-resolution analysis",
 559 |         size=8.1,
 560 |         weight="bold",
 561 |         ha="center",
 562 |     ),
 563 | ]
 564 |
 565 | boxed_text.append((hub, hub_text))
 566 |
 567 |
 568 | # ---------------------------------------------------------------------
```

The hub is intentionally larger than each individual diagnostic laboratory node. This creates visual hierarchy without implying that local laboratory activity is subordinate or optional.

### Network connections - starts at line 569

```text
 569 | # Hub-and-spoke connections
 570 | #
 571 | # All arrows are neutral grey because the four diagnostic laboratory
 572 | # relationships are structurally equivalent.
 573 | # ---------------------------------------------------------------------
 574 |
 575 | arrow(
 576 |     LEFT_X + NODE_WIDTH,
 577 |     TOP_Y + 5.5,
 578 |     HUB_X,
 579 |     HUB_Y + 16.0,
 580 |     MID,
 581 |     linewidth=1.0,
 582 |     style="<|-|>",
 583 |     scale=7.8,
 584 | )
 585 |
 586 | arrow(
 587 |     LEFT_X + NODE_WIDTH,
 588 |     BOTTOM_Y + 5.5,
 589 |     HUB_X,
 590 |     HUB_Y + 6.5,
 591 |     MID,
 592 |     linewidth=0.9,
 593 |     style="<|-|>",
 594 |     scale=7.4,
 595 | )
 596 |
 597 | arrow(
 598 |     HUB_X + HUB_WIDTH,
 599 |     HUB_Y + 16.0,
 600 |     RIGHT_X,
 601 |     TOP_Y + 5.5,
 602 |     MID,
 603 |     linewidth=0.9,
 604 |     style="<|-|>",
 605 |     scale=7.4,
 606 | )
 607 |
 608 | arrow(
 609 |     HUB_X + HUB_WIDTH,
 610 |     HUB_Y + 6.5,
 611 |     RIGHT_X,
 612 |     BOTTOM_Y + 5.5,
 613 |     MID,
 614 |     linewidth=0.9,
 615 |     style="<|-|>",
 616 |     scale=7.4,
 617 | )
 618 |
 619 |
 620 | # ---------------------------------------------------------------------
```

All four panel A relationships use neutral grey bidirectional arrows. This is deliberate. No diagnostic laboratory is encoded as having a different structural relationship to PHF Science.

### Network proposition - starts at line 621

```text
 621 | # Network proposition
 622 | # ---------------------------------------------------------------------
 623 |
 624 | text(
 625 |     87,
 626 |     49.3,
 627 |     (
 628 |         "Local speed at the endpoint. Specialist resolution, "
 629 |         "shared methods, and network context at the hub."
 630 |     ),
 631 |     size=7.8,
 632 |     colour=GREY,
 633 |     ha="center",
 634 | )
 635 |
 636 | ax.plot(
 637 |     [8, 166],
 638 |     [44.3, 44.3],
 639 |     color=LIGHT,
 640 |     linewidth=0.8,
 641 | )
 642 |
 643 |
 644 | # =====================================================================
```

The short sentence underneath panel A states the funding proposition without adding another visual object: local laboratories provide speed, while the hub provides specialist resolution, common methods, and network context.

## 8. Panel B: workflow within one spoke

Panel B begins at **line 645**.

```text
 645 | # Panel B
 646 | # =====================================================================
 647 |
 648 | text(8, 40.2, "B", size=10.8, weight="bold")
 649 |
 650 | text(
 651 |     14,
 652 |     40.2,
 653 |     "Workflow for cultured clinical bacterial isolates",
 654 |     size=10.0,
 655 |     weight="bold",
 656 | )
 657 |
 658 |
 659 | # ---------------------------------------------------------------------
```

### Workflow grid - starts at line 660

```text
 660 | # Workflow grid
 661 | # ---------------------------------------------------------------------
 662 |
 663 | LAB_X = 8
 664 | LAB_WIDTH = 55
 665 |
 666 | GUTTER_LEFT = 69
 667 | GUTTER_RIGHT = 105
 668 |
 669 | PHF_X = 111
 670 | PHF_WIDTH = 55
 671 |
 672 | BOX_Y = 12.0
 673 | BOX_HEIGHT = 24.0
 674 |
 675 |
 676 | # ---------------------------------------------------------------------
```

These constants create three strict columns: the diagnostic laboratory card, a central exchange gutter, and the PHF Science card. Keeping arrows in the central gutter is what prevents lines from crossing workflow text.

### Diagnostic laboratory workflow - starts at line 677

```text
 677 | # Diagnostic laboratory workflow
 678 | # ---------------------------------------------------------------------
 679 |
 680 | lab_box = rounded_box(
 681 |     LAB_X,
 682 |     BOX_Y,
 683 |     LAB_WIDTH,
 684 |     BOX_HEIGHT,
 685 |     BLUE,
 686 |     linewidth=1.25,
 687 |     radius=2.4,
 688 |     face=BLUE_TINT,
 689 | )
 690 |
 691 | lab_text = [
 692 |     text(
 693 |         LAB_X + 5,
 694 |         BOX_Y + 20.5,
 695 |         "Diagnostic lab",
 696 |         size=9.0,
 697 |         weight="bold",
 698 |         colour=BLUE,
 699 |     )
 700 | ]
 701 |
 702 | lab_text += step_row(
 703 |     LAB_X + 7,
 704 |     LAB_X + 13,
 705 |     BOX_Y + 15.2,
 706 |     1,
 707 |     "Culture",
 708 |     "clinical bacterial isolate",
 709 |     BLUE,
 710 | )
 711 |
 712 | lab_text += step_row(
 713 |     LAB_X + 7,
 714 |     LAB_X + 13,
 715 |     BOX_Y + 9.6,
 716 |     2,
 717 |     "Sequence and screen",
 718 |     "rapid local analysis",
 719 |     BLUE,
 720 | )
 721 |
 722 | lab_text += step_row(
 723 |     LAB_X + 7,
 724 |     LAB_X + 13,
 725 |     BOX_Y + 4.0,
 726 |     3,
 727 |     "Escalate",
 728 |     "suspected transmission",
 729 |     BLUE,
 730 | )
 731 |
 732 | boxed_text.append((lab_box, lab_text))
 733 |
 734 |
 735 | # ---------------------------------------------------------------------
```

Steps 1-3 remain at the diagnostic laboratory: culture, rapid local sequencing/screening, and escalation when transmission is suspected.

### PHF Science workflow - starts at line 736

```text
 736 | # PHF Science workflow
 737 | # ---------------------------------------------------------------------
 738 |
 739 | phf_box = rounded_box(
 740 |     PHF_X,
 741 |     BOX_Y,
 742 |     PHF_WIDTH,
 743 |     BOX_HEIGHT,
 744 |     ORANGE,
 745 |     linewidth=1.25,
 746 |     radius=2.4,
 747 |     face=ORANGE_TINT,
 748 | )
 749 |
 750 | phf_text = [
 751 |     text(
 752 |         PHF_X + 5,
 753 |         BOX_Y + 20.5,
 754 |         "PHF Science",
 755 |         size=9.0,
 756 |         weight="bold",
 757 |         colour=ORANGE,
 758 |     )
 759 | ]
 760 |
 761 | phf_text += step_row(
 762 |     PHF_X + 7,
 763 |     PHF_X + 13,
 764 |     BOX_Y + 15.2,
 765 |     4,
 766 |     "Resolve",
 767 |     "high-resolution phylogenomics",
 768 |     ORANGE,
 769 | )
 770 |
 771 | phf_text += step_row(
 772 |     PHF_X + 7,
 773 |     PHF_X + 13,
 774 |     BOX_Y + 9.6,
 775 |     5,
 776 |     "Contextualise",
 777 |     "compare relevant genomes",
 778 |     ORANGE,
 779 | )
 780 |
 781 | phf_text += step_row(
 782 |     PHF_X + 7,
 783 |     PHF_X + 13,
 784 |     BOX_Y + 4.0,
 785 |     6,
 786 |     "Return",
 787 |     "interpreted result",
 788 |     ORANGE,
 789 | )
 790 |
 791 | boxed_text.append((phf_box, phf_text))
 792 |
 793 |
 794 | # ---------------------------------------------------------------------
```

Steps 4-6 describe the specialist analytical contribution: resolve the event, place it in relevant genomic context, and return an interpreted result.

### Data exchange - starts at line 795

```text
 795 | # Data exchange
 796 | # ---------------------------------------------------------------------
 797 |
 798 | DATA_Y = 28.0
 799 | RETURN_Y = 19.7
 800 |
 801 | arrow(
 802 |     GUTTER_LEFT,
 803 |     DATA_Y,
 804 |     GUTTER_RIGHT,
 805 |     DATA_Y,
 806 |     BLUE,
 807 |     linewidth=1.6,
 808 |     scale=9.5,
 809 | )
 810 |
 811 | text(
 812 |     (GUTTER_LEFT + GUTTER_RIGHT) / 2,
 813 |     DATA_Y + 3.2,
 814 |     "sequence data + metadata",
 815 |     size=7.5,
 816 |     weight="bold",
 817 |     colour=BLUE,
 818 |     ha="center",
 819 | )
 820 |
 821 | arrow(
 822 |     GUTTER_RIGHT,
 823 |     RETURN_Y,
 824 |     GUTTER_LEFT,
 825 |     RETURN_Y,
 826 |     ORANGE,
 827 |     linewidth=1.6,
 828 |     scale=9.5,
 829 | )
 830 |
 831 | text(
 832 |     (GUTTER_LEFT + GUTTER_RIGHT) / 2,
 833 |     RETURN_Y - 3.2,
 834 |     "interpretation + context",
 835 |     size=7.5,
 836 |     weight="bold",
 837 |     colour=ORANGE,
 838 |     ha="center",
 839 | )
 840 |
 841 |
 842 | # ---------------------------------------------------------------------
```

Blue points toward PHF Science because sequence data and metadata move from the diagnostic laboratory to the hub. Orange points back because specialist interpretation returns to the local endpoint.

### Local action - starts at line 843

```text
 843 | # Local action
 844 | # ---------------------------------------------------------------------
 845 |
 846 | action = rounded_box(
 847 |     8,
 848 |     5.4,
 849 |     158,
 850 |     4.8,
 851 |     GREEN,
 852 |     linewidth=1.0,
 853 |     radius=1.8,
 854 |     face=GREEN_TINT,
 855 | )
 856 |
 857 | action_text = text(
 858 |     87,
 859 |     7.8,
 860 |     (
 861 |         "Act locally  •  IPC or public health investigation  •  "
 862 |         "confirm or exclude transmission, and target response"
 863 |     ),
 864 |     size=6.9,
 865 |     weight="bold",
 866 |     colour=GREEN,
 867 |     ha="center",
 868 | )
 869 |
 870 | boxed_text.append((action, [action_text]))
 871 |
 872 |
 873 | # ---------------------------------------------------------------------
```

The action band is outside both analytical cards because the intended endpoint is not simply another bioinformatics step. The result is used to support infection prevention and control or public health investigation.

### Network benefits - starts at line 874

```text
 874 | # Network benefits
 875 | # ---------------------------------------------------------------------
 876 |
 877 | benefits = [
 878 |     (28, "Faster local response"),
 879 |     (69, "National context"),
 880 |     (110, "Shared capability"),
 881 |     (150, "Greater resilience"),
 882 | ]
 883 |
 884 | for x, label in benefits:
 885 |     text(
 886 |         x,
 887 |         2.1,
 888 |         label,
 889 |         size=7.35,
 890 |         weight="bold",
 891 |         ha="center",
 892 |     )
 893 |
 894 |
 895 | # =====================================================================
```

The four short statements provide the grant-level payoff without adding another paragraph of explanatory text to the figure.

## 9. Automated layout validation

Validation begins at **line 896**.

### Text-overlap audit - starts at line 904

```text
 896 | # Layout validation
 897 | # =====================================================================
 898 |
 899 | fig.canvas.draw()
 900 | renderer = fig.canvas.get_renderer()
 901 |
 902 |
 903 | # ---------------------------------------------------------------------
 904 | # Text-to-text overlap audit
 905 | # ---------------------------------------------------------------------
 906 |
 907 | all_text = [
 908 |     item
 909 |     for item in ax.texts
 910 |     if item.get_visible()
 911 | ]
 912 |
 913 | overlaps = []
 914 |
 915 | for i, first in enumerate(all_text):
 916 |
 917 |     first_box = first.get_window_extent(renderer=renderer)
 918 |
 919 |     for second in all_text[i + 1:]:
 920 |
 921 |         second_box = second.get_window_extent(renderer=renderer)
 922 |
 923 |         intersection = Bbox.intersection(
 924 |             first_box,
 925 |             second_box,
 926 |         )
 927 |
 928 |         if (
 929 |             intersection is not None
 930 |             and intersection.width > 1
 931 |             and intersection.height > 1
 932 |         ):
 933 |             overlaps.append(
 934 |                 (
 935 |                     first.get_text(),
 936 |                     second.get_text(),
 937 |                 )
 938 |             )
 939 |
 940 |
 941 | # ---------------------------------------------------------------------
```

Matplotlib first renders the figure internally so that the program can measure the real pixel bounding box of every text object. It then checks each text box against every other text box.

### Box-containment audit - starts at line 942

```text
 942 | # Text containment audit
 943 | # ---------------------------------------------------------------------
 944 |
 945 | containment_failures = []
 946 |
 947 | for patch, labels in boxed_text:
 948 |
 949 |     x = patch.get_x()
 950 |     y = patch.get_y()
 951 |
 952 |     width = patch.get_width()
 953 |     height = patch.get_height()
 954 |
 955 |     lower_left = ax.transData.transform(
 956 |         (x, y)
 957 |     )
 958 |
 959 |     upper_right = ax.transData.transform(
 960 |         (x + width, y + height)
 961 |     )
 962 |
 963 |     safe_box = Bbox.from_extents(
 964 |         lower_left[0] + 3,
 965 |         lower_left[1] + 3,
 966 |         upper_right[0] - 3,
 967 |         upper_right[1] - 3,
 968 |     )
 969 |
 970 |     for label in labels:
 971 |
 972 |         label_box = label.get_window_extent(
 973 |             renderer=renderer
 974 |         )
 975 |
 976 |         contained = (
 977 |             label_box.x0 >= safe_box.x0
 978 |             and label_box.x1 <= safe_box.x1
 979 |             and label_box.y0 >= safe_box.y0
 980 |             and label_box.y1 <= safe_box.y1
 981 |         )
 982 |
 983 |         if not contained:
 984 |             containment_failures.append(
 985 |                 label.get_text()
 986 |             )
 987 |
 988 |
 989 | # ---------------------------------------------------------------------
```

For text assigned to a coloured or bordered container, the script converts the container coordinates into display pixels and creates a slightly smaller internal safe area. Text must fit entirely inside that safe area.

### Failing loudly - starts at line 990

```text
 990 | # Fail loudly if layout changes unexpectedly
 991 | # ---------------------------------------------------------------------
 992 |
 993 | if overlaps:
 994 |     raise RuntimeError(
 995 |         "Text-overlap audit failed:\n"
 996 |         + "\n".join(
 997 |             f"  {first!r} overlaps {second!r}"
 998 |             for first, second in overlaps
 999 |         )
1000 |     )
1001 |
1002 | if containment_failures:
1003 |     raise RuntimeError(
1004 |         "Box-containment audit failed:\n"
1005 |         + "\n".join(
1006 |             f"  {label!r}"
1007 |             for label in containment_failures
1008 |         )
1009 |     )
1010 |
1011 |
1012 | print("Text-overlap audit: PASS")
1013 | print("Box-containment audit: PASS")
1014 |
1015 |
1016 | # =====================================================================
```

The script does not merely print a warning. It raises `RuntimeError` and stops. This prevents an apparently successful build from silently exporting a figure with clipped or overlapping text.

## 10. Export and reproducibility manifest

Export begins at **line 1017**.

```text
1017 | # Export
1018 | # =====================================================================
1019 |
1020 | png_path = HERE / "clinical_bacterial_genomics_hub_spoke.png"
1021 | svg_path = HERE / "clinical_bacterial_genomics_hub_spoke.svg"
1022 | pdf_path = HERE / "clinical_bacterial_genomics_hub_spoke.pdf"
1023 |
1024 | fig.savefig(
1025 |     png_path,
1026 |     dpi=PNG_DPI,
1027 |     bbox_inches=None,
1028 |     pad_inches=0,
1029 |     facecolor="white",
1030 | )
1031 |
1032 | fig.savefig(
1033 |     svg_path,
1034 |     bbox_inches=None,
1035 |     pad_inches=0,
1036 |     facecolor="white",
1037 | )
1038 |
1039 | fig.savefig(
1040 |     pdf_path,
1041 |     bbox_inches=None,
1042 |     pad_inches=0,
1043 |     facecolor="white",
1044 | )
1045 |
1046 | plt.close(fig)
1047 |
1048 | print(f"PNG: {png_path}")
1049 | print(f"SVG: {svg_path}")
1050 | print(f"PDF: {pdf_path}")
1051 |
1052 | print()
1053 | print("Reproducibility manifest")
1054 | print("------------------------")
1055 | print(f"Python: {platform.python_version()}")
1056 | print(f"Matplotlib: {mpl.__version__}")
1057 | print(f"Backend: {matplotlib.get_backend()}")
1058 | print(f"Font: {mpl.rcParams['font.family'][0]}")
1059 | print(
1060 |     f"Figure size: {FIGURE_WIDTH_CM:.1f} × "
1061 |     f"{FIGURE_HEIGHT_CM:.1f} cm"
1062 | )
1063 | print(f"PNG resolution: {PNG_DPI} dpi")
1064 | print("Outputs:")
1065 | print(f"  {svg_path.name}")
1066 | print(f"  {png_path.name}")
1067 | print(f"  {pdf_path.name}")
```

PNG, SVG, and PDF are generated from the same Matplotlib figure object.

The PNG is written at 300 dpi. SVG and PDF retain vector graphics and are therefore preferred when the schematic is placed into another publication-quality document.

The final terminal manifest records the actual Python version, Matplotlib version, backend, font, dimensions, and generated filenames for that run.

## How to modify the figure safely

The main rule is: **change one thing at a time and rerun the script immediately.**

For example, if a label is changed:

1. edit the wording in `make_figure.py`;
2. run `python make_figure.py`;
3. require both automated layout checks to report `PASS`;
4. inspect the rendered PNG or SVG visually; and
5. commit the source and regenerated outputs together.

Do not disable the audits merely to make a modified figure export successfully. A failed audit usually means that font metrics, wording, or geometry need to be adjusted.

## Exact line-numbered source

The listing below provides a direct reference from this walkthrough to every line in the canonical Python file.

```text
   1 | #!/usr/bin/env python3
   2 |
   3 | ###################################################################################
   4 | ## AUTHOR: Rhys T. White                                                         ##
   5 | ## AFFILIATION: New Zealand Institute for Public Health and Forensic Science     ##
   6 | ## TITLE: Clinical bacterial genomics hub-and-spoke schematic                    ##
   7 | ## FIGURE TYPE: Reusable conceptual schematic                                    ##
   8 | ## SCOPE: Cultured clinical bacterial isolates                                   ##
   9 | ## LICENSE: MIT                                                                  ##
  10 | ###################################################################################
  11 |
  12 | # SPDX-License-Identifier: MIT
  13 | #
  14 | # Copyright (c) 2026 Rhys Thomas White
  15 | #
  16 | # Permission is hereby granted, free of charge, to any person obtaining a copy
  17 | # of this software and associated documentation files (the "Software"), to deal
  18 | # in the Software without restriction, including without limitation the rights
  19 | # to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
  20 | # copies of the Software, and to permit persons to whom the Software is
  21 | # furnished to do so, subject to the following conditions:
  22 | #
  23 | # The above copyright notice and this permission notice shall be included in all
  24 | # copies or substantial portions of the Software.
  25 | #
  26 | # THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
  27 | # IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
  28 | # FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
  29 | # AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
  30 | # LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
  31 | # OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
  32 | # SOFTWARE.
  33 |
  34 | """
  35 | Supplementary code: reproducible conceptual schematic generator
  36 |
  37 | Title
  38 | -----
  39 | Clinical bacterial genomics hub-and-spoke schematic.
  40 |
  41 | Figure type
  42 | -----------
  43 | Reusable conceptual schematic.
  44 |
  45 | Purpose
  46 | -------
  47 | This script recreates a hub-and-spoke model for distributed genomic analysis
  48 | of cultured clinical bacterial isolates.
  49 |
  50 | The figure is intended for reuse in research proposals, presentations, reports,
  51 | and scientific publications. It is a conceptual schematic rather than a
  52 | graphical abstract.
  53 |
  54 | Scope
  55 | -----
  56 | The workflow represented here is deliberately narrow:
  57 |
  58 |     cultured clinical bacterial isolates
  59 |
  60 | The figure does not represent metagenomic sequencing, culture-independent
  61 | diagnostics, wastewater sequencing, viral genomic surveillance, or direct
  62 | sequencing from uncultured clinical material.
  63 |
  64 | It also does not imply that the depicted network is currently a routine,
  65 | nationally funded surveillance programme.
  66 |
  67 | Visual narrative
  68 | ----------------
  69 | Panel A shows the network architecture:
  70 |
  71 | 1. Diagnostic laboratories generate cultured bacterial isolates.
  72 | 2. Local sequencing provides rapid genomic triage close to the point of action.
  73 | 3. PHF Science provides specialist genomics capability when finer resolution
  74 |    or broader genomic context is required.
  75 | 4. The relationships between diagnostic laboratories and PHF Science are
  76 |    structurally equivalent and are therefore shown using neutral grey arrows.
  77 | 5. The Wellington callout provides an empirical proof-of-concept example.
  78 |
  79 | Panel B expands one spoke of the network:
  80 |
  81 | 1. Culture a clinical bacterial isolate.
  82 | 2. Sequence and perform a rapid local screen.
  83 | 3. Escalate sequence data and metadata when transmission is suspected.
  84 | 4. Resolve the event using high-resolution phylogenomics.
  85 | 5. Contextualise the result against relevant genomes.
  86 | 6. Return an interpreted result to the diagnostic laboratory.
  87 | 7. Use the result to support local infection prevention and control or
  88 |    public-health investigation.
  89 |
  90 | PHF Science also supports participating laboratories through shared methods,
  91 | training, and quality assurance.
  92 |
  93 | Evidence basis
  94 | --------------
  95 | The Wellington proof point refers to the published investigation of a
  96 | Klebsiella variicola neonatal intensive care unit outbreak.
  97 |
  98 | Within 48 hours of notification, clinical isolates had been subcultured and
  99 | sequenced locally. The initial genomic results identified two previously
 100 | unseen ST6385 isolates and raised suspicion of transmission. Subsequent
 101 | high-resolution analysis at ESR confirmed the outbreak.
 102 |
 103 | Reference:
 104 |
 105 |     White RT, et al. The rapid detection of a neonatal unit outbreak of a
 106 |     wild-type Klebsiella variicola using decentralized Oxford Nanopore
 107 |     sequencing. Antimicrobial Resistance & Infection Control. 2025;14:6.
 108 |     doi:10.1186/s13756-025-01529-2
 109 |
 110 | The callout is an empirical proof-of-concept example. It is not intended as a
 111 | guarantee that every future organism, laboratory, or investigation will achieve
 112 | the same turnaround time.
 113 |
 114 | Design logic
 115 | ------------
 116 | The visual language is deliberately restrained:
 117 |
 118 |     blue    diagnostic laboratories and locally generated genomic data
 119 |     orange  PHF Science and specialist genomic interpretation
 120 |     green   demonstrated capability and local action
 121 |     grey    structurally equivalent hub-and-spoke relationships
 122 |
 123 | The figure is snapped to a fixed layout grid. Text, boxes, arrows, and
 124 | inter-panel spacing use explicit coordinates rather than automatic layout.
 125 |
 126 | Sentence case is preferred over all-capital labels to improve readability.
 127 | Oxford commas are used in prose where appropriate.
 128 |
 129 | Outputs
 130 | -------
 131 | Running this script writes:
 132 |
 133 |     clinical_bacterial_genomics_hub_spoke.svg
 134 |     clinical_bacterial_genomics_hub_spoke.png
 135 |     clinical_bacterial_genomics_hub_spoke.pdf
 136 |
 137 | The files are written into the same directory as this script.
 138 |
 139 | Dependencies and reproducibility
 140 | --------------------------------
 141 | Required:
 142 |
 143 |     Python
 144 |     Matplotlib
 145 |
 146 | The script uses Matplotlib's non-interactive Agg backend so it can be run on
 147 | headless compute systems.
 148 |
 149 | The canonical repository build uses DejaVu Sans because it ships with
 150 | Matplotlib and therefore avoids dependence on locally installed proprietary or
 151 | system fonts.
 152 |
 153 | Repository build tested with:
 154 |
 155 |     Python:      3.10.14
 156 |     Matplotlib:  3.10.8
 157 |     backend:     Agg
 158 |     font:        DejaVu Sans
 159 |
 160 | Figure dimensions:
 161 |
 162 |     width:   17.4 cm
 163 |     height:  10.7 cm
 164 |
 165 | The PDF and SVG exports preserve vector elements. The PNG is exported at
 166 | 300 dpi.
 167 |
 168 | Layout validation
 169 | -----------------
 170 | Before any output is written, the script performs two automated layout checks:
 171 |
 172 | 1. Text-overlap audit
 173 |    Detects intersections between visible text bounding boxes.
 174 |
 175 | 2. Box-containment audit
 176 |    Confirms that text assigned to a visual container remains inside the
 177 |    container with an additional safety margin.
 178 |
 179 | The script raises RuntimeError and stops without generating outputs if either
 180 | audit fails. This is intentional: changes in fonts, package versions, wording,
 181 | or geometry should not silently create publication-quality layout defects.
 182 |
 183 | Reproduction
 184 | ------------
 185 | Run:
 186 |
 187 |     python make_figure.py
 188 |
 189 | Successful execution should report:
 190 |
 191 |     Text-overlap audit: PASS
 192 |     Box-containment audit: PASS
 193 |
 194 | followed by the generated output paths and a reproducibility manifest.
 195 |
 196 | License
 197 | -------
 198 | This code is released under the MIT License.
 199 | """
 200 |
 201 | from pathlib import Path
 202 | import platform
 203 |
 204 | import matplotlib
 205 | matplotlib.use("Agg")
 206 |
 207 | import matplotlib as mpl
 208 | import matplotlib.pyplot as plt
 209 | from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Circle
 210 | from matplotlib.transforms import Bbox
 211 |
 212 |
 213 | # ---------------------------------------------------------------------
 214 | # Output directory
 215 | # ---------------------------------------------------------------------
 216 |
 217 | HERE = Path(__file__).resolve().parent
 218 |
 219 | FIGURE_BASENAME = "clinical_bacterial_genomics_hub_spoke"
 220 |
 221 | TESTED_WITH = {
 222 |     "Python": "3.10.14",
 223 |     "Matplotlib": "3.10.8",
 224 |     "backend": "Agg",
 225 |     "font": "DejaVu Sans",
 226 | }
 227 |
 228 | FIGURE_WIDTH_CM = 17.4
 229 | FIGURE_HEIGHT_CM = 10.7
 230 | PNG_DPI = 300
 231 |
 232 |
 233 | # ---------------------------------------------------------------------
 234 | # Figure settings
 235 | # ---------------------------------------------------------------------
 236 |
 237 | CM = 1 / 2.54
 238 |
 239 | mpl.rcParams.update({
 240 |     "font.family": "DejaVu Sans",
 241 |     "font.size": 8.2,
 242 |     "pdf.fonttype": 42,
 243 |     "ps.fonttype": 42,
 244 |     "svg.fonttype": "none",
 245 | })
 246 |
 247 | fig = plt.figure(
 248 |     figsize=(FIGURE_WIDTH_CM * CM, FIGURE_HEIGHT_CM * CM),
 249 |     facecolor="white",
 250 | )
 251 |
 252 | ax = fig.add_axes([0, 0, 1, 1])
 253 | ax.set_xlim(0, 174)
 254 | ax.set_ylim(0, 107)
 255 | ax.axis("off")
 256 |
 257 |
 258 | # ---------------------------------------------------------------------
 259 | # Palette
 260 | # ---------------------------------------------------------------------
 261 |
 262 | BLUE = "#236FA8"
 263 | ORANGE = "#D96C0B"
 264 | GREEN = "#2F8F4E"
 265 |
 266 | TEXT = "#151515"
 267 | GREY = "#707070"
 268 | MID = "#A7A7A7"
 269 | LIGHT = "#E7E7E7"
 270 |
 271 | BLUE_TINT = "#F5F9FC"
 272 | ORANGE_TINT = "#FDF8F3"
 273 | GREEN_TINT = "#F4FAF6"
 274 |
 275 |
 276 | boxed_text = []
 277 |
 278 |
 279 | # ---------------------------------------------------------------------
 280 | # Drawing helpers
 281 | # ---------------------------------------------------------------------
 282 |
 283 | def rounded_box(
 284 |     x,
 285 |     y,
 286 |     width,
 287 |     height,
 288 |     edge,
 289 |     linewidth=1.1,
 290 |     radius=2.2,
 291 |     face="white",
 292 | ):
 293 |     patch = FancyBboxPatch(
 294 |         (x, y),
 295 |         width,
 296 |         height,
 297 |         boxstyle=f"round,pad=0,rounding_size={radius}",
 298 |         linewidth=linewidth,
 299 |         edgecolor=edge,
 300 |         facecolor=face,
 301 |         zorder=2,
 302 |     )
 303 |     ax.add_patch(patch)
 304 |     return patch
 305 |
 306 |
 307 | def arrow(
 308 |     x1,
 309 |     y1,
 310 |     x2,
 311 |     y2,
 312 |     colour,
 313 |     linewidth=1.2,
 314 |     style="-|>",
 315 |     scale=8.5,
 316 | ):
 317 |     patch = FancyArrowPatch(
 318 |         (x1, y1),
 319 |         (x2, y2),
 320 |         arrowstyle=style,
 321 |         mutation_scale=scale,
 322 |         linewidth=linewidth,
 323 |         color=colour,
 324 |         shrinkA=0,
 325 |         shrinkB=0,
 326 |         zorder=1,
 327 |     )
 328 |     ax.add_patch(patch)
 329 |     return patch
 330 |
 331 |
 332 | def text(
 333 |     x,
 334 |     y,
 335 |     label,
 336 |     size=8.2,
 337 |     weight="normal",
 338 |     colour=TEXT,
 339 |     ha="left",
 340 |     va="center",
 341 | ):
 342 |     return ax.text(
 343 |         x,
 344 |         y,
 345 |         label,
 346 |         fontsize=size,
 347 |         fontweight=weight,
 348 |         color=colour,
 349 |         ha=ha,
 350 |         va=va,
 351 |     )
 352 |
 353 |
 354 | def step_row(
 355 |     number_x,
 356 |     text_x,
 357 |     centre_y,
 358 |     number,
 359 |     heading,
 360 |     detail,
 361 |     accent,
 362 | ):
 363 |     circle = Circle(
 364 |         (number_x, centre_y),
 365 |         2.1,
 366 |         edgecolor=accent,
 367 |         facecolor="white",
 368 |         linewidth=1.0,
 369 |         zorder=4,
 370 |     )
 371 |     ax.add_patch(circle)
 372 |
 373 |     number_text = text(
 374 |         number_x,
 375 |         centre_y,
 376 |         str(number),
 377 |         size=7.2,
 378 |         weight="bold",
 379 |         colour=accent,
 380 |         ha="center",
 381 |     )
 382 |
 383 |     heading_text = text(
 384 |         text_x,
 385 |         centre_y + 1.15,
 386 |         heading,
 387 |         size=8.0,
 388 |         weight="bold",
 389 |     )
 390 |
 391 |     detail_text = text(
 392 |         text_x,
 393 |         centre_y - 1.30,
 394 |         detail,
 395 |         size=6.9,
 396 |         colour=GREY,
 397 |     )
 398 |
 399 |     return [
 400 |         number_text,
 401 |         heading_text,
 402 |         detail_text,
 403 |     ]
 404 |
 405 |
 406 | # =====================================================================
 407 | # Panel A
 408 | # =====================================================================
 409 |
 410 | text(8, 101.0, "A", size=10.8, weight="bold")
 411 | text(
 412 |     14,
 413 |     101.0,
 414 |     "Hub-and-spoke network",
 415 |     size=10.4,
 416 |     weight="bold",
 417 | )
 418 |
 419 |
 420 | # ---------------------------------------------------------------------
 421 | # Wellington proof point
 422 | # ---------------------------------------------------------------------
 423 |
 424 | proof = rounded_box(
 425 |     104,
 426 |     90.8,
 427 |     62,
 428 |     12.0,
 429 |     GREEN,
 430 |     linewidth=1.0,
 431 |     radius=2.1,
 432 |     face=GREEN_TINT,
 433 | )
 434 |
 435 | proof_text = [
 436 |     text(
 437 |         108,
 438 |         100.0,
 439 |         "Proven in Wellington",
 440 |         size=8.0,
 441 |         weight="bold",
 442 |         colour=GREEN,
 443 |     ),
 444 |     text(
 445 |         108,
 446 |         96.9,
 447 |         "Outbreak signal within 48 h",
 448 |         size=7.2,
 449 |     ),
 450 |     text(
 451 |         108,
 452 |         93.9,
 453 |         "with only two known cases",
 454 |         size=7.2,
 455 |     ),
 456 | ]
 457 |
 458 | boxed_text.append((proof, proof_text))
 459 |
 460 |
 461 | # ---------------------------------------------------------------------
 462 | # Diagnostic laboratory nodes
 463 | # ---------------------------------------------------------------------
 464 |
 465 | NODE_WIDTH = 32
 466 | NODE_HEIGHT = 11
 467 |
 468 | LEFT_X = 10
 469 | RIGHT_X = 132
 470 |
 471 | TOP_Y = 75.5
 472 | BOTTOM_Y = 55.5
 473 |
 474 |
 475 | def diagnostic_node(x, y, focal=False):
 476 |
 477 |     patch = rounded_box(
 478 |         x,
 479 |         y,
 480 |         NODE_WIDTH,
 481 |         NODE_HEIGHT,
 482 |         BLUE,
 483 |         linewidth=1.45 if focal else 1.0,
 484 |         radius=2.3,
 485 |         face=BLUE_TINT if focal else "white",
 486 |     )
 487 |
 488 |     labels = [
 489 |         text(
 490 |             x + NODE_WIDTH / 2,
 491 |             y + 6.8,
 492 |             "Diagnostic lab",
 493 |             size=8.7,
 494 |             weight="bold",
 495 |             colour=BLUE,
 496 |             ha="center",
 497 |         ),
 498 |         text(
 499 |             x + NODE_WIDTH / 2,
 500 |             y + 3.0,
 501 |             "cultured bacterial isolates",
 502 |             size=6.2,
 503 |             colour=GREY,
 504 |             ha="center",
 505 |         ),
 506 |     ]
 507 |
 508 |     boxed_text.append((patch, labels))
 509 |
 510 |
 511 | diagnostic_node(LEFT_X, TOP_Y, focal=True)
 512 | diagnostic_node(LEFT_X, BOTTOM_Y)
 513 | diagnostic_node(RIGHT_X, TOP_Y)
 514 | diagnostic_node(RIGHT_X, BOTTOM_Y)
 515 |
 516 |
 517 | # ---------------------------------------------------------------------
 518 | # PHF Science hub
 519 | # ---------------------------------------------------------------------
 520 |
 521 | HUB_X = 66
 522 | HUB_Y = 61.5
 523 | HUB_WIDTH = 42
 524 | HUB_HEIGHT = 22.5
 525 |
 526 | hub = rounded_box(
 527 |     HUB_X,
 528 |     HUB_Y,
 529 |     HUB_WIDTH,
 530 |     HUB_HEIGHT,
 531 |     ORANGE,
 532 |     linewidth=1.55,
 533 |     radius=3.0,
 534 |     face=ORANGE_TINT,
 535 | )
 536 |
 537 | hub_text = [
 538 |     text(
 539 |         HUB_X + HUB_WIDTH / 2,
 540 |         HUB_Y + 15.8,
 541 |         "PHF Science",
 542 |         size=11.4,
 543 |         weight="bold",
 544 |         colour=ORANGE,
 545 |         ha="center",
 546 |     ),
 547 |     text(
 548 |         HUB_X + HUB_WIDTH / 2,
 549 |         HUB_Y + 10.9,
 550 |         "specialist genomics hub",
 551 |         size=7.8,
 552 |         colour=GREY,
 553 |         ha="center",
 554 |     ),
 555 |     text(
 556 |         HUB_X + HUB_WIDTH / 2,
 557 |         HUB_Y + 5.7,
 558 |         "high-resolution analysis",
 559 |         size=8.1,
 560 |         weight="bold",
 561 |         ha="center",
 562 |     ),
 563 | ]
 564 |
 565 | boxed_text.append((hub, hub_text))
 566 |
 567 |
 568 | # ---------------------------------------------------------------------
 569 | # Hub-and-spoke connections
 570 | #
 571 | # All arrows are neutral grey because the four diagnostic laboratory
 572 | # relationships are structurally equivalent.
 573 | # ---------------------------------------------------------------------
 574 |
 575 | arrow(
 576 |     LEFT_X + NODE_WIDTH,
 577 |     TOP_Y + 5.5,
 578 |     HUB_X,
 579 |     HUB_Y + 16.0,
 580 |     MID,
 581 |     linewidth=1.0,
 582 |     style="<|-|>",
 583 |     scale=7.8,
 584 | )
 585 |
 586 | arrow(
 587 |     LEFT_X + NODE_WIDTH,
 588 |     BOTTOM_Y + 5.5,
 589 |     HUB_X,
 590 |     HUB_Y + 6.5,
 591 |     MID,
 592 |     linewidth=0.9,
 593 |     style="<|-|>",
 594 |     scale=7.4,
 595 | )
 596 |
 597 | arrow(
 598 |     HUB_X + HUB_WIDTH,
 599 |     HUB_Y + 16.0,
 600 |     RIGHT_X,
 601 |     TOP_Y + 5.5,
 602 |     MID,
 603 |     linewidth=0.9,
 604 |     style="<|-|>",
 605 |     scale=7.4,
 606 | )
 607 |
 608 | arrow(
 609 |     HUB_X + HUB_WIDTH,
 610 |     HUB_Y + 6.5,
 611 |     RIGHT_X,
 612 |     BOTTOM_Y + 5.5,
 613 |     MID,
 614 |     linewidth=0.9,
 615 |     style="<|-|>",
 616 |     scale=7.4,
 617 | )
 618 |
 619 |
 620 | # ---------------------------------------------------------------------
 621 | # Network proposition
 622 | # ---------------------------------------------------------------------
 623 |
 624 | text(
 625 |     87,
 626 |     49.3,
 627 |     (
 628 |         "Local speed at the endpoint. Specialist resolution, "
 629 |         "shared methods, and network context at the hub."
 630 |     ),
 631 |     size=7.8,
 632 |     colour=GREY,
 633 |     ha="center",
 634 | )
 635 |
 636 | ax.plot(
 637 |     [8, 166],
 638 |     [44.3, 44.3],
 639 |     color=LIGHT,
 640 |     linewidth=0.8,
 641 | )
 642 |
 643 |
 644 | # =====================================================================
 645 | # Panel B
 646 | # =====================================================================
 647 |
 648 | text(8, 40.2, "B", size=10.8, weight="bold")
 649 |
 650 | text(
 651 |     14,
 652 |     40.2,
 653 |     "Workflow for cultured clinical bacterial isolates",
 654 |     size=10.0,
 655 |     weight="bold",
 656 | )
 657 |
 658 |
 659 | # ---------------------------------------------------------------------
 660 | # Workflow grid
 661 | # ---------------------------------------------------------------------
 662 |
 663 | LAB_X = 8
 664 | LAB_WIDTH = 55
 665 |
 666 | GUTTER_LEFT = 69
 667 | GUTTER_RIGHT = 105
 668 |
 669 | PHF_X = 111
 670 | PHF_WIDTH = 55
 671 |
 672 | BOX_Y = 12.0
 673 | BOX_HEIGHT = 24.0
 674 |
 675 |
 676 | # ---------------------------------------------------------------------
 677 | # Diagnostic laboratory workflow
 678 | # ---------------------------------------------------------------------
 679 |
 680 | lab_box = rounded_box(
 681 |     LAB_X,
 682 |     BOX_Y,
 683 |     LAB_WIDTH,
 684 |     BOX_HEIGHT,
 685 |     BLUE,
 686 |     linewidth=1.25,
 687 |     radius=2.4,
 688 |     face=BLUE_TINT,
 689 | )
 690 |
 691 | lab_text = [
 692 |     text(
 693 |         LAB_X + 5,
 694 |         BOX_Y + 20.5,
 695 |         "Diagnostic lab",
 696 |         size=9.0,
 697 |         weight="bold",
 698 |         colour=BLUE,
 699 |     )
 700 | ]
 701 |
 702 | lab_text += step_row(
 703 |     LAB_X + 7,
 704 |     LAB_X + 13,
 705 |     BOX_Y + 15.2,
 706 |     1,
 707 |     "Culture",
 708 |     "clinical bacterial isolate",
 709 |     BLUE,
 710 | )
 711 |
 712 | lab_text += step_row(
 713 |     LAB_X + 7,
 714 |     LAB_X + 13,
 715 |     BOX_Y + 9.6,
 716 |     2,
 717 |     "Sequence and screen",
 718 |     "rapid local analysis",
 719 |     BLUE,
 720 | )
 721 |
 722 | lab_text += step_row(
 723 |     LAB_X + 7,
 724 |     LAB_X + 13,
 725 |     BOX_Y + 4.0,
 726 |     3,
 727 |     "Escalate",
 728 |     "suspected transmission",
 729 |     BLUE,
 730 | )
 731 |
 732 | boxed_text.append((lab_box, lab_text))
 733 |
 734 |
 735 | # ---------------------------------------------------------------------
 736 | # PHF Science workflow
 737 | # ---------------------------------------------------------------------
 738 |
 739 | phf_box = rounded_box(
 740 |     PHF_X,
 741 |     BOX_Y,
 742 |     PHF_WIDTH,
 743 |     BOX_HEIGHT,
 744 |     ORANGE,
 745 |     linewidth=1.25,
 746 |     radius=2.4,
 747 |     face=ORANGE_TINT,
 748 | )
 749 |
 750 | phf_text = [
 751 |     text(
 752 |         PHF_X + 5,
 753 |         BOX_Y + 20.5,
 754 |         "PHF Science",
 755 |         size=9.0,
 756 |         weight="bold",
 757 |         colour=ORANGE,
 758 |     )
 759 | ]
 760 |
 761 | phf_text += step_row(
 762 |     PHF_X + 7,
 763 |     PHF_X + 13,
 764 |     BOX_Y + 15.2,
 765 |     4,
 766 |     "Resolve",
 767 |     "high-resolution phylogenomics",
 768 |     ORANGE,
 769 | )
 770 |
 771 | phf_text += step_row(
 772 |     PHF_X + 7,
 773 |     PHF_X + 13,
 774 |     BOX_Y + 9.6,
 775 |     5,
 776 |     "Contextualise",
 777 |     "compare relevant genomes",
 778 |     ORANGE,
 779 | )
 780 |
 781 | phf_text += step_row(
 782 |     PHF_X + 7,
 783 |     PHF_X + 13,
 784 |     BOX_Y + 4.0,
 785 |     6,
 786 |     "Return",
 787 |     "interpreted result",
 788 |     ORANGE,
 789 | )
 790 |
 791 | boxed_text.append((phf_box, phf_text))
 792 |
 793 |
 794 | # ---------------------------------------------------------------------
 795 | # Data exchange
 796 | # ---------------------------------------------------------------------
 797 |
 798 | DATA_Y = 28.0
 799 | RETURN_Y = 19.7
 800 |
 801 | arrow(
 802 |     GUTTER_LEFT,
 803 |     DATA_Y,
 804 |     GUTTER_RIGHT,
 805 |     DATA_Y,
 806 |     BLUE,
 807 |     linewidth=1.6,
 808 |     scale=9.5,
 809 | )
 810 |
 811 | text(
 812 |     (GUTTER_LEFT + GUTTER_RIGHT) / 2,
 813 |     DATA_Y + 3.2,
 814 |     "sequence data + metadata",
 815 |     size=7.5,
 816 |     weight="bold",
 817 |     colour=BLUE,
 818 |     ha="center",
 819 | )
 820 |
 821 | arrow(
 822 |     GUTTER_RIGHT,
 823 |     RETURN_Y,
 824 |     GUTTER_LEFT,
 825 |     RETURN_Y,
 826 |     ORANGE,
 827 |     linewidth=1.6,
 828 |     scale=9.5,
 829 | )
 830 |
 831 | text(
 832 |     (GUTTER_LEFT + GUTTER_RIGHT) / 2,
 833 |     RETURN_Y - 3.2,
 834 |     "interpretation + context",
 835 |     size=7.5,
 836 |     weight="bold",
 837 |     colour=ORANGE,
 838 |     ha="center",
 839 | )
 840 |
 841 |
 842 | # ---------------------------------------------------------------------
 843 | # Local action
 844 | # ---------------------------------------------------------------------
 845 |
 846 | action = rounded_box(
 847 |     8,
 848 |     5.4,
 849 |     158,
 850 |     4.8,
 851 |     GREEN,
 852 |     linewidth=1.0,
 853 |     radius=1.8,
 854 |     face=GREEN_TINT,
 855 | )
 856 |
 857 | action_text = text(
 858 |     87,
 859 |     7.8,
 860 |     (
 861 |         "Act locally  •  IPC or public health investigation  •  "
 862 |         "confirm or exclude transmission, and target response"
 863 |     ),
 864 |     size=6.9,
 865 |     weight="bold",
 866 |     colour=GREEN,
 867 |     ha="center",
 868 | )
 869 |
 870 | boxed_text.append((action, [action_text]))
 871 |
 872 |
 873 | # ---------------------------------------------------------------------
 874 | # Network benefits
 875 | # ---------------------------------------------------------------------
 876 |
 877 | benefits = [
 878 |     (28, "Faster local response"),
 879 |     (69, "National context"),
 880 |     (110, "Shared capability"),
 881 |     (150, "Greater resilience"),
 882 | ]
 883 |
 884 | for x, label in benefits:
 885 |     text(
 886 |         x,
 887 |         2.1,
 888 |         label,
 889 |         size=7.35,
 890 |         weight="bold",
 891 |         ha="center",
 892 |     )
 893 |
 894 |
 895 | # =====================================================================
 896 | # Layout validation
 897 | # =====================================================================
 898 |
 899 | fig.canvas.draw()
 900 | renderer = fig.canvas.get_renderer()
 901 |
 902 |
 903 | # ---------------------------------------------------------------------
 904 | # Text-to-text overlap audit
 905 | # ---------------------------------------------------------------------
 906 |
 907 | all_text = [
 908 |     item
 909 |     for item in ax.texts
 910 |     if item.get_visible()
 911 | ]
 912 |
 913 | overlaps = []
 914 |
 915 | for i, first in enumerate(all_text):
 916 |
 917 |     first_box = first.get_window_extent(renderer=renderer)
 918 |
 919 |     for second in all_text[i + 1:]:
 920 |
 921 |         second_box = second.get_window_extent(renderer=renderer)
 922 |
 923 |         intersection = Bbox.intersection(
 924 |             first_box,
 925 |             second_box,
 926 |         )
 927 |
 928 |         if (
 929 |             intersection is not None
 930 |             and intersection.width > 1
 931 |             and intersection.height > 1
 932 |         ):
 933 |             overlaps.append(
 934 |                 (
 935 |                     first.get_text(),
 936 |                     second.get_text(),
 937 |                 )
 938 |             )
 939 |
 940 |
 941 | # ---------------------------------------------------------------------
 942 | # Text containment audit
 943 | # ---------------------------------------------------------------------
 944 |
 945 | containment_failures = []
 946 |
 947 | for patch, labels in boxed_text:
 948 |
 949 |     x = patch.get_x()
 950 |     y = patch.get_y()
 951 |
 952 |     width = patch.get_width()
 953 |     height = patch.get_height()
 954 |
 955 |     lower_left = ax.transData.transform(
 956 |         (x, y)
 957 |     )
 958 |
 959 |     upper_right = ax.transData.transform(
 960 |         (x + width, y + height)
 961 |     )
 962 |
 963 |     safe_box = Bbox.from_extents(
 964 |         lower_left[0] + 3,
 965 |         lower_left[1] + 3,
 966 |         upper_right[0] - 3,
 967 |         upper_right[1] - 3,
 968 |     )
 969 |
 970 |     for label in labels:
 971 |
 972 |         label_box = label.get_window_extent(
 973 |             renderer=renderer
 974 |         )
 975 |
 976 |         contained = (
 977 |             label_box.x0 >= safe_box.x0
 978 |             and label_box.x1 <= safe_box.x1
 979 |             and label_box.y0 >= safe_box.y0
 980 |             and label_box.y1 <= safe_box.y1
 981 |         )
 982 |
 983 |         if not contained:
 984 |             containment_failures.append(
 985 |                 label.get_text()
 986 |             )
 987 |
 988 |
 989 | # ---------------------------------------------------------------------
 990 | # Fail loudly if layout changes unexpectedly
 991 | # ---------------------------------------------------------------------
 992 |
 993 | if overlaps:
 994 |     raise RuntimeError(
 995 |         "Text-overlap audit failed:\n"
 996 |         + "\n".join(
 997 |             f"  {first!r} overlaps {second!r}"
 998 |             for first, second in overlaps
 999 |         )
1000 |     )
1001 |
1002 | if containment_failures:
1003 |     raise RuntimeError(
1004 |         "Box-containment audit failed:\n"
1005 |         + "\n".join(
1006 |             f"  {label!r}"
1007 |             for label in containment_failures
1008 |         )
1009 |     )
1010 |
1011 |
1012 | print("Text-overlap audit: PASS")
1013 | print("Box-containment audit: PASS")
1014 |
1015 |
1016 | # =====================================================================
1017 | # Export
1018 | # =====================================================================
1019 |
1020 | png_path = HERE / "clinical_bacterial_genomics_hub_spoke.png"
1021 | svg_path = HERE / "clinical_bacterial_genomics_hub_spoke.svg"
1022 | pdf_path = HERE / "clinical_bacterial_genomics_hub_spoke.pdf"
1023 |
1024 | fig.savefig(
1025 |     png_path,
1026 |     dpi=PNG_DPI,
1027 |     bbox_inches=None,
1028 |     pad_inches=0,
1029 |     facecolor="white",
1030 | )
1031 |
1032 | fig.savefig(
1033 |     svg_path,
1034 |     bbox_inches=None,
1035 |     pad_inches=0,
1036 |     facecolor="white",
1037 | )
1038 |
1039 | fig.savefig(
1040 |     pdf_path,
1041 |     bbox_inches=None,
1042 |     pad_inches=0,
1043 |     facecolor="white",
1044 | )
1045 |
1046 | plt.close(fig)
1047 |
1048 | print(f"PNG: {png_path}")
1049 | print(f"SVG: {svg_path}")
1050 | print(f"PDF: {pdf_path}")
1051 |
1052 | print()
1053 | print("Reproducibility manifest")
1054 | print("------------------------")
1055 | print(f"Python: {platform.python_version()}")
1056 | print(f"Matplotlib: {mpl.__version__}")
1057 | print(f"Backend: {matplotlib.get_backend()}")
1058 | print(f"Font: {mpl.rcParams['font.family'][0]}")
1059 | print(
1060 |     f"Figure size: {FIGURE_WIDTH_CM:.1f} × "
1061 |     f"{FIGURE_HEIGHT_CM:.1f} cm"
1062 | )
1063 | print(f"PNG resolution: {PNG_DPI} dpi")
1064 | print("Outputs:")
1065 | print(f"  {svg_path.name}")
1066 | print(f"  {png_path.name}")
1067 | print(f"  {pdf_path.name}")
```

**Canonical source length: 1067 lines.**

The Python script remains the source of truth. This walkthrough explains that source but does not replace it.
