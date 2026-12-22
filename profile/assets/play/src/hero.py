from pix import *
from jev import *

W, H = 424, 123


def big_jev():
    """Masthead Jev, bust: 100 x 104."""
    c = Art(100, 100)
    X = 50
    # antenna
    c.rect(X - 6, 0, 12, 11, "K", 2); c.rect(X - 4, 2, 8, 7, "P", 1); c.rect(X - 3, 3, 3, 2, "W")
    c.rect(X - 2, 11, 4, 6, "K"); c.rect(X - 1, 11, 1, 6, "G")
    c.rect(X - 7, 15, 14, 3, "K"); c.rect(X - 5, 16, 10, 1, "G")
    # ears
    for s in (-1, 1):
        def r(x, y, w, h, col, cut=0):
            c.rect(X + x if s > 0 else X - x - w, y, w, h, col, cut)
        r(33, 29, 8, 28, "K", 1); r(35, 32, 3, 22, "P"); r(35, 32, 3, 22, "P/K:rows")
        r(41, 34, 6, 18, "K", 1); r(42, 36, 3, 14, "G"); r(42, 44, 3, 6, "G/K:half")
    # shell
    c.rect(X - 35, 18, 70, 51, "K", 6)
    c.rect(X - 27, 20, 26, 1, "G"); c.rect(X - 32, 24, 1, 12, "G"); c.rect(X + 2, 20, 4, 1, "G")
    c.rect(X - 28, 22, 56, 43, "P", 4)
    c.rect(X - 26, 61, 52, 3, "P/K:half"); c.rect(X + 25, 28, 2, 33, "P/K:half")
    c.rect(X - 24, 25, 48, 35, "K", 3); c.rect(X - 23, 26, 46, 33, "W", 3)
    for x, y in ((-26, 24), (24, 24), (-26, 60), (24, 60)):
        c.rect(X + x, y, 2, 2, "K")
    # eyes: wide, looking at the thrown disc (left and up)
    for ex in (-13, 13):
        c.rect(X + ex - 6, 29, 12, 15, "K", 2)
        c.rect(X + ex - 5, 31, 5, 5, "W", 1); c.rect(X + ex + 1, 39, 3, 2, "W")
    # cheeks, grin
    c.rect(X - 21, 47, 7, 4, "P", 1); c.rect(X + 14, 47, 7, 4, "P", 1)
    c.rect(X - 11, 46, 22, 11, "K", 1); c.rect(X - 11, 53, 3, 4, "W"); c.rect(X + 8, 53, 3, 4, "W")
    c.rect(X - 9, 47, 18, 3, "W"); c.rect(X - 5, 53, 10, 3, "P", 1)
    # neck and torso
    c.rect(X - 11, 69, 22, 5, "K"); c.rect(X - 9, 70, 18, 1, "G"); c.rect(X - 9, 72, 18, 1, "G")
    c.rect(X - 29, 73, 58, 30, "K", 5)
    c.rect(X - 24, 76, 48, 30, "P", 3)
    c.rect(X - 21, 79, 24, 16, "K", 1); c.rect(X - 20, 80, 22, 14, "W", 1)
    c.poly([(X - 13, 82), (X - 5, 87), (X - 13, 92)], "K")
    for i in range(3):
        c.rect(X + 7, 79 + i * 6, 14, 4, "K", 1); c.rect(X + 8, 80 + i * 6, 12 - i * 4, 2, "W")
    return c


def floor(c, inside, y0, vx, back=70, tile=.42):
    """Checkerboard receding to a point `back` pixels above the horizon y0."""
    m = inside & (c.yy >= y0)
    d = (c.yy - y0 + back).clip(1)
    u = np.floor((c.xx - vx) / d / tile).astype(int)
    v = np.floor(np.log(d / back) * 7.5).astype(int)
    c.put(m, "W"); c.put(m & ((u + v) % 2 == 0), "P")


def stand(c, piece, x, base=114):
    """Set a piece on the floor with a hard contact shadow."""
    y = base - piece.h + 1
    c.rect(x + 3, base - 1, piece.w, 3, "K", 1)
    c.paste(piece, x, y)


