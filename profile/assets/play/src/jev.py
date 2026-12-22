"""Jev, the robot, plus the toy-box of game pieces shared by the masthead and the tiles."""
from pix import Art


def frame(w, h, ground):
    """Pixel window edge: ink line, paper bevel, hard drop shadow. Transparent outside."""
    c = Art(w, h)
    c.rect(2, 2, w - 2, h - 2, "K", 1)
    c.rect(0, 0, w - 2, h - 2, "K", 1); c.rect(1, 1, w - 4, h - 4, "W"); c.rect(2, 2, w - 6, h - 6, ground)
    return c

FACES = {   # 18 x 11 screens
"happy": """
..................
..KKK........KKK..
..KWK........KWK..
..KKK........KKK..
..KKK........KKK..
..................
.P..K........K..P.
PPP.KK......KK.PPP
.P...KKKKKKKK...P.
......KKKKKK......
..................""",
"joy": """
..................
...KK........KK...
..KKKK......KKKK..
.KK..KK....KK..KK.
.K....K....K....K.
..................
PP..KKKKKKKKKK..PP
PP..KKKKKKKKKK..PP
.....KKPPPPKK.....
......KKKKKK......
..................""",
"worry": """
....K........K....
..KK..........KK..
.KWWK........KWWK.
.KWWK........KWWK.
.KKKK........KKKK.
.KKKK........KKKK.
..................
......KKKKKK......
.....KK.KK.KK.....
.....K..KK..K.....
..................""",
"side": """
..................
..KKKK......KKKK..
..KWWK......KWWK..
..KKKK......KKKK..
..KKKK......KKKK..
..................
.........KKKKK.PP.
PP......KK...K.PP.
PP...KKKK.........
..................
..................""",
"think": """
.KKKK.............
.............KKKK.
..KKKK......KKKK..
..WWKK......WWKK..
..WWKK......WWKK..
..KKKK......KKKK..
..................
PP......K..K....PP
PP.......KKK....PP
..................
..................""",
}
FACES = {k: v.split() for k, v in FACES.items()}


def head(face="happy", mask=False, tip="P"):
    """40 x 31, chin at the bottom edge."""
    c = Art(40, 31)
    c.rect(17, 0, 6, 6, "K", 1); c.rect(18, 1, 4, 4, tip); c.rect(18, 1, 2, 2, "W")
    c.rect(19, 6, 2, 3, "K")
    for x, n in ((3, 0), (34, 38)):
        c.rect(x, 13, 3, 13, "K"); c.rect(n, 16, 2, 7, "K")
        c.rect(1 if x == 3 else 37, 16, 2, 7, "K"); c.rect(x + 1, 16, 1, 7, "P")
    c.rect(6, 8, 28, 22, "K", 3)
    c.rect(10, 9, 9, 1, "G"); c.rect(8, 11, 1, 3, "G")
    c.rect(9, 11, 22, 17, "P", 2)
    c.rect(10, 26, 20, 1, "P/K:half")
    c.rect(11, 13, 18, 12, "W", 1)
    if mask:
        c.rect(11, 13, 18, 6, "K"); c.rect(13, 14, 4, 4, "W"); c.rect(23, 14, 4, 4, "W")
        c.rect(15, 15, 2, 2, "K"); c.rect(25, 15, 2, 2, "K")
        c.sprite(17, 21, ["KK....", ".KKKKK"])
    else:
        c.sprite(11, 13, FACES[face])
    return c


HANDS = {
"open": """
..KK.KK...
.KWWKWWKK.
.KWWKWWKWK
.KWWWWWWWK
KKWWWWWWWK
KWWWWWWGK.
KKWWWWGGK.
..KKKKKK..""",
"point": """
.KKKK......
KWWWWKKKKK.
KWWWWWWWWWK
KWWWWKKKKK.
KWGWWWK....
KGGGWWK....
.KKKKK.....""",
"grip": """
..KKKKKK..
.KWWWWWWK.
KWWKWWKWWK
KWWKWWKWWK
KWGKWGKWGK
.KK.KK.KK.""",
}
HANDS = {k: v.split() for k, v in HANDS.items()}


