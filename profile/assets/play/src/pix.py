"""Tiny indexed-colour pixel canvas. One canvas pixel = one art pixel; nothing is ever blended."""
import numpy as np
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

FONTS = Path(__file__).resolve().parent / "../../src/fonts"   # the profile's existing font files
INTER, VT323 = FONTS / "Inter-Bold.ttf", FONTS / "VT323-Regular.ttf"
HEX = {"P": "#F386A1", "K": "#1E1E1E", "G": "#DEDEDE", "W": "#FEFEFE", "M": "#E551BA"}
KEYS = "PKGWM"
RGB = np.array([[int(HEX[k][i:i + 2], 16) for i in (1, 3, 5)] + [255] for k in KEYS] + [[0, 0, 0, 0]], np.uint8)
IDX = {k: i for i, k in enumerate(KEYS)} | {".": 5, " ": 5}

# Screens: which pixels of a shape take the second colour.
SCREEN = {
    "dots": lambda x, y: (y % 4 == 0) & (x % 4 == 0) | (y % 4 == 2) & (x % 4 == 2),
    "half": lambda x, y: (x + y) % 2 == 0,
    "rows": lambda x, y: y % 2 == 0,
    "diag": lambda x, y: (x + y) % 4 == 0,
}


class Art:
    def __init__(self, w, h, fill="."):
        self.w, self.h = w, h
        self.a = np.full((h, w), IDX[fill], np.uint8)
        self.yy, self.xx = np.mgrid[0:h, 0:w]

    def put(self, mask, col):
        """Paint a mask. col is 'K', or 'P/K:dots' for pink screened with ink."""
        base, _, rest = col.partition("/")
        if base != ".":
            self.a[mask] = IDX[base]
        if rest:
            over, screen = rest.split(":")
            self.a[mask & SCREEN[screen](self.xx, self.yy)] = IDX[over]
        return mask

    def rect(self, x, y, w, h, col, cut=0):
        m = (self.xx >= x) & (self.xx < x + w) & (self.yy >= y) & (self.yy < y + h)
        if cut:   # notched pixel corners
            dx = np.minimum(self.xx - x, x + w - 1 - self.xx)
            dy = np.minimum(self.yy - y, y + h - 1 - self.yy)
            m &= dx + dy >= cut
        return self.put(m, col)

    def disc(self, cx, cy, rx, col, ry=None):
        ry = rx if ry is None else ry
        return self.put(((self.xx - cx) / rx) ** 2 + ((self.yy - cy) / ry) ** 2 <= 1, col)

    def halftone(self, mask, level, col="K", pitch=6):
        """Staggered dot screen; level(x, y) in 0..1 picks one of four hand-set dot sizes."""
        dots = [[], [(0, 0)], [(0, 0), (1, 0), (0, 1), (1, 1)],
                [(0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)],
                [(i, j) for i in (-1, 0, 1, 2) for j in (-1, 0, 1, 2) if (i in (0, 1)) or (j in (0, 1))]]
        for y in range(0, self.h, pitch // 2):
            for x in range((y % pitch), self.w, pitch):
                for i, j in dots[int(np.clip(level(x, y) * 4.99, 0, 4))]:
                    if 0 <= x + i < self.w and 0 <= y + j < self.h and mask[y + j, x + i]:
                        self.a[y + j, x + i] = IDX[col]

    def _draw(self, fn, col):
        im = Image.new("1", (self.w, self.h))
        fn(ImageDraw.Draw(im))
        return self.put(np.array(im), col)

    def poly(self, pts, col):
        return self._draw(lambda d: d.polygon(pts, fill=1), col)

    def line(self, pts, col, w=1):
        """Polyline with a square w-pixel nib."""
        def fn(d):
            for i in range(w):
                for j in range(w):
                    d.line([(x + i - w // 2, y + j - w // 2) for x, y in pts], fill=1)
        return self._draw(fn, col)

    def sprite(self, x, y, rows, swap=None, flip=False):
        for j, row in enumerate(rows):
            for i, ch in enumerate(row[::-1] if flip else row):
                ch = (swap or {}).get(ch, ch)
                if ch not in ". " and 0 <= x + i < self.w and 0 <= y + j < self.h:
                    self.a[y + j, x + i] = IDX[ch]

    def digits(self, x, y, text, col):
        for ch in str(text):
            self.sprite(x, y, [r.replace("#", col) for r in DIGITS[ch]])
            x += len(DIGITS[ch][0]) + 1
        return x

    def type(self, cx, cy, text, size, col, font=INTER):
        """Inter snapped to the art grid (no anti-aliasing), centred on cx, cy."""
        f = ImageFont.truetype(str(font), size)
        im = Image.new("1", (size * len(text) + 4, size * 2))
        d = ImageDraw.Draw(im); d.fontmode = "1"
        d.text((2, 2), text, fill=1, font=f)
        ink = np.array(im.crop(im.getbbox()))
        h, w = ink.shape
        x, y = int(np.floor(cx - w / 2 + 1)), int(np.floor(cy - h / 2 + 1))
        m = np.zeros((self.h, self.w), bool); m[y:y + h, x:x + w] = ink
        return self.put(m, col)

    def outline(self, col, diag=False):
        """Ring every opaque pixel with one pixel of col."""
        on = self.a != 5
        p = np.pad(on, 1)
        g = p[:-2, 1:-1] | p[2:, 1:-1] | p[1:-1, :-2] | p[1:-1, 2:]
        if diag:
            g |= p[:-2, :-2] | p[2:, 2:] | p[:-2, 2:] | p[2:, :-2]
        self.a[g & ~on] = IDX[col]
        return self

    def paste(self, other, x=0, y=0):
        for j in range(max(0, -y), min(other.h, self.h - y)):
            x0, x1 = max(0, -x), min(other.w, self.w - x)
            src = other.a[j, x0:x1]
            dst = self.a[y + j, x + x0:x + x1]
            dst[src != 5] = src[src != 5]

    def shadow(self, other, x, y, col="K"):
        s = Art(other.w, other.h)
        s.a[other.a != 5] = IDX[col]
        self.paste(s, x, y)

    def render(self, k):
        return Image.fromarray(RGB[self.a].repeat(k, 0).repeat(k, 1), "RGBA")


_D = """
.###. .##.. ####. ####. ##.## ##### .###. ##### .###. .###.
##.## ###.. ...## ...## ##.## ##... ##... ...## ##.## ##.##
##.## .##.. ...## ...## ##.## ##... ##... ...## ##.## ##.##
##.## .##.. .###. .###. ##### ####. ####. ..##. .###. .####
##.## .##.. ##... ...## ...## ...## ##.## ..##. ##.## ...##
##.## .##.. ##... ...## ...## ...## ##.## .##.. ##.## ...##
.###. ####. ##### ####. ...## ####. .###. .##.. .###. .###.
""".split()
DIGITS = {str(i): _D[i::10] for i in range(10)}
DIGITS["1"] = [r[:4] for r in DIGITS["1"]]


def label(img, text, font, size, left, base, fill, tracking=0.0):
    """Smooth type at output resolution (Inter titles, VT323 UI), as on the site."""
    f = ImageFont.truetype(str(font), size)
    d, x = ImageDraw.Draw(img), left
    for a, b in zip(text, text[1:] + " "):
        d.text((x, base), a, font=f, fill=HEX[fill], anchor="ls")
        x += f.getlength(a + b) - f.getlength(b) + tracking * size
    return x
