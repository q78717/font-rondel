#!/usr/bin/env python3
"""Fast preview of glyph functions straight from the construction kit (no font build)."""
import os
import sys

from PIL import Image, ImageDraw
from font_tools.palette import LINE, NAVY, OFF, RED
from font_tools.preview import Flat, mask

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import build_rondel as B  # noqa: E402

__all__ = ["Flat", "render"]


def render(fns, out, px=220, labels=None):
    n = len(fns)
    img = Image.new("RGB", (n * px, px + 20), OFF)
    d = ImageDraw.Draw(img)
    sc = px / 2.4
    for i, fn in enumerate(fns):
        g = B.G()
        fn(g)
        pen = Flat()
        g.outline().draw(pen)
        ox, oy = i * px + px / 2, 10 + px / 2
        r = B.D * sc
        d.ellipse([ox - r, oy - r, ox + r, oy + r], outline=LINE)
        img.paste(NAVY, (0, 0), mask(pen.contours, img.size, ox, oy, sc).convert("L"))
        if labels:
            d.text((i * px + 4, 2), labels[i], fill=RED)
    img.save(out)
    print(out)