def arm(c, pts, w=4):
    """Bendy tube arm with grey joint rings."""
    c.line(pts, "K", w + 2)
    c.line(pts, "G", w)
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        n = max(abs(x1 - x0), abs(y1 - y0))
        for t in range(2, n, 3):
            x, y = round(x0 + (x1 - x0) * t / n), round(y0 + (y1 - y0) * t / n)
            horiz = abs(x1 - x0) >= abs(y1 - y0)
            c.rect(x - (0 if horiz else w // 2), y - (w // 2 if horiz else 0), 1 if horiz else w, w if horiz else 1, "K")


# ---- pieces ---------------------------------------------------------------

def slab(w, h, d=4, face="W", side="K", top="G"):
    """Front face w x h with a chunky top and right side receding up-right."""
    c = Art(w + d, h + d)
    c.poly([(0, d), (d, 0), (w + d - 1, 0), (w - 1, d)], top)
    c.poly([(w - 1, d), (w + d - 1, 0), (w + d - 1, h - 1), (w - 1, h + d - 1)], side)
    c.line([(0, d), (d, 0), (w + d - 1, 0), (w + d - 1, h - 1), (w - 1, h + d - 1)], "K")
    c.rect(0, d, w, h, "K"); c.rect(1, d + 1, w - 2, h - 2, face)
    return c


def bevel(c, x, y, w, h, light="W", dark="G"):
    c.rect(x, y, w, 1, light); c.rect(x, y, 1, h, light)
    c.rect(x, y + h - 1, w, 1, dark); c.rect(x + w - 1, y, 1, h, dark)


def glyph(c, cx, cy, kind, r, col, t=3):
    """Drawn X and O marks."""
    if kind == "X":
        c.line([(cx - r, cy - r), (cx + r, cy + r)], col, t)
        c.line([(cx - r, cy + r), (cx + r, cy - r)], col, t)
    else:
        m = c.a.copy()
        c.disc(cx, cy, r + 1.4, col)
        hole = ((c.xx - cx) ** 2 + (c.yy - cy) ** 2) <= (r + 1.4 - t) ** 2
        c.a[hole] = m[hole]


def checker(rx, ry, th, face="P", rim="K", n=1, crown=False, ring=True):
    """Stack of n draughts seen at an angle."""
    c = Art(2 * rx + 1, 2 * ry + 1 + n * (th + 1) + (9 if crown else 0))
    y0 = ry + (9 if crown else 0)
    for i in reversed(range(n)):
        y = y0 + i * (th + 1)
        for k in reversed(range(th + 1)):
            c.disc(rx, y + k + 1, rx + .3, "K", ry + .3)
            if 0 < k < th:
                m = ((c.xx - rx) / (rx - .7)) ** 2 + ((c.yy - y - k - 1) / (ry + .3)) ** 2 <= 1
                c.put(m, rim)
                c.put(m & (c.xx > rx) & ((c.xx + c.yy) % 2 == 0), "K")
        c.disc(rx, y, rx + .3, "K", ry + .3)
        c.disc(rx, y, rx - .8, face, ry - .8)
    if ring: c.disc(rx, y0, rx * .66, "K", ry * .66); c.disc(rx, y0, rx * .66 - 1, face, ry * .66 - 1)
    if crown:
        c.sprite(rx - 9, y0 - 9, CROWN)
    return c


CROWN = """
KKK.....KKK.....KKK
KWK.....KWK.....KWK
KWWK...KWWWK...KWWK
KWWWK.KWWWWWK.KWWWK
KWWWWKWWWWWWWKWWWWK
KWWWWWWWWWWWWWWWWWK
KWWPPWWWPPPWWWPPWWK
KWWPPWWWPPPWWWPPWWK
KWWWWWWWWWWWWWWWWWK
KGGGGGGGGGGGGGGGGGK
.KKKKKKKKKKKKKKKKK.""".split()


def mine(r=9, face=None):
    n = 2 * r + 9
    c = Art(n, n + 6)
    o, oy = r + 4, r + 9
    for dx, dy in ((1, 0), (-1, 0), (0, 1), (.7, .7), (-.7, .7), (.7, -.7), (-.7, -.7), (0, -1)):
        x, y = round(o + dx * (r + 2)), round(oy + dy * (r + 2))
        c.rect(x - 1, y - 1, 3, 3, "K")
    c.disc(o, oy, r + .4, "K")
    c.disc(o - r * .45, oy - r * .5, r * .22, "W")
    c.rect(round(o + r * .5), round(oy + r * .35), 2, 2, "K")
    if face:
        c.sprite(o - 5, oy - 1, face)
    return c


FLAG = """
.KK..........
.KKPPPP......
.KKPPPPPPP...
.KKPPPPPPPPP.
.KKPPPPPPP/..
.KKPPPP//....
.KK//........
.KK..........
.KK..........
.KK..........
.KK..........
KKKK.........
KKKKK........""".replace("/", "P").split()


def spark(c, x, y, col="W", mid="K"):
    c.rect(x, y - 3, 1, 7, col); c.rect(x - 3, y, 7, 1, col)
    c.rect(x - 1, y - 1, 3, 3, col); c.rect(x, y, 1, 1, mid)