def toys():
    """One piece per game, left to right along the floor."""
    out = []
    out.append((checker(13, 5, 5, "W", "G", 3, crown=True), 14, 113))
    t = slab(27, 27, 5, "P"); bevel(t, 1, 6, 25, 25, "W", "P/K:half"); glyph(t, 13, 18, "X", 7, "K", 4); out.append((t, 49, 110))
    b = Art(34, 34)                                   # one closed box
    b.rect(3, 3, 28, 28, "W"); b.rect(5, 5, 24, 24, "P"); b.type(17, 17, "J", 20, "K")
    for x, y, w, h in ((3, 2, 28, 3), (3, 29, 28, 3), (2, 3, 3, 28)): b.rect(x, y, w, h, "K")
    b.rect(29, 3, 3, 28, "M")
    for x in (0, 27):
        for y in (0, 27): b.rect(x, y, 7, 7, "K", 1); b.rect(x + 2, y + 2, 3, 3, "W")
    out.append((b, 88, 115))
    m = mine(10, MINE_FACE); out.append((m, 122, 116))
    t = slab(24, 30, 4, "W"); t.type(12, 19, "9", 26, "K"); out.append((t, 156, 111))
    p = slab(26, 32, 3, "G"); p.rect(3, 6, 20, 26, "P/K:dots")
    p.disc(13, 16, 6, "K"); p.rect(5, 24, 17, 8, "K", 3); p.type(13, 16, "?", 11, "W"); out.append((p, 187, 115))
    l = Art(33, 36)                                   # code lock
    l.rect(6, 0, 21, 22, "K", 5); l.rect(8, 2, 17, 20, "G", 4); l.rect(11, 5, 11, 18, "K", 3); l.a[7:16, 13:20] = 5
    l.rect(0, 15, 33, 21, "K", 1); l.rect(1, 16, 31, 19, "P", 1); l.rect(2, 17, 29, 1, "W"); l.rect(2, 33, 29, 1, "P/K:half")
    for i in range(3): l.rect(3 + i * 9, 20, 9, 11, "K"); l.rect(4 + i * 9, 21, 7, 9, "W")
    l.digits(5, 22, "4", "K"); l.digits(23, 22, "7", "K")
    l.sprite(14, 22, [".###.", "##.##", "...##", "..##.", "..##.", ".....", "..##."], {"#": "K"})
    out.append((l, 218, 112))
    t = slab(46, 20, 5, "K", "K", "G"); t.rect(1, 6, 44, 18, "K"); bevel(t, 1, 6, 44, 18, "G", "G"); t.type(22, 14.5, "2048", 15, "P"); out.append((t, 256, 117))
    return out


MINE_FACE = """
WW.......WW
.WWW...WWW.
..WW...WW..
...........
...WWWWW...
..WW...WW..""".split()


def tilted_x():
    """The X tile, mid-spin."""
    c = Art(30, 30)
    c.poly([(5, 6), (21, 2), (27, 18), (24, 25), (9, 28), (3, 21)], "K")
    c.poly([(4, 7), (20, 3), (25, 19), (9, 23)], "W")
    c.line([(4, 7), (20, 3), (25, 19), (9, 23), (4, 7)], "K")
    c.poly([(10, 25), (25, 21), (24, 24), (10, 27)], "G")
    c.line([(10, 9), (19, 17)], "K", 3); c.line([(19, 8), (11, 18)], "K", 3)
    return c


def scene():
    c = frame(W, H, "P")
    inside = (c.xx > 1) & (c.xx < W - 4) & (c.yy > 1) & (c.yy < H - 4)
    r = lambda x, y: ((x - 352) ** 2 + (y - 50) ** 2) ** .5
    c.halftone(inside, lambda x, y: min(.55, .95 - (r(x, y) - 46) / 48))
    floor(c, inside, 93, 212); c.put(inside & (c.yy == 92), "K")
    # Jev's window
    x, y, w, h = 296, 14, 112, 97
    c.rect(x + 3, y + 3, w, h, "K"); c.rect(x, y, w, h, "K"); c.rect(x + 1, y + 1, w - 2, h - 2, "W")
    c.rect(x + 3, y + 3, w - 6, h - 6, "G"); c.rect(x + 1, y + 1, w - 2, 12, "K")
    for i in (5, 7, 9): c.rect(x + 6, y + i, 28, 1, "P")
    c.rect(x + w - 24, y + 9, 6, 2, "P")
    c.sprite(x + w - 13, y + 4, ["P....P", ".P..P.", "..PP..", "..PP..", ".P..P.", "P....P"])
    arm(c, [(326, 92), (300, 92), (287, 80)], 6)
    arm(c, [(378, 92), (404, 86), (406, 62)], 6)
    c.paste(big_jev(), 302, 8)
    c.rect(x + 1, y + h - 5, w - 2, 1, "K"); c.rect(x + 1, y + h - 4, w - 2, 3, "W"); c.rect(x, y + h - 1, w + 3, 4, "K")   # sill
    c.sprite(279, 66, BIG_HAND); c.sprite(398, 47, BIG_HAND, flip=True)
    # the toss
    ring = Art(26, 26); glyph(ring, 13, 13, "O", 9, "W", 5); ring.outline("K"); ring.disc(13, 13, 4.3, "P"); c.paste(ring, 393, 20)
    for r, col in ((10.3, "W"), (9.2, "K"), (8.2, "P")): c.disc(284, 50, r, col)
    c.rect(279, 45, 3, 2, "W"); c.rect(279, 47, 2, 2, "W")
    c.paste(tilted_x(), 251, 2)
    for p in ((284, 36), (282, 30), (279, 25)): c.rect(*p, 2, 2, "K")
    for piece, px, base in toys():
        stand(c, piece, px, base)
    return c


BIG_HAND = """
...KKK.KKK......
..KWWWKWWWK.....
..KWWWKWWWK.KKK.
..KWWWKWWWKKWWWK
..KWWWWWWWKKWWWK
.KKWWWWWWWWWWWGK
KWWWWWWWWWWWWGK.
KWWWWWWWWWWWGGK.
.KWWWWWWWWWGGK..
..KGGGGGGGGGK...
...KKKKKKKKK....""".split()


def render(k):
    img = scene().render(k)
    label(img, "jevplay.games", INTER, 39.5 * k, 15 * k, 60 * k, "K", -.05)
    return img
