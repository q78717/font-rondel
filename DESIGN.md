# Design — Rondel

## 1. Introduction
Rondel is a geometric display typeface family in which every letter, figure, and symbol lives inside one shared bounding circle and is constructed exclusively from circular arcs and straight lines. Strokes that reach the circle boundary are trimmed by it, producing curved outer terminals as the family's signature motif.

## 2. Tech Stack
- **Language**: Python 3.13
- **Outline Synthesis**: `skia-pathops` (boolean clipping, stroke expansion, overlap removal), `fontTools` (`FontBuilder`, `Cu2QuPen`, pens), `ufoLib2`
- **Font Compilation & Hinting**: `gftools builder`, `fontmake`, `ufo2ft`, `ttfautohint-py`
- **Proofs, Specimen & QA**: [`font-tools`](https://github.com/q78717/font-tools), `fontspector`, `FontBakery`, `diffenator3`
- **License**: SIL Open Font License 1.1 (`OFL.txt`)

## 3. Technical Architecture
- **Shared-Circle Geometry**: All glyphs are drawn in unit space (`R = 1.0`, stroke width `W = 0.17`, ink radius `D = R + W/2`) and scaled to `UPM = 1000` (`S = 400`). Capitals and figures fill the outer circle; lowercase sits on a concentric x-circle (`XR = 0.5`) with ascenders and descenders extending to the outer circle.
- **Three Styles**:
  - **Rondel**: Open glyphs with proportional spacing, kerning, and monograms.
  - **Rondel Ring**: Monospaced glyphs enclosed in a visible ring, with monograms.
  - **Rondel Coin**: Monospaced glyphs knocked out of a solid disc (no monograms).
- **Monograms**: Contextual alternates and standard ligatures turn 1–3 A–Z letters wrapped in `<...>` into a fused overlapping-circle medallion (vesica piscis for 2 letters, overlapping chain for 3).
- **Character Set**: Google Fonts Latin Core (Western, Central, and Eastern European Latin, punctuation, currency, and arc/line diacritics).

## 4. Repository Layout (Google Fonts Template)
```text
font-rondel/
├── .github/workflows/            # CI build/test, GitHub Pages specimen, Release packaging
├── AUTHORS.txt / CONTRIBUTORS.txt
├── DESIGN.md                     # This document
├── Makefile                      # Shared targets from font-tools (.font-tools.mk)
├── OFL.txt                       # SIL Open Font License 1.1
├── README.md
├── requirements.in / requirements.txt / requirements-qa.txt
├── documentation/
│   ├── images/                   # README specimen images
│   └── specimen/index.html       # Self-contained interactive specimen
├── fonts/
│   ├── ttf/                      # Compiled TrueType fonts (Regular, Ring, Coin)
│   └── webfonts/                 # Compiled WOFF2 webfonts
└── sources/
    ├── build.sh                  # Single-command build pipeline
    ├── build_rondel.py           # Parametric glyph geometry & UFO generator
    ├── build_specimen.py         # Specimen compiler
    ├── config.yaml / config-ring.yaml / config-coin.yaml
    ├── specimen_template.html
    ├── tools/                    # README image renderer and helper utilities
    └── ufo/                      # Generated UFO sources
```

## 5. Build & QA Verification
- **Build All Artifacts**: `make build` (or `./sources/build.sh`)
- **Regenerate Documentation Images**: `make images`
- **Google Fonts QA**: `make test` (`fontspector`), `make qa` (`FontBakery`), `make proof` (`diffenator3`)
