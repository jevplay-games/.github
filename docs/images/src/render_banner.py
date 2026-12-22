"""Draw docs/images/banner.png, the pixel-window banner on this repository's README.

Run from the repository root:

    python3 -m pip install resvg-py
    python3 docs/images/src/render_banner.py

It writes docs/images/src/banner.svg (the source of the picture) and docs/images/banner.png (2560x840). Text uses the
Inter and VT323 files in profile/assets/src/fonts, never system fonts. The robot is copied from
profile/assets/src/banner.html, so Jev is the same drawing everywhere.
"""
from math import hypot
from pathlib import Path
import re

import resvg_py

ROOT = Path(__file__).resolve().parents[3]
FONTS = ROOT / "profile/assets/src/fonts"
OUT = ROOT / "docs/images"
PINK, INK, MAGENTA, GREY, PAPER = "#F386A1", "#1E1E1E", "#E551BA", "#DEDEDE", "#FEFEFE"
W, H = 1280, 420
PIXEL_ADVANCE = 0.4  # VT323 is monospaced: every glyph is 0.4 em wide.


def text_width(value, size):
    # VT323 has an fi ligature, so that pair takes one cell.
    return round((len(value) - value.count("fi")) * size * PIXEL_ADVANCE)


def text(x, y, value, size, fill=INK, spacing=0, anchor="start"):
    value = value.replace("&", "&amp;")
    return (f'<text x="{x}" y="{y}" font-family="VT323" font-size="{size}" fill="{fill}" '
            f'letter-spacing="{spacing}" text-anchor="{anchor}">{value}</text>')


def rect(x, y, w, h, fill, stroke=None):
    # Strokes sit on half pixels so a 1px line stays 1px.
    if stroke:
        return f'<rect x="{x + .5}" y="{y + .5}" width="{w - 1}" height="{h - 1}" fill="{fill}" stroke="{stroke}"/>'
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}"/>'


def window(x, y, w, h, title):
    return "".join([
        rect(x + 3, y + 3, w, h, INK), rect(x, y, w, h, PAPER, INK), rect(x + 3, y + 3, w - 6, h - 6, GREY),
        rect(x, y, w, 26, INK), text(x + 9, y + 19, title, 20, PAPER), text(x + w - 9, y + 19, "_ x", 20, PAPER, anchor="end"),
    ])


def halftone(cx, cy, radius):
    dots = []
    for px in range(37, W - 34, 6):
        for py in range(33, H - 30, 6):
            strength = 1 - hypot(px - cx, py - cy) / radius
            if strength > 0.05:
                dots.append(f'<circle cx="{px}" cy="{py}" r="{.4 + 1.5 * strength:.2f}"/>')
    return f'<g fill="{INK}" opacity=".6">{"".join(dots)}</g>'


def corner(x, y, dx, dy):
    return f'<path d="M{x + 10 * dx} {y}H{x}V{y + 10 * dy}" fill="none" stroke="{INK}"/>'


source = (ROOT / "profile/assets/src/banner.html").read_text(encoding="utf-8")
robot = re.search(r'<svg class="robot"[^>]*>(.*?)</svg>', source, re.S).group(1)

parts = [rect(0, 0, W, H, PINK)]
parts += [corner(12.5, 10.5, 1, 1), corner(W - 12.5, 10.5, -1, 1), corner(12.5, H - 10.5, 1, -1), corner(W - 12.5, H - 10.5, -1, -1)]
parts.append(f'<defs><pattern id="dots" width="6" height="6" patternUnits="userSpaceOnUse"><circle cx="3" cy="3" r=".65" fill="{INK}"/></pattern></defs>')
parts.append(f'<rect x="34" y="30" width="{W - 68}" height="{H - 60}" fill="url(#dots)" opacity=".4"/>')
parts += [halftone(1180, 90, 200), halftone(80, 390, 170)]
parts.append(f'<rect x="34.5" y="30.5" width="{W - 69}" height="{H - 61}" fill="none" stroke="{INK}"/>')

tag = "JEVPLAY.GAMES/.GITHUB"
parts += [rect(34, 30, 20 + len(tag) * 9, 30, INK),
          f'<rect x="36.5" y="32.5" width="{15 + len(tag) * 9}" height="25" fill="none" stroke="{PINK}" stroke-dasharray="1 2"/>',
          text(44, 51, tag, 20, PINK, spacing=1)]
parts.append(f'<text x="78" y="196" font-family="Inter" font-weight="700" font-size="92" letter-spacing="-4.6" fill="{INK}">jevplay.games</text>')

slogan = "Organization profile and community health files"
parts += [rect(82, 226, 16 + text_width(slogan, 26), 38, INK), text(90, 252, slogan, 26, PAPER)]
x = 82
for chip in ["+profile", "+contributing", "+security", "+support", "+issue forms"]:
    width = 18 + text_width(chip, 24)
    parts += [rect(x, 284, width, 32, GREY, INK), text(x + 9, 307, chip, 24)]
    x += width + 8

parts.append(window(826, 74, 300, 186, "COMMUNITY FILES"))
for row, name in enumerate(["CONTRIBUTING.md", "CODE_OF_CONDUCT.md", "SECURITY.md", "SUPPORT.md"]):
    y = 114 + row * 35
    if row == 0:  # The one magenta highlight in the picture.
        parts.append(f'<rect x="837.5" y="{y - .5}" width="277" height="31" fill="{PINK}" stroke="{MAGENTA}" stroke-width="3"/>')
    parts += [text(848, y + 22, "[x]", 24), text(892, y + 22, name, 24)]

parts.append(window(1010, 246, 206, 110, "JEV"))
parts.append(f'<svg x="1024" y="281" width="86" height="66" viewBox="0 0 86 66" shape-rendering="crispEdges">{robot}</svg>')
parts += [text(1122, 311, "PLAY FAIR,", 18), text(1122, 329, "HUMAN.", 18)]

svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" '
       f'aria-label="jevplay.games organization profile and community health files">{"".join(parts)}</svg>\n')
(OUT / "src/banner.svg").write_text(svg, encoding="utf-8")
png = resvg_py.svg_to_bytes(svg_string=svg, zoom=2, skip_system_fonts=True,
                            font_files=[str(FONTS / "Inter-Bold.ttf"), str(FONTS / "VT323-Regular.ttf")])
(OUT / "banner.png").write_bytes(bytes(png))
