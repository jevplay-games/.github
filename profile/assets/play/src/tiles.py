"""Nine game tiles. Each scene paints a 131 x 44 stage (x 2-132, y 2-45); `o` paints over the caption bar."""
from pix import *
from jev import *

W, H = 137, 65
STAGE_B = 45


def pad(art, n=1):
    c = Art(art.w + 2 * n, art.h + 2 * n); c.paste(art, n, n)
    return c


def jev_at(c, x, y, face, edge=None, **kw):
    h = pad(head(face, **kw))
    if edge: h.outline(edge, True)
    c.paste(h, x - 1, y - 1)


def glow(cx, cy, top, reach):
    return lambda x, y: top - ((x - cx) ** 2 + (y - cy) ** 2) ** .5 / reach


# 1 ---------------------------------------------------------------- a keyboard for a board
MARK = {"X": "KK...KK KKK.KKK .KKKKK. ..KKK.. .KKKKK. KKK.KKK KK...KK".split(),
        "O": ".KKKKK. KKKKKKK KK...KK KK...KK KK...KK KKKKKKK .KKKKK.".split()}


def tic_tac_typed(c, o):
    c.halftone(c.yy >= 0, glow(106, 30, .6, 62))
    c.rect(11, 5, 49, 45, "K", 2); c.rect(9, 3, 49, 45, "K", 2); c.rect(10, 4, 47, 43, "G", 1)
    for r, row in enumerate(["X.X", "OOO", ".X."]):              # O has just completed the middle row
        for q, m in enumerate(row):
            x, y, hot = 11 + q * 15, 5 + r * 14, r == 1
            down = 2 if (r, q) == (1, 2) else 0
            c.rect(x, y, 15, 13, "K", 1)
            c.rect(x + 1, y + down, 13, 10, "P" if hot else "W", 1)
            c.rect(x + 1, y + 10 + down // 2, 13, 2 - down // 2, "G")
            if m != ".": c.sprite(x + 4, y + 1 + down, MARK[m])
    c.line([(40, 18), (56, 18), (56, 32), (40, 32), (40, 18)], "M")
    arm(c, [(92, 41), (78, 38), (70, 27), (63, 25)], 4)
    jev_at(c, 88, 15, "joy")
    c.sprite(51, 21, HANDS["point"], flip=True)
    for a in ([(63, 16), (63, 12)], [(66, 17), (70, 13)], [(68, 20), (72, 20)]): c.line(a, "K")
    o.sprite(112, 43, HANDS["grip"])


# 2 ---------------------------------------------------------------- the falling disc
def token(c, x, y, col):
    c.disc(x, y, 4.3, col)
    c.sprite(x - 2, y - 2, ["WW", "W."] if col == "P" else ["GG", "G."])


def choice_four(c, o):
    c.halftone(c.yy >= 0, glow(112, 24, .5, 70), "P")
    c.rect(3, 14, 86, 40, "G"); c.rect(3, 14, 86, 1, "W")
    for x in (2, 87): c.rect(x, 11, 3, 40, "W"); c.rect(x + 2, 12, 1, 40, "G/K:half")
    for r, row in enumerate(["......W", "WPP.PWP", "PWWPWPW"]):   # the board's top rows; one gap makes four
        for q, m in enumerate(row):
            x, y = 10 + q * 12, 21 + r * 12
            c.disc(x, y, 5.2, "K")
            if m != ".": token(c, x, y, m)
    c.disc(46, 33, 5.2, "M"); c.disc(46, 33, 4.3, "K")
    c.disc(46, 11, 6.2, "K"); c.disc(46, 11, 5.2, "P"); c.sprite(43, 8, ["WW", "W."])
    for x, h in ((42, 2), (46, 2), (50, 2)): c.rect(x, 2, 1, h, "P")
    jev_at(c, 92, 14, "worry", "W")
    o.sprite(92, 43, HANDS["grip"]); o.sprite(121, 43, HANDS["grip"])


# 3 ---------------------------------------------------------------- the king's jump
def typecheckers(c, o):
    ang = np.arctan2(c.yy - 18, c.xx - 72)
    c.put((np.floor(ang / np.pi * 13) % 2 == 0) & (c.yy < 26), "W")
    d = c.yy.clip(1)                                        # board recedes to the top edge of the tile
    u, v = np.floor((c.xx - 46) / d / .62 + .5).astype(int), np.floor(np.log(d / 26) * 5.2).astype(int)
    m = c.yy >= 26
    c.put(m, "P"); c.put(m & ((u + v) % 2 == 0), "K"); c.rect(2, 25, 131, 1, "K")
    def piece(x, y, *a, **kw): c.paste(pad(checker(*a, **kw)).outline("W"), x, y)
    piece(108, 20, 7, 2, 3, "P", "P", ring=False); piece(14, 27, 10, 3, 3, "W", "G", ring=False)
    e = ((c.xx - 98) / 14) ** 2 + ((c.yy - 41) / 3.4) ** 2       # landing square: one diagonal jump away
    c.put((e <= 1) & (e > .62), "M")
    piece(54, 30, 12, 3, 4, "W", "G")
    for t in range(12):                                     # flight path
        a = np.pi * (1 - t / 12)
        x, y = 71 + 27 * np.cos(a), 27 + 11 * t / 12 - 22 * np.sin(a)
        c.rect(round(x), round(y), 2, 2, "K" if y < 24 else "W")
    piece(55, 1, 16, 5, 5, "P", "P", crown=True)


# 4 ---------------------------------------------------------------- pencil and paper
def box_score(c, o):
    for y in range(7, 46, 6): c.rect(2, y, 131, 1, "G")
    c.rect(11, 2, 1, 44, "P")
    for y in range(6, 46, 13): c.rect(5, y, 3, 3, "K")
    ox, oy, s = 19, 5, 13
    own = {(0, 0): "J", (1, 0): "J", (1, 1): "J", (2, 1): "H", (3, 1): "H", (0, 2): "H", (2, 2): "J", (4, 1): "H"}
    lines = {("h", 3, 0), ("v", 3, 0), ("h", 4, 0)}
    for (q, r), who in own.items():
        x, y = ox + q * s, oy + r * s
        c.rect(x, y, s, s, "P" if who == "J" else "W/K:diag")
        lines |= {("h", q, r), ("h", q, r + 1), ("v", q, r), ("v", q + 1, r)}
        if who == "J":
            c.sprite(x + 3, y + 3, ["KKKKKKKK", "KWWWWWWK", "KWKWWKWK", "KWWWWWWK", "KWKKKKWK", "KWWWWWWK", "KKKKKKKK"])
    for kind, q, r in sorted(lines):
        c.rect(ox + q * s, oy + r * s, *((s, 2) if kind == "h" else (2, s)), "K")
    c.rect(ox + 4 * s, oy, 2, s, "M")                       # the side that closes the next box
    for q in range(6):
        for r in range(4): c.rect(ox + q * s - 1, oy + r * s - 1, 4, 4, "K", 1)
    tx, ty, ux, uy = ox + 4 * s + 2, oy + 9, .93, .37       # pencil tip and direction
    def quad(t0, t1, w0, w1, col, v0=None, v1=None):
        p = lambda t, w: (tx + ux * t - uy * w, ty + uy * t + ux * w)
        c.poly([p(t0, -w0 if v0 is None else v0), p(t1, -w1 if v1 is None else v1), p(t1, w1), p(t0, w0)], col)
    quad(-1, 13, .8, 7.2, "K"); quad(12, 80, 7, 7, "K")
    quad(4, 13, 1.5, 5.6, "W"); quad(13, 80, 5.6, 5.6, "P")
    quad(13, 80, 2.2, 2.2, "K", -2, -2); quad(13, 80, -3.4, -3.4, "W", -4.4, -4.4)


# 5 ---------------------------------------------------------------- the line-up
def suspect(kind):
    """24 x 34 portrait card."""
    c = Art(24, 34)
    c.rect(1, 1, 22, 32, "K", 1); c.rect(2, 2, 20, 30, "W", 1); c.rect(4, 4, 16, 20, "G")
    skin = "WPWW"[kind]
    if kind == 0: c.rect(5, 6, 14, 15, "K", 3)              # long bob
    if kind == 3: c.disc(11.5, 6, 3.6, "K")                 # top bun
    c.rect(4, 20, 16, 4, "PKPK"[kind], 1); c.rect(10, 17, 4, 5, skin)
    c.rect(6, 8, 12, 11, "K", 2); c.rect(7, 9, 10, 9, skin, 1)
    if kind == 0: c.rect(7, 8, 10, 3, "K"); c.sprite(7, 11, ["KK.K..K.KK"])
    if kind == 1: c.rect(5, 4, 14, 6, "K", 2); c.rect(6, 7, 12, 2, "W"); c.rect(7, 15, 10, 4, "K", 1); c.rect(10, 16, 4, 1, "W")
    if kind == 2: c.rect(5, 4, 14, 5, "K", 2); c.rect(6, 5, 12, 3, "P", 1); c.rect(5, 8, 17, 2, "K"); c.rect(4, 11, 2, 4, "K"); c.sprite(7, 14, ["..KKKKKK..", ".KKKKKKKK.", ".KK....KK."])
    if kind == 3: c.rect(7, 8, 10, 2, "K"); c.sprite(7, 11, ["KKKKKKKKKK", "KWKKKKWKKK"[:10], "KWWKKKWWKK", ".KKK..KKK."])
    if kind != 3:
        for ex in (9, 14): c.rect(ex, 12 + (kind == 0), 1, 2, "K")
    if kind in (0, 3): c.rect(11, 16, 3, 1, "K"); c.rect(13, 15, 1, 1, "K")
    c.rect(5, 26, 14, 1, "K"); c.rect(5, 28, 9, 1, "K")
    return c


def close_up(c, x, y):
    """The bun-and-glasses suspect, seen through the glass."""
    c.disc(x, y - 13, 6.3, "K"); c.rect(x - 3, y - 17, 4, 1, "G")
    c.rect(x - 11, y - 9, 23, 24, "K", 5); c.rect(x - 9, y - 4, 19, 18, "W", 3)
    c.rect(x - 9, y - 6, 19, 3, "K"); c.rect(x - 6, y - 8, 7, 1, "G")
    for ex in (x - 5, x + 5):
        c.disc(ex, y + 1, 4.3, "K"); c.disc(ex, y + 1, 3.3, "W"); c.rect(ex - 1, y, 2, 3, "K")
    c.rect(x - 1, y, 2, 1, "K")
    c.rect(x - 8, y + 6, 3, 2, "P"); c.rect(x + 6, y + 6, 3, 2, "P")
    c.sprite(x - 3, y + 8, ["K.....K", ".KKKKK."])
    c.rect(x - 14, y + 14, 29, 8, "K", 3)
    for ex in (x - 12, x + 11): c.rect(ex, y + 5, 2, 3, "P")


def noul_who(c, o):
    for x0 in range(2, 134, 24): c.halftone((c.xx >= x0) & (c.xx < x0 + 12), lambda x, y: .3)
    for i, dy in enumerate((0, 2, -1, 1)):
        x, y = 5 + i * 25, 8 + dy
        card = suspect(i)
        c.shadow(card, x + 2, y + 2); c.paste(card, x, y)
        c.rect(x + 10, y - 2, 4, 4, "K", 1); c.rect(x + 11, y - 1, 1, 1, "W")
        if i == 1:                                          # ruled out
            for col, w in (("K", 4), ("P", 2)):
                c.line([(x + 4, y + 6), (x + 19, y + 28)], col, w); c.line([(x + 19, y + 6), (x + 4, y + 28)], col, w)
    lx, ly, r = 103, 22, 17                                 # the lens
    c.line([(lx + 13, ly + 13), (lx + 30, ly + 30)], "K", 9); c.line([(lx + 13, ly + 13), (lx + 30, ly + 30)], "P", 6)
    c.line([(lx + 14, ly + 11), (lx + 30, ly + 27)], "W")
    c.disc(lx, ly, r + 3.3, "K"); c.disc(lx, ly, r + 2.2, "W"); c.disc(lx, ly, r + 1.2, "M"); c.disc(lx, ly, r + .3, "K")
    under = Art(W, H, "G"); close_up(under, lx, ly)
    lens = (c.xx - lx) ** 2 + (c.yy - ly) ** 2 <= (r - .7) ** 2
    c.a[lens] = under.a[lens]
    c.line([(lx - 14, ly - 4), (lx - 12, ly - 9), (lx - 9, ly - 12)], "W", 2)
    o.sprite(119, 41, HANDS["grip"])


# 6 ---------------------------------------------------------------- the safe
SYM = {"disc": "..KKK.. .KKKKK. KKKKKKK KKKKKKK KKKKKKK .KKKKK. ..KKK..", "tri": "...K... ...K... ..KKK.. ..KKK.. .KKKKK. .KKKKK. KKKKKKK",
       "box": "KKKKKKK KKKKKKK KKKKKKK KKKKKKK KKKKKKK KKKKKKK KKKKKKK", "?": ".PPPPP. PP...PP .....PP ...PPP. ...PP.. ....... ...PP.."}


def typecrack(c, o):
    c.disc(27, 18, 17.3, "P"); c.disc(14, 11, 2.3, "P/K:half"); c.disc(38, 8, 3.3, "P/K:half")   # moon
    for x, y in ((50, 7), (5, 6), (51, 24), (4, 41), (47, 14)): c.rect(x, y, 1, 1, "W")
    c.rect(56, 3, 74, 48, "W", 1); c.rect(57, 4, 72, 48, "G", 1)
    c.rect(60, 7, 66, 40, "K", 1); c.rect(61, 8, 64, 40, "G")
    for x in (58, 127):
        for y in range(6, 46, 8): c.rect(x, y, 1, 2, "K")
    for i, (s, g) in enumerate((("disc", "P"), ("tri", "W"), ("box", "P"), ("?", "K"))):
        x, y = 63 + (i % 2) * 14, 11 + (i // 2) * 16
        c.rect(x, y, 13, 14, "M" if s == "?" else "K", 1); c.rect(x + 1, y + 1, 11, 12, g)
        if g != "K": c.rect(x + 1, y + 1, 11, 1, "W")
        c.sprite(x + 3, y + 4, SYM[s].split())
    dx, dy = 108, 26
    c.disc(dx + 1, dy + 1, 15.4, "K"); c.disc(dx, dy, 15.4, "K"); c.disc(dx, dy, 14.3, "W")
    for t in range(24):
        a = t * np.pi / 12; r0 = 10.5 if t % 3 == 0 else 12
        c.line([(round(dx + k * np.cos(a)), round(dy + k * np.sin(a))) for k in (r0, 13)], "K")
    c.disc(dx, dy, 8.4, "K"); c.disc(dx, dy, 7.3, "P"); c.disc(dx, dy, 3.3, "K")
    c.line([(dx - 5, dy + 5), (dx + 5, dy - 5)], "K", 3); c.rect(dx - 1, dy - 1, 2, 2, "W")
    cable = [(47, 33), (50, 40), (54, 41), (58, 37)]
    c.line(cable, "W", 3); c.line(cable, "K")
    jev_at(c, 8, 14, "side", "W", mask=True)
    c.disc(58, 35, 4.3, "K"); c.disc(58, 35, 3.3, "P"); c.rect(57, 34, 2, 2, "W")      # stethoscope
    o.sprite(39, 43, HANDS["grip"])


# 7 ---------------------------------------------------------------- the sweep
SHOCK = """
.WWW...WWW.
WWWWW.WWWWW
WWKWW.WWKWW
WWWWW.WWWWW
.WWW...WWW.
...........
....WWW....
...WWWWW...""".split()


def safesweep(c, o):
    s, cols, rows = 11, 12, 4
    mines = {(5, 0), (8, 0), (8, 3), (9, 1), (10, 2), (0, 1)}
    near = lambda q, r: [(q + i, r + j) for i in (-1, 0, 1) for j in (-1, 0, 1) if 0 <= q + i < cols and 0 <= r + j < rows]
    count = lambda q, r: len(mines & set(near(q, r)))
    shown, todo = set(), [(6, 2)]                           # a real flood fill from one safe click
    while todo:
        cell = todo.pop()
        if cell not in shown:
            shown.add(cell); todo += near(*cell) if count(*cell) == 0 else []
    for r in range(rows):
        for q in range(cols):
            x, y = 1 + q * s, 2 + r * s
            c.rect(x, y, s, s, "G" if (q, r) in shown else "K")
            if (q, r) in shown:
                c.rect(x + 1, y + 1, s - 1, s - 1, "W")
                if (q - 1, r) not in shown: c.rect(x, y, 1, s, "K")
                if (q, r - 1) not in shown: c.rect(x, y, s, 1, "K")
                if count(q, r): c.digits(x + 3 + (count(q, r) == 1), y + 3, count(q, r), "K")
            else:
                c.rect(x + 1, y + 1, s - 1, s - 1, "G"); c.rect(x + 1, y + 1, s - 2, 1, "W"); c.rect(x + 1, y + 1, 1, s - 2, "W")
                c.rect(x + 2, y + s - 1, s - 2, 1, "G/K:half"); c.rect(x + s - 1, y + 2, 1, s - 2, "G/K:half")
            if (q, r) in {(5, 0), (8, 0)}:
                c.sprite(x + 2, y + 2, ["KKKK....", "KPPPKKK.", "KPPPPPPK", "KPPPPKK.", "KPKKK...", "KK......", "K.......", "KKKK...."])
    c.paste(pad(mine(11, SHOCK)).outline("W"), 98, 9)
    c.line([(114, 12), (116, 8), (120, 7)], "K", 2); spark(c, 123, 6, "M", "W")
    c.line([(43, 6), (57, 30)], "K", 4); c.line([(43, 6), (57, 30)], "P", 2)          # broom
    c.poly([(49, 32), (63, 25), (67, 31), (52, 39)], "K"); c.poly([(51, 32), (62, 27), (65, 31), (53, 37)], "P")
    c.poly([(52, 38), (67, 30), (77, 42), (58, 50)], "K"); c.poly([(54, 39), (66, 32), (75, 42), (59, 48)], "W")
    for i in range(4): c.line([(57 + i * 3, 39 - i), (62 + i * 4, 47 - i * 2)], "K")
    for x, y, r in ((73, 30, 2.3), (69, 25, .9)): c.disc(x, y, r + 1, "K"); c.disc(x, y, r, "W")
    jev_at(c, 6, 14, "happy", "W")
    arm(c, [(40, 43), (47, 36), (49, 22)], 4); c.sprite(43, 13, HANDS["grip"])


# 8 ---------------------------------------------------------------- the missing digit
def typedoku(c, o):
    rows, given = ["296183", "18475.", "7.396."], ["100110", "011010", "101001"]     # rows 1-3 of two boxes
    c.halftone(c.yy >= 0, glow(112, 24, .5, 70), "P")
    for r, row in enumerate(rows):
        for q, ch in enumerate(row):
            x, y = 6 + q * 12 + (q > 2) * 3, 5 + r * 13
            c.rect(x, y, 11, 12, "P" if given[r][q] == "1" and ch != "." else "W")
            if ch != ".": c.type(x + 5, y + 5.5, ch, 13, "K")
    c.rect(68, 17, 13, 14, "M"); c.rect(69, 18, 11, 12, "W")
    jev_at(c, 92, 14, "think", "W")
    arm(c, [(92, 46), (92, 38), (93, 27)], 4)
    t = slab(14, 15, 3, "W"); t.type(6.5, 10, "2", 13, "K"); c.paste(pad(t).outline("W"), 84, 2)
    c.sprite(88, 20, HANDS["grip"])


# 9 ---------------------------------------------------------------- the sled ride
def slide_score(c, o):
    c.halftone(c.yy >= 0, glow(112, 4, .5, 70))
    for x, y, w in ((3, 34, 22), (9, 38, 18), (3, 42, 25), (12, 28, 12), (4, 22, 14)): c.rect(x, y, w, 1, "K")
    def num(w, h, text, size, *cols):
        t = slab(w, h, 4, *cols); t.type((w - 1) / 2, 4 + (h - 1) / 2, text, size, "P" if cols[0] == "K" else "K")
        return t
    c.paste(num(38, 14, "1024", 13, "K", "K", "W"), 90, 28)
    c.paste(num(23, 12, "64", 11, "W", "K", "G"), 93, 16); c.paste(num(12, 12, "8", 11, "G", "K", "W"), 116, 16)
    arm(c, [(40, 26), (33, 20), (31, 12)], 4); arm(c, [(68, 26), (75, 20), (77, 12)], 4)
    c.paste(num(44, 14, "1024", 13, "W", "K", "G"), 32, 28)
    jev_at(o, 34, 0, "joy")
    c.sprite(26, 4, HANDS["open"], flip=True); c.sprite(73, 4, HANDS["open"])
    for a, b in (((83, 31), (87, 28)), ((84, 36), (89, 36)), ((83, 41), (87, 44))): c.line([a, b], "M", 2)


SCENES = [
    ("tic-tac-toe", "Tic-Tac-Typed", "P", tic_tac_typed),
    ("connect-four", "Choice Four", "K", choice_four),
    ("checkers", "Typecheckers", "G", typecheckers),
    ("dots-and-boxes", "Box Score", "W", box_score),
    ("guess-who", "Noul Who", "P", noul_who),
    ("mastermind", "Typecrack", "K", typecrack),
    ("minesweeper", "SafeSweep", "G", safesweep),
    ("sudoku", "Typedoku", "K", typedoku),
    ("2048", "Slide Score", "P", slide_score),
]


def tile(title, ground, scene, k):
    c = frame(W, H, "K")
    stage, over = Art(W, H, ground), Art(W, H)
    scene(stage, over)
    ok = (c.xx > 1) & (c.xx < W - 4) & (c.yy > 1) & (c.yy <= STAGE_B)
    c.a[ok] = stage.a[ok]
    c.rect(94, STAGE_B + 3, 37, 12, "P", 1)
    c.sprite(123, STAGE_B + 6, ["KK...", "KKK..", "KKKK.", "KKKKK", "KKKK.", "KKK..", "KK..."])
    c.paste(over)
    img = c.render(k)
    label(img, title, INTER, 10.6 * k, 6 * k, (STAGE_B + 12.6) * k, "W", -.035)
    label(img, "PLAY", VT323, 14 * k, 97.5 * k, (STAGE_B + 13) * k, "K")
    return img
