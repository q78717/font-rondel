#!/usr/bin/env python3
"""Render the README images in documentation/images/ from the built fonts (`make images`)."""
import os

from font_tools.grid import grid, printing_chars
from font_tools.palette import DENIM, RED
from font_tools.raster import line as _line
from font_tools.raster import save_rows

R = "fonts/ttf/Rondel-Regular.ttf"
RING = "fonts/ttf/RondelRing-Regular.ttf"
COIN = "fonts/ttf/RondelCoin-Regular.ttf"
OUT = "documentation/images"


def line(font, text, px, **kw):
    return _line(font, text, px, asc=780, desc=300, **kw)


def main():
    save_rows([line(R, "Rondel", 220, pad=40), line(R, "Every glyph in one circle, from arcs and lines.", 46, pad=40),
               line(R, "<RV> <OC> <JFK>", 120, color=RED, pad=40)], os.path.join(OUT, "rondel-banner.png"))
    save_rows([line(R, "Rondel  Round & round 2026", 84, pad=30), line(RING, "RING 360", 84, color=DENIM, pad=30),
               line(COIN, "Coin @ 50%", 84, color=RED, pad=30)], os.path.join(OUT, "styles.png"))
    save_rows([line(R, "<A> <RV> <AB> <OC> <JD>", 130, pad=30), line(R, "<LBJ> <SPQ> <JFK> <MK> <Q>", 130, pad=30)],
              os.path.join(OUT, "monograms.png"))
    save_rows([line(R, "Žluťoučký kůň úpěl ďábelské ódy", 64, pad=30),
               line(R, "Zażółć gęślą jaźń · Árvíztűrő tükörfúrógép", 64, pad=30),
               line(R, "Çok güzel İstanbul · Ærøskøbing · Œuvre", 64, pad=30),
               line(R, "«Quotes» “curly” — £12 €34 ¥56 © ®", 64, pad=30)], os.path.join(OUT, "languages.png"))
    # one cell per glyph, with the shared construction circle: ink radius D, centre BASE_U
    # above the baseline (font units)
    px, sc, d, base_u = 90, 90 / 1000, 430, 230
    grid(R, printing_chars(R), os.path.join(OUT, "glyphs.png"), px=px, cols=20,
         cell_w=2 * d * sc + 40, cell_h=2 * d * sc + 50, baseline=20 + d * sc + base_u * sc, circle=(base_u, d))


if __name__ == "__main__":
    main()
