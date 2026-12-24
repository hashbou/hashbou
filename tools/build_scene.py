#!/usr/bin/env python3
"""Generate the profile's pixel-art scene.

Left: the family's flat in an apartment building, cut
open like a doll's house, where the kids play and dad repairs whatever broke
(a toy car, the washing machine, the dishwasher, a phone). Middle: the
Claranet office. Right: a factory that is a CI/CD pipeline in order (code,
build, test, package, sync, run) and hands packages to customers.

One logical pixel = one SVG unit (crispEdges). Day version for light mode,
night version for dark mode. Motion is pure CSS keyframes: GitHub shows SVGs
as <img>, where CSS animation works but scripts don't, so the "random"
activities are one long, varied loop.

    python3 tools/build_scene.py        # writes assets/scene-day.svg, assets/scene-night.svg
"""
import math
import random
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "assets"
W, H = 420, 132
T = 88.0          # family and dad choreography loop, seconds
TI = 16.0         # pipeline item loop, seconds
EPS = 0.004

# ------------------------------------------------------------------ palettes
DAY = dict(
    sky1="#8FD0EE", sky2="#A7DBF2", sky3="#C3E7F5", sun="#FFD34E", sun2="#FFE68C",
    cloud="#FFFFFF", cloud2="#DDEFF8", hill1="#A3CFA4", hill2="#7FB886",
    grass="#5E9E57", grass2="#4C8848", walk="#CFC9BD", joint="#B2AB9E", curb="#918A7D",
    flower1="#F4D35E", flower2="#EE6C4D", flower3="#FFFFFF",
    title="#1E2A3A", shadow="#E9F6FC", sub="#2D4157",
    glass="#86BAD9", glass2="#6FA3C4", frame="#36516C", signband="#1F3A5F", signtext="#FFFFFF",
    lit="#86BAD9", brick="#B4573D", brick2="#934430", roof="#5A4A44", chimney="#7E3D2C",
    smoke="#E2E2E2", panel="#222222", led="#FFB000", belt="#3C3C3C", roller="#7A7A7A",
    metal="#8A8F98", metal2="#B8BDC4", water="#4FB3E0", water2="#8FD6F2", deck="#E8E3D8",
    lamp="#4A4F57", lampglow=None, wood="#9C6B3F", wood2="#7A5230", sand="#E9D29A", sand2="#D8BC7C",
    interior="#ECE7DD", interior2="#DCD5C8", machine="#9AA3AE", machine2="#6E7781", plate="#FFFFFF",
    label="#4A5563", arrow="#B7AFA2", door="#3A2A26",
    plaster="#E9DFCF", plaster2="#D6C7B0", ledge="#BFAE94", roofband="#6B5B53",
    room="#F4EEE3", room2="#E4DACA", wallline="#CFC3AF", tile="#DCEBF2", tile2="#C5DCE6",
    floorw="#B88A5C", floorw2="#9E7048", appliance="#F2F4F6", appliance2="#C9CED4",
    cabinet="#D8C3A0", cabinet2="#BFA67F", counter="#8C6B4A", sofa="#5C7FA3", sofa2="#4A6A8C",
    rug="#D9A441", carton="#C8945C", carton2="#E8C994",
)
NIGHT = dict(DAY,
    sky1="#0A1430", sky2="#11214A", sky3="#1B305E", sun="#F3ECCB", sun2="#FFF8DD",
    cloud="#32446E", cloud2="#283A62", hill1="#1E3A3C", hill2="#183232",
    grass="#1F4B2B", grass2="#183E23", walk="#4B4B57", joint="#3C3C47", curb="#32323B",
    flower1="#8A7A3A", flower2="#7A3E33", flower3="#8C93A3",
    title="#EAF2FF", shadow="#0A1430", sub="#B9CCE6",
    glass="#24364F", glass2="#1D2D43", frame="#13223A", signband="#0F1C2E", signtext="#9FD8FF",
    lit="#FFD677", brick="#5F3026", brick2="#4B261E", roof="#2C2523", chimney="#43231A",
    smoke="#6E7584", water="#1E4E6E", water2="#2F6E92", deck="#6B675F", lamp="#2E323A",
    lampglow="#FFE29A", sand="#7D6D47", sand2="#6A5B3A",
    interior="#F3E3C0", interior2="#E2CFA6", label="#5A4A2E", arrow="#C9B48A",
    plaster="#57504A", plaster2="#4A443F", ledge="#3F3A35", roofband="#2E2826",
    room="#F3E3C0", room2="#E2CFA6", wallline="#C9B48A", tile="#E8E2C6", tile2="#D6CDAA",
    floorw="#A97E52", floorw2="#8E6440",
)
NIGHT_TINT = "#0B1633"

# ------------------------------------------------------------------ pixel font
FONT = {
    "A": [".#.", "#.#", "###", "#.#", "#.#"], "B": ["##.", "#.#", "##.", "#.#", "##."],
    "C": [".##", "#..", "#..", "#..", ".##"], "D": ["##.", "#.#", "#.#", "#.#", "##."],
    "E": ["###", "#..", "##.", "#..", "###"], "F": ["###", "#..", "##.", "#..", "#.."],
    "G": [".##", "#..", "#.#", "#.#", ".##"], "H": ["#.#", "#.#", "###", "#.#", "#.#"],
    "I": ["###", ".#.", ".#.", ".#.", "###"], "J": ["..#", "..#", "..#", "#.#", ".#."],
    "K": ["#.#", "##.", "#..", "##.", "#.#"], "L": ["#..", "#..", "#..", "#..", "###"],
    "M": ["#...#", "##.##", "#.#.#", "#...#", "#...#"], "N": ["#..#", "##.#", "#.##", "#..#", "#..#"],
    "O": [".#.", "#.#", "#.#", "#.#", ".#."], "P": ["##.", "#.#", "##.", "#..", "#.."],
    "Q": [".#.", "#.#", "#.#", "##.", ".##"], "R": ["##.", "#.#", "##.", "#.#", "#.#"],
    "S": [".##", "#..", ".#.", "..#", "##."], "T": ["###", ".#.", ".#.", ".#.", ".#."],
    "U": ["#.#", "#.#", "#.#", "#.#", "###"], "V": ["#.#", "#.#", "#.#", "#.#", ".#."],
    "W": ["#...#", "#...#", "#.#.#", "##.##", "#...#"], "X": ["#.#", "#.#", ".#.", "#.#", "#.#"],
    "Y": ["#.#", "#.#", ".#.", ".#.", ".#."], "Z": ["###", "..#", ".#.", "#..", "###"],
    "0": ["###", "#.#", "#.#", "#.#", "###"], "1": [".#.", "##.", ".#.", ".#.", "###"],
    "2": ["##.", "..#", ".#.", "#..", "###"], "3": ["##.", "..#", ".#.", "..#", "##."],
    "4": ["#.#", "#.#", "###", "..#", "..#"], "5": ["###", "#..", "##.", "..#", "##."],
    "6": [".##", "#..", "###", "#.#", "###"], "7": ["###", "..#", ".#.", ".#.", ".#."],
    "8": ["###", "#.#", "###", "#.#", "###"], "9": ["###", "#.#", "###", "..#", "##."],
    " ": ["..", "..", "..", "..", ".."], ",": ["..", "..", "..", ".#", "#."],
    "-": ["...", "...", "###", "...", "..."], ".": [".", ".", ".", ".", "#"],
    "/": ["..#", "..#", ".#.", "#..", "#.."],
}


def text_width(s, scale=1):
    return sum((len(FONT[c][0]) + 1) * scale for c in s) - scale


def text(s, x, y, color, scale=1):
    d, cx = [], x
    for ch in s:
        g = FONT[ch]
        for r, row in enumerate(g):
            c = 0
            while c < len(row):
                if row[c] == "#":
                    start = c
                    while c < len(row) and row[c] == "#":
                        c += 1
                    w = (c - start) * scale
                    d.append(f"M{cx+start*scale} {y+r*scale}h{w}v{scale}h-{w}z")
                else:
                    c += 1
        cx += (len(g[0]) + 1) * scale
    return f'<path fill="{color}" d="{"".join(d)}"/>'


def text_c(s, cx, y, color):
    return text(s, cx - text_width(s) // 2, y, color)


# ------------------------------------------------------------------ drawing helpers
def sprite(rows, colors, x=0, y=0):
    """ASCII rows -> one <path> per colour (runs of equal pixels). '.' is transparent."""
    runs = {}
    for r, row in enumerate(rows):
        c = 0
        while c < len(row):
            ch = row[c]
            if ch == ".":
                c += 1
                continue
            start = c
            while c < len(row) and row[c] == ch:
                c += 1
            runs.setdefault(colors[ch], []).append(f"M{x+start} {y+r}h{c-start}v1h-{c-start}z")
    return "".join(f'<path fill="{col}" d="{"".join(d)}"/>' for col, d in runs.items())


def rect(x, y, w, h, fill, extra=""):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}"{extra}/>'


def px(points, color):
    return "".join(rect(x, y, 1, 1, color) for x, y in points)


def line(x0, y0, x1, y1):
    n = max(abs(x1 - x0), abs(y1 - y0), 1)
    return sorted({(round(x0 + (x1 - x0) * i / n), round(y0 + (y1 - y0) * i / n)) for i in range(n + 1)})


def frames(a, b, cls="f", dur=None):
    """Two alternating frames; dur sets the speed."""
    st = f' style="animation-duration:{dur}s"' if dur else ""
    return f'<g class="{cls}a"{st}>{a}</g><g class="{cls}b"{st}>{b}</g>'


HIDE = ' opacity="0"'

# ------------------------------------------------------------------ characters (facing right)
SKIN = {"k": "#D6A27A", "h": "#E9BE98", "e": "#2A1E18", "K": "#B9845E"}
DAD_C = dict(SKIN, b="#141414", s="#2F6FA7", p="#2B2D42", f="#151515", w="#8FD6F2", c="#3A3F47", m="#9AA3AE")
WIFE_C = dict(SKIN, w="#B5657B", W="#9C5268", d="#34495E", f="#151515")
GIRL_C = dict(SKIN, r="#A87B4E", R="#C39860", v="#8E5BD6", V="#A87BE8", f="#5B3A8C")
SON_C = dict(SKIN, r="#5A3E2B", t="#4CC9F0", T="#3AA6C9", p="#3D5A80", f="#E07A5F", s="#C0C4CC", S="#E63946")

DAD_HEAD = ["..kkk...", ".kkkhk..", ".kkkkek.", "Kkkkkkk.", ".bkkbbk.", "..bbbb.."]
DAD_WALK = (DAD_HEAD + ["..ssss..", ".ssssss.", ".ssssss.", "kssssssk", "..ssss..", "..pppp..",
                        "..p..p..", ".pp..pp.", ".p....p.", "ff....ff"],
            DAD_HEAD + ["..ssss..", ".ssssss.", ".ssssss.", "kssssssk", "..ssss..", "..pppp..",
                        "..pppp..", "...pp...", "...pp...", "..fff..."])
DAD_STAND = DAD_WALK[1]
# crouching at a machine, screwdriver (m) moving up and down
DAD_FIX = ([r + "." for r in DAD_HEAD] + [".sssss...", "ssssssskm", ".pppppp..", "ff...pp.."],
           [r + "." for r in DAD_HEAD] + [".ssssskkm", "sssssss..", ".pppppp..", "ff...pp.."])
# standing at the work table, hands busy on the table top (row 7)
DAD_BENCH = ([r + "." for r in DAD_HEAD] + ["..ssss...", ".sssssskk", ".ssssss.m", ".ssssss..", "..ssss...",
                                            "..pppp...", "..p..p...", "..p..p...", ".pp..pp..", "ff....ff."],
             [r + "." for r in DAD_HEAD] + ["..ssss...", ".ssssssk.", ".sssssskm", ".ssssss..", "..ssss...",
                                            "..pppp...", "..p..p...", "..p..p...", ".pp..pp..", "ff....ff."])
# at the desk in the office window, typing on the MacBook (c = chair)
DAD_DESK = (["..kkk....", ".kkkhk...", ".kkkkek..", "Kkkkkkk..", ".bkkbbk..", "..bbbb...",
             "c.ssss...", "cssssss..", "csssssskk", "cpppppp..", "c....p...", "c....f..."],
            ["..kkk....", ".kkkhk...", ".kkkkek..", "Kkkkkkk..", ".bkkbbk..", "..bbbb...",
             "c.ssss...", "csssssskk", "cssssss..", "cpppppp..", "c....p...", "c....f..."])

# sport: running, pull-ups, swimming, and the bike he rides to the office
DAD_RUN = (DAD_HEAD + ["..ssss.k", ".ssssssk", "kssssss.", "k.ssss..", "..ssss..", "..pppp..",
                       "..pp..pp", ".pp....p", "pp.....f", "f......."],
           DAD_HEAD + ["k.ssss..", "kssssss.", ".ssssssk", "..ssss.k", "..ssss..", "..pppp..",
                       "...ppp..", "...pp.p.", "..pp...p", "..f....f"])
# pull-ups, front view: the bar is at row 3 in both frames
DAD_PULL = (["..kkkk..", ".kkhkkk.", ".kekkek.", "kbbbbbbk", "ssbbbbss", ".ssssss.", "..ssss..",
             "..ssss..", "..pppp..", "..p..p..", "..p..p..", "..f..f.."],
            ["........", "........", "........", "k......k", "s......s", "s.kkkk.s", "s.khkk.s",
             "s.ekke.s", "ssbbbbss", ".ssssss.", "..ssss..", "..pppp..", "..p..p..", "..p..p..", "..f..f.."])
DAD_SWIM = (["..kkk.....", ".kkhek...k", "wbbbbk..kk", "wwwwwwwwww"],
            ["..kkk.....", ".kkhek....", "wbbbbkkkk.", "wwwwwwwwww"])

BIKE = [".....s.......hh", "....sss.....h..", ".......fffff...", "......f.f..f...",
        ".www.f...f.fwww", "w...wf....fw..w", "w..#w......w#.w", "w...w......w..w", ".www........www"]
BIKE_C = dict(s="#222222", h="#555555", f="#D1495B", w="#2B2B2B", **{"#": "#888888"})


def dad_cycle(frame):
    """Dad on the bike, pedalling."""
    rider = ["....kkk...", "...kkkhk..", "...kkkkek.", "...bkkbbk.", "....bbbb..", "...sssss..",
             "..ssssssk.", "..sssss.kk"]
    s = sprite(rider, DAD_C, 1, 0) + sprite(BIKE, BIKE_C, 0, 8)
    leg = [(4, 8), (5, 8), (6, 9), (7, 10), (8, 11)] if frame == 0 else [(4, 8), (5, 8), (6, 8), (7, 9), (7, 10)]
    foot = (8, 12) if frame == 0 else (7, 11)
    return s + px(leg, DAD_C["p"]) + rect(foot[0], foot[1], 2, 1, DAD_C["f"])


WIFE_HEAD = [".www..", "wwwww.", "wwhkk.", "wwkek.", "wwkkk.", "Wwwww.", ".wwww."]
WIFE_WALK = (WIFE_HEAD + [".dddd.", "kddddk", ".dddd.", ".dddd.", ".dddd.", ".dddd.", ".dddd.", "f...f."],
             WIFE_HEAD + [".dddd.", "kddddk", ".dddd.", ".dddd.", ".dddd.", ".dddd.", ".dddd.", "..ff.."])
WIFE_SIT = WIFE_HEAD + [".dddd.", ".ddddk", ".dddd.", "dddddd", "....dd", "....dd", "....ff"]
WIFE_CHEER = ([".www.k.", "wwwwwd.", "wwhkkd.", "wwkekd.", "wwkkkd.", "Wwwwwd.", ".wwwwd."]
              + [".dddd..", "kdddd..", ".dddd..", ".dddd..", ".dddd..", ".dddd..", ".dddd..", "f...f.."],
              [".www..k", "wwwwwd.", "wwhkkd.", "wwkekd.", "wwkkkd.", "Wwwwwd.", ".wwww.."]
              + [".dddd..", "kdddd..", ".dddd..", ".dddd..", ".dddd..", ".dddd..", ".dddd..", "f...f.."])

GIRL_HEAD = [".RrR..", "rRrrR.", "Rrhkk.", "rRkek.", "rrkkk.", "Rrvvv."]
GIRL_WALK = (GIRL_HEAD + ["kvvvvk", "rvVvv.", "vvvvvv", ".k..k.", "f...f."],
             GIRL_HEAD + ["kvvvvk", "rvVvv.", "vvvvvv", "..kk..", "..ff.."])
GIRL_KICK = (GIRL_HEAD + [".vvvv.", ".vVvv.", "vvvvvv", ".k..k.", "f...f."],
             GIRL_HEAD + [".vvvv.", ".vVvv.", "vvvvvv", ".k...k", "f....f"])
GIRL_CLAP = (GIRL_HEAD + [".vvvkk", ".vVvv.", "vvvvvv", ".k..k.", "f...f."],
             GIRL_HEAD + ["kvvvv.k", ".vVvv..", "vvvvvv.", ".k..k..", "f...f.."])
GIRL_SEAT = [".RrR..", "rRrrR.", "Rrhkk.", "rRkek.", "rrkkk.", "Rrvvvk", "rvvvvvv", "....kk.", "....ff."]

SON_HEAD = ["..rr..", ".rkhk.", ".kkek."]
SON_WALK = (SON_HEAD + ["k.kk.k", ".tttt.", ".tTtt.", ".p..p.", ".f..f."],
            SON_HEAD + ["k.kk.k", ".tttt.", ".tTtt.", "..pp..", "..ff.."])
SON_CLAP = (SON_HEAD + ["..kkk.", ".ttttk", ".tTtt.", ".p..p.", ".f..f."],
            SON_HEAD + ["k.kk.k", ".tttt.", ".tTtt.", ".p..p.", ".f..f."])
SON_KICK = (SON_HEAD + ["..kk..", "ktttt.", ".tTttk", ".p..p.", ".f..f."],
            SON_HEAD + ["..kk..", "ktttt.", ".tTttk", ".p...p", ".f...f"])
# crouching on the floor, pushing the toy car
SON_PLAY = (["..rr...", ".rkhk..", ".kkek..", ".ttttk.", "tttttt.", "pppppp."],
            ["..rr...", ".rkhk..", ".kkek..", ".tttt..", "ttttttk", "pppppp."])

# what gets repaired
WASHER = (["gggggggggggg", "gwcwwwwwwwwg", "gwwwwwwwwwwg", "gggggggggggg", "gwwwddddwwwg", "gwwdiiiidwwg",
           "gwwdiiiidwwg", "gwwdiiiidwwg", "gwwdiiiidwwg", "gwwwddddwwwg", "gwwwwwwwwwwg", "gggggggggggg"],
          dict(g="#B8BDC4", w="#F2F4F6", c="#8A8F98", d="#6E7781", i="#9FC3D6"))
LAUNDRY = ([(4, 8), (5, 8), (6, 8)],      # resting at the bottom of the drum
           [(4, 6), (4, 7), (5, 8)],      # spinning: two frames
           [(6, 5), (7, 6), (7, 7)])
LAUNDRY_C = ("#E07A5F", "#4CC9F0", "#F4D35E")
CAR = ([".rrr..", "rrwrrr", ".k..k."], dict(r="#E63946", w="#9FD8FF", k="#2B2B2B"))
PHONE = (["kkk", "kbk", "kbk", "kkk"], dict(k="#2B2B2B", b="#4FB3E0"))


def laundry(frame, x=0, y=0):
    return "".join(rect(x + lx, y + ly, 1, 1, LAUNDRY_C[i]) for i, (lx, ly) in enumerate(LAUNDRY[frame]))

PERSON_TOP = ["..rrr..", ".rrkkk.", ".rkkek.", "..kkk..", "..kk...", ".xxxx..", "xxxxxx.", "xxxxxk.",
              ".xxxx..", ".pppp.."]
PERSON_LEGS = ([".p..p..", "ff..ff."], ["..pp...", "..ff..."])


def walk_y(rows):
    """Top row for a sprite whose feet stand on the pavement (row 112)."""
    return 113 - len(rows)


# ------------------------------------------------------------------ logos (simplified pixel versions)
LOGOS = {
    "gitlab": (["a......a", "aa....aa", "aabbbbaa", "baabbaab", ".bbaabb.", "..bbbb..", "...bb..."],
               dict(a="#FC6D26", b="#E24329")),
    "docker": (["...cc.....", ".cccccc...", "cccccccc.b", "bbbbbbbbbb", "bbbwbbbbb.", ".bbbbbbb..", "..bbbb...."],
               dict(c="#9FD8FF", b="#2496ED", w="#FFFFFF")),
    "test": (["......g", ".....gg", "g...gg.", "gg.gg..", ".ggg...", "..g...."], dict(g="#2EA043")),
    "helm": (["...hh...", ".h.hh.h.", "..hhhh..", "hhh..hhh", "hhh..hhh", "..hhhh..", ".h.hh.h.", "...hh..."],
             dict(h="#0F1689")),
    "argo": (["..oooo..", ".oOOOOo.", ".oOeeOo.", ".oOOOOo.", "..oooo..", ".o.oo.o.", "o..o..o."],
             dict(o="#EF7B4D", O="#FFFFFF", e="#2B2B2B")),
    "k8s": (["..bbbbb..", ".bbbwbbb.", "bbwbwbwbb", "bbbwwwbbb", "bwwwbwwwb", "bbbwwwbbb", "bbwbwbwbb",
             ".bbbwbbb.", "..bbbbb.."], dict(b="#326CE5", w="#FFFFFF")),
    "grafana": (["..ooo.o", ".oyyyoo", "oyo.oyo", "oy.o.yo", "oyo..yo", ".oyyyo.", "..ooo.."],
                dict(o="#F46800", y="#FBCA0A")),
    "terraform": (["pp......", "ppp.pp..", "ppp.ppp.", ".pp.ppp.", "....ppp.", "....pp.."],
                  dict(p="#7B42BC")),
}


def logo(name, x, y):
    rows, colors = LOGOS[name]
    return sprite(rows, colors, x, y)


# ------------------------------------------------------------------ choreography
def pct(t):
    return f"{t / T * 100:.3f}%"


class Actor:
    """Poses (sprites at a local origin, facing right) plus a timeline of
    segments (t0, t1, pose, (x0, y0), (x1, y1), facing) over the main loop."""

    def __init__(self, name, poses, segments, default="walk"):
        self.name, self.poses, self.segments, self.default = name, poses, segments, default

    def svg(self):
        x0, y0 = self.segments[0][3]
        inner = "".join(f'<g class="pose {self.name}-{p}"{"" if p == self.default else HIDE}>{s}</g>'
                        for p, s in self.poses.items())
        return f'<g class="{self.name}" transform="translate({x0} {y0})">{inner}</g>'

    def css(self):
        out, kf = [], []
        for t0, t1, pose, (xa, ya), (xb, yb), face in self.segments:
            n = max(abs(xb - xa), abs(yb - ya), 1)
            kf.append(f"{pct(t0)} {{ transform: translate({xa}px,{ya}px); animation-timing-function: steps({n},end); }}")
            kf.append(f"{pct(t1 - EPS)} {{ transform: translate({xb}px,{yb}px); animation-timing-function: steps(1,end); }}")
        xb, yb = self.segments[-1][4]
        kf.append(f"100% {{ transform: translate({xb}px,{yb}px); }}")
        out.append(f".{self.name} {{ animation: {self.name} {T}s infinite; }}")
        out.append(f"@keyframes {self.name} {{ {' '.join(kf)} }}")
        for p in self.poses:
            kf, last = [], None
            for t0, t1, pose, _, _, face in self.segments:
                val = f"opacity: {1 if pose == p else 0}; transform: scaleX({face});"
                if val != last:
                    kf.append(f"{pct(t0)} {{ {val} }}")
                    last = val
            kf.append(f"100% {{ {last} }}")
            out.append(f".{self.name}-{p} {{ animation: {self.name}-{p} {T}s steps(1,end) infinite; }}")
            out.append(f"@keyframes {self.name}-{p} {{ {' '.join(kf)} }}")
        return "\n".join(out)


def windows_css(cls, windows, inside):
    """Opacity `inside` within the (t0, t1) windows of the main loop, else the opposite."""
    outside = 1 - inside
    kf = [f"0% {{ opacity: {outside}; }}"]
    for a, b in windows:
        kf += [f"{pct(a)} {{ opacity: {inside}; }}", f"{pct(b)} {{ opacity: {outside}; }}"]
    kf.append(f"100% {{ opacity: {outside}; }}")
    return f".{cls} {{ animation: {cls} {T}s steps(1,end) infinite; }} @keyframes {cls} {{ {' '.join(kf)} }}"


# ------------------------------------------------------------------ flat layout
BX0, BX1 = 4, 184                   # the apartment building
FLOOR = 98                          # floor row of the flat; people inside stand on row 97
FRONT_DOOR = 85                     # where the family steps from the pavement into the flat
WASHER_X, DISHWASHER_X = 12, 52     # bathroom, kitchen
TABLE_X = 106                       # work table in the living room
SOFA_X = 150
OFFICE_X = 192
BIKE_HOME_X, BIKE_OFFICE_X = 98, 199   # where the bike is parked
BAR_X = 77                          # pull-up bar in the hallway doorway (dad's x; the bar is on row 80)


def inside(rows):
    """Top row for a sprite standing on the flat's floor."""
    return FLOOR - len(rows)


def build_actors():
    """The 88 s day: home together, a toy to fix, by bike to the office and back,
    pull-ups in the hallway, the washing machine, the dishwasher and a phone, and
    out for a walk together."""
    off = dict(son=0, girl=6, wife=15, dad=21)      # walking together, hand in hand
    y = dict(son=walk_y(SON_WALK[0]), girl=walk_y(GIRL_WALK[0]), wife=walk_y(WIFE_WALK[0]), dad=walk_y(DAD_WALK[0]))
    iy = dict(son=inside(SON_WALK[0]), girl=inside(GIRL_WALK[0]), wife=inside(WIFE_WALK[0]), dad=inside(DAD_WALK[0]))

    def together(who, t0, t1, b0, b1, face):
        return (t0, t1, "walk", (b0 + off[who], y[who]), (b1 + off[who], y[who]), face)

    def stay(t0, t1, pose, x, yy, face):
        return (t0, t1, pose, (x, yy), (x, yy), face)

    def go(t0, t1, pose, xa, xb, yy, face):
        return (t0, t1, pose, (xa, yy), (xb, yy), face)

    def home(who):          # walk to the front door and step in
        return [together(who, 0, 8, 6, 64, 1), stay(8, 8.6, "none", FRONT_DOOR, y[who], 1)]

    def out(who):           # step out and walk off together
        return [stay(82, 82.6, "none", FRONT_DOOR, y[who], -1), together(who, 82.6, 88, 64, 6, -1)]

    dy, idy = y["dad"], iy["dad"]
    CYCLE_Y = 113 - 17                                         # rider and bike, wheels on the pavement
    door = OFFICE_X + 25
    table = TABLE_X + 17                                       # right of the table, facing it
    wx, dwx, sofa_side = WASHER_X + 12, DISHWASHER_X - 10, SOFA_X - 4
    dad = home("dad") + [
        go(8.6, 9.9, "walk", FRONT_DOOR, table, idy, 1),
        stay(9.9, 18, "bench", table, idy, -1),                # the toy car
        go(18, 19.3, "walk", table, FRONT_DOOR, idy, -1),
        stay(19.3, 19.9, "none", FRONT_DOOR, dy, 1),
        go(19.9, 20.4, "walk", FRONT_DOOR, BIKE_HOME_X - 2, dy, 1),
        go(20.4, 23, "cycle", BIKE_HOME_X, BIKE_OFFICE_X, CYCLE_Y, 1),     # by bike to the office
        go(23, 24, "walk", BIKE_OFFICE_X + 7, door, dy, 1),
        stay(24, 24.6, "none", door, dy, 1),
        stay(24.6, 34, "desk", OFFICE_X + 3, 87, 1),           # at the MacBook
        stay(34, 34.6, "none", door, dy, -1),
        go(34.6, 35.4, "walk", door, BIKE_OFFICE_X + 7, dy, -1),
        go(35.4, 38, "cycle", BIKE_OFFICE_X, BIKE_HOME_X, CYCLE_Y, -1),    # and home again
        go(38, 38.6, "walk", BIKE_HOME_X - 2, FRONT_DOOR, dy, -1),
        stay(38.6, 39.2, "none", FRONT_DOOR, idy, -1),
        stay(39.2, 43.5, "pullup", BAR_X, 77, 1),              # a few pull-ups in the hallway doorway
        go(43.5, 45.5, "walk", BAR_X, wx, idy, -1),
        stay(45.5, 51, "fix", wx, inside(DAD_FIX[0]), -1),     # the washing machine
        go(51, 52.5, "walk", wx, dwx, idy, 1),
        stay(52.5, 62, "fix", dwx, inside(DAD_FIX[0]), 1),     # the dishwasher
        go(62, 66, "walk", dwx, table, idy, 1),
        stay(66, 74, "bench", table, idy, -1),                 # a phone
        go(74, 76, "walk", table, sofa_side, idy, 1),          # hands it back
        stay(76, 80, "stand", sofa_side, idy, 1),
        go(80, 82, "walk", sofa_side, FRONT_DOOR, idy, -1),
    ] + out("dad")
    wife_x = SOFA_X + 9
    wife = home("wife") + [
        go(8.6, 11.3, "walk", 64 + off["wife"], wife_x, iy["wife"], 1),
        stay(11.3, 74, "sit", wife_x, inside(WIFE_SIT), 1),                 # on the sofa
        stay(74, 79.5, "cheer", wife_x, iy["wife"], -1),                    # her phone works again
        go(79.5, 82, "walk", wife_x, 64 + off["wife"], iy["wife"], -1),
    ] + out("wife")
    girl = home("girl") + [
        go(8.6, 10.7, "walk", 64 + off["girl"], table + 10, iy["girl"], 1),
        stay(10.7, 18, "clap", table + 10, iy["girl"], -1),    # watching the toy being fixed
        stay(18, 30, "clap", SOFA_X + 1, iy["girl"], -1),      # her brother drives it
        stay(30, 62, "kick", 128, iy["girl"], 1),              # ball game
        stay(62, 74, "sit", SOFA_X + 16, inside(GIRL_SEAT) - 1, 1),         # next to mum, on the seat
        stay(74, 79, "clap", SOFA_X + 16, iy["girl"], -1),
        go(79, 82, "walk", SOFA_X + 16, 64 + off["girl"], iy["girl"], -1),
    ] + out("girl")
    son = home("son") + [
        go(8.6, 11.2, "walk", 64 + off["son"], table + 18, iy["son"], 1),
        stay(11.2, 18, "clap", table + 18, iy["son"], -1),
        stay(18, 30, "play", 128, inside(SON_PLAY[0]), 1),     # the car runs again
        stay(30, 62, "kick", 144, iy["son"], -1),
        stay(62, 74, "play", 134, inside(SON_PLAY[0]), 1),
        stay(74, 79, "clap", SOFA_X + 22, iy["son"], -1),
        go(79, 82, "walk", SOFA_X + 22, 64 + off["son"], iy["son"], -1),
    ] + out("son")
    return dad, wife, girl, son


# ------------------------------------------------------------------ scene
def scene(p, mode):
    night = mode == "night"
    rnd = random.Random(7)
    base, lights, interior, people, items, css = [], [], [], [], [], []

    # sky, sun or moon and stars, clouds
    base.append(rect(0, 0, W, 34, p["sky1"]) + rect(0, 34, W, 32, p["sky2"]) + rect(0, 66, W, 34, p["sky3"]))
    for x in range(0, W, 2):
        base.append(rect(x + (x // 2) % 2, 33, 1, 1, p["sky2"]) + rect(x + (x // 2 + 1) % 2, 65, 1, 1, p["sky3"]))
    if night:
        lights.append(sprite([".mmm.", "mmmm.", "mmm..", "mmmm.", ".mmm."], {"m": p["sun"]}, 318, 6))
        for _ in range(60):
            x, y = rnd.randrange(4, W - 4), rnd.randrange(3, 60)
            if (x < 152 and y < 36) or (BX0 <= x <= BX1 and y >= 30) or (186 <= x <= 256 and y >= 28) or (252 <= x <= 398 and y >= 16):
                continue
            lights.append(f'<rect class="tw" style="animation-duration:{rnd.uniform(1.6, 4):.1f}s;'
                          f'animation-delay:-{rnd.uniform(0, 4):.1f}s" x="{x}" y="{y}" width="1" height="1" fill="#FFFFFF"/>')
    else:
        base.append(sprite(["..ss..", ".SSSS.", "SSSSSS", "SSSSSS", ".SSSS.", "..ss.."],
                           {"s": p["sun2"], "S": p["sun"]}, 316, 5))
    cloud = ["...cc.....", ".ccccc.cc.", "cccccccccc", ".CCCCCCCC."]
    for y, dur, delay in ((12, 100, 10), (24, 130, 80), (6, 160, 40)):
        base.append(f'<g class="cloud" style="animation-duration:{dur}s;animation-delay:-{delay}s">'
                    f'{sprite(cloud, {"c": p["cloud"], "C": p["cloud2"]}, 0, y)}</g>')

    # hills, one path per layer
    for color, fn in ((p["hill1"], lambda x: 14 + 6 * math.sin(x / 23) + 3 * math.sin(x / 7.3)),
                      (p["hill2"], lambda x: 8 + 4 * math.sin(x / 17 + 2) + 2 * math.sin(x / 5.1))):
        d = "M0,96" + "".join(f"V{96-int(fn(x))}H{x+1}" for x in range(W)) + "V96Z"
        base.append(f'<path d="{d}" fill="{color}"/>')

    # ground: grass, pavement (people walk at row 112), front grass with flowers
    base.append(rect(0, 92, W, 8, p["grass"]) + rect(0, 100, W, 14, p["walk"]) + rect(0, 100, W, 1, p["curb"])
                + rect(0, 114, W, 1, p["curb"]) + rect(0, 115, W, 17, p["grass2"]))
    base.append("".join(rect(x, 101, 1, 13, p["joint"]) for x in range(6, W, 16)))
    for _ in range(90):
        base.append(rect(rnd.randrange(0, W), rnd.randrange(117, 131), 1, 1,
                         rnd.choice([p["flower1"], p["flower2"], p["flower3"], p["grass"]])))

    # --- apartment building: two floors of neighbours, the family's flat cut open below them
    bw = BX1 - BX0 + 1
    base.append(rect(BX0 - 1, 40, bw + 2, 2, p["roofband"]) + rect(BX0, 42, bw, 33, p["plaster"])
                + rect(BX0, 75, bw, 2, p["ledge"]) + rect(BX0, 77, 2, 23, p["plaster"]) + rect(BX1 - 1, 77, 2, 23, p["plaster"]))
    base.append(rect(170, 33, 1, 7, p["metal"]) + rect(167, 34, 7, 1, p["metal"]) + rect(168, 36, 5, 1, p["metal"]))
    for wy in (45, 61):
        for i in range(10):
            wx = BX0 + 6 + i * 18
            base.append(rect(wx - 1, wy - 1, 10, 11, p["plaster2"]) + rect(wx, wy, 8, 9, p["glass"])
                        + rect(wx, wy, 8, 1, p["glass2"]) + rect(wx - 1, wy + 10, 10, 1, p["ledge"]))
            if night and rnd.random() < 0.35:
                lights.append(rect(wx, wy, 8, 9, p["lit"]))
            lights.append(rect(wx + 4, wy, 1, 9, p["plaster2"]))

    # --- our flat, lit at night: bathroom, kitchen, hallway, living room
    fl = [rect(6, 77, 177, 21, p["room"]) + rect(6, 77, 177, 1, p["room2"]) + rect(6, 97, 177, 1, p["room2"]),
          rect(6, FLOOR, 177, 2, p["floorw"]) + "".join(rect(x, FLOOR, 1, 2, p["floorw2"]) for x in range(10, 183, 9))]
    fl.append(rect(6, 78, 28, 19, p["tile"]) + "".join(rect(x, 78, 1, 19, p["tile2"]) for x in range(9, 34, 4))
              + "".join(rect(6, ty, 28, 1, p["tile2"]) for ty in range(81, 97, 4)))
    fl.append("".join(rect(wx, 77, 1, 21, p["wallline"]) for wx in (34, 75, 101)))
    # bathroom: the washing machine (broken: red light; repaired: the drum spins) and a laundry basket
    wx0, wy0 = WASHER_X, 86
    fl.append(sprite(*WASHER, wx0, wy0))
    fl.append(f'<g class="washbroken">{laundry(0, wx0, wy0)}'
              f'<rect class="blink" x="{wx0+9}" y="{wy0+1}" width="1" height="1" fill="#FF3B30"/></g>')
    fl.append(f'<g class="washrun"{HIDE}>{frames(laundry(1, wx0, wy0), laundry(2, wx0, wy0), "f", 0.3)}'
              f'{rect(wx0 + 9, wy0 + 1, 1, 1, "#2EA043")}</g>')
    fl.append(rect(26, 92, 6, 6, p["wood"]) + rect(26, 92, 6, 1, p["wood2"]) + rect(27, 91, 4, 1, "#E07A5F"))
    # kitchen: fridge, wall cabinets, counter with the dishwasher, sink
    fl.append(rect(36, 79, 7, 19, p["appliance"]) + rect(36, 79, 7, 1, p["appliance2"]) + rect(36, 85, 7, 1, p["appliance2"])
              + rect(41, 81, 1, 3, p["metal"]) + rect(41, 87, 1, 4, p["metal"]))
    fl.append(rect(45, 79, 28, 5, p["cabinet"]) + rect(54, 79, 1, 5, p["cabinet2"]) + rect(63, 79, 1, 5, p["cabinet2"])
              + rect(45, 83, 28, 1, p["cabinet2"]))
    fl.append(rect(43, 88, 31, 1, p["counter"]) + rect(43, 89, 31, 9, p["cabinet"])
              + "".join(rect(x, 89, 1, 9, p["cabinet2"]) for x in (51, 62, 68))
              + px([(49, 91), (64, 91), (70, 91)], p["cabinet2"]))
    fl.append(rect(64, 88, 5, 1, p["metal"]) + rect(66, 85, 1, 3, p["metal"]) + rect(66, 85, 2, 1, p["metal"]))
    dx = DISHWASHER_X
    closed = (rect(dx, 89, 10, 9, p["appliance"]) + rect(dx, 89, 10, 1, p["appliance2"])
              + rect(dx + 2, 91, 6, 1, p["metal"]) + rect(dx + 8, 89, 1, 1, "#2EA043"))
    opened = (rect(dx, 89, 10, 7, "#4A4F57") + rect(dx + 1, 91, 8, 1, p["metal"]) + rect(dx + 1, 94, 8, 1, p["metal"])
              + px([(dx + 2, 90), (dx + 4, 90), (dx + 6, 90), (dx + 3, 93), (dx + 5, 93)], "#FFFFFF")
              + rect(dx - 1, 96, 12, 2, p["appliance"]) + rect(dx - 1, 96, 12, 1, p["appliance2"]))
    fl.append(f'<g class="dwclosed">{closed}</g><g class="dwopen"{HIDE}>{opened}</g>')
    # hallway: a doorway with the pull-up bar, the old Kindle showing the week, router and
    # Raspberry Pi on top of the 3D printer that is still in its box
    fl.append(rect(76, 79, 1, 19, p["wood2"]) + rect(86, 79, 1, 19, p["wood2"]) + rect(76, 79, 11, 1, p["wood2"])
              + rect(76, 80, 11, 1, p["metal"]))
    fl.append(rect(90, 79, 7, 9, "#3A3A3A") + rect(91, 80, 5, 7, "#D7D6CC") + rect(91, 80, 5, 1, "#5A5A55")
              + px([(91, 82), (93, 82), (95, 82), (92, 84), (94, 84), (91, 86), (93, 86)], "#6B6B65"))
    fl.append(f'<g class="einkflash"{HIDE}>{rect(91, 80, 5, 7, "#1A1A1A")}</g>')
    fl.append(rect(88, 90, 13, 8, p["carton"]) + rect(88, 90, 13, 1, p["carton2"]) + text("P2S", 89, 92, "#6B4A2B"))
    fl.append(rect(89, 88, 6, 2, "#F2F2F2") + rect(89, 88, 6, 1, "#E2001A") + rect(90, 89, 1, 1, "#2EA043")
              + rect(95, 88, 4, 2, "#2E7D32") + rect(97, 88, 1, 1, "#FF3B30"))
    fl.append('<rect class="blink" style="animation-duration:.9s" x="98" y="88" width="1" height="1" fill="#7EE787"/>')
    # living room: tool board, work table with toolbox and lamp, sofa under the window, rug, plant
    fl.append(rect(156, 79, 15, 8, p["frame"]) + rect(157, 80, 13, 6, p["glass"]) + rect(163, 80, 1, 6, p["frame"]))
    fl.append(rect(105, 79, 19, 7, p["cabinet2"])
              + rect(107, 80, 1, 3, "#2F6FA7") + rect(107, 83, 1, 2, p["metal"])
              + rect(110, 80, 1, 4, "#D1495B") + rect(112, 80, 1, 4, "#D1495B") + rect(111, 83, 1, 2, p["metal"])
              + rect(115, 80, 4, 1, "#6E7781") + rect(116, 81, 1, 4, p["wood"])
              + rect(120, 80, 2, 2, "#F4A261") + rect(121, 82, 1, 3, "#6E7781"))
    tx = TABLE_X
    fl.append(rect(tx, 90, 17, 1, p["wood"]) + rect(tx, 91, 17, 1, p["wood2"])
              + rect(tx + 1, 92, 1, 6, p["wood2"]) + rect(tx + 15, 92, 1, 6, p["wood2"])
              + rect(tx + 4, 94, 6, 4, "#D1495B") + rect(tx + 6, 93, 2, 1, "#6E7781"))
    fl.append(rect(tx + 1, 89, 3, 1, p["metal"]) + px(line(tx + 2, 88, tx + 4, 86), p["metal"])
              + rect(tx + 4, 85, 3, 1, "#4A4F57") + (rect(tx + 4, 86, 3, 1, "#FFE29A") if night else ""))
    fl.append(f'<g class="cartable"{HIDE}>{sprite(*CAR, tx + 10, 87)}</g>')
    fl.append(f'<g class="phonetable"{HIDE}>{sprite(*PHONE, tx + 13, 86)}'
              f'<rect class="blink" style="animation-duration:.5s" x="{tx + 14}" y="85" width="1" height="1" fill="#FFA657"/></g>')
    sx = SOFA_X
    fl.append(rect(sx + 1, 88, 25, 5, p["sofa2"]) + rect(sx + 2, 89, 23, 1, p["sofa"])
              + rect(sx, 93, 27, 3, p["sofa"]) + rect(sx, 90, 2, 6, p["sofa2"]) + rect(sx + 25, 90, 2, 6, p["sofa2"])
              + rect(sx + 1, 96, 1, 2, p["wood2"]) + rect(sx + 25, 96, 1, 2, p["wood2"]))
    fl.append(rect(126, FLOOR, 22, 1, p["rug"]))
    fl.append(rect(179, 93, 3, 5, "#B5653D")
              + sprite([".g.g", "gggg", ".gG.", "gGgg", ".gg."], dict(g="#3E8E41", G="#57B05A"), 178, 88))
    fl.append(f'<g class="carfloor"{HIDE}><g class="carmove">{sprite(*CAR)}</g></g>'
              f'<g class="carfloor2"{HIDE}><g class="carmove2">{sprite(*CAR)}</g></g>')
    interior.append("".join(fl))
    base.append(f'<g class="bikehome">{sprite(BIKE, BIKE_C, BIKE_HOME_X, 104)}</g>'
                f'<g class="bikeoffice"{HIDE}>{sprite(BIKE, BIKE_C, BIKE_OFFICE_X, 104)}</g>')
    for lx in (189,):
        base.append(rect(lx, 76, 1, 24, p["lamp"]) + rect(lx - 2, 75, 5, 2, p["lamp"]))
        if night:
            lights.append(f'<polygon points="{lx-2},77 {lx+3},77 {lx+12},113 {lx-11},113" '
                          f'fill="{p["lampglow"]}" opacity="0.13"/>')
            lights.append(rect(lx - 1, 77, 3, 1, p["lampglow"]))

    # --- Claranet office with a MacBook Pro on the desk
    ox, oy, ow = OFFICE_X, 36, 60
    base.append(rect(ox, oy, ow, 64, p["frame"]) + rect(ox, oy, ow, 8, p["signband"]))
    lights.append(text_c("CLARANET", ox + ow // 2, oy + 2, p["signtext"]))
    base.append(rect(ox + 50, oy - 8, 1, 8, p["metal"]))
    lights.append(f'<rect class="blink" x="{ox+49}" y="{oy-9}" width="3" height="2" fill="#FF3B30"/>')
    for j in range(5):
        for i in range(6):
            wx, wy = ox + 3 + i * 9, oy + 10 + j * 8
            base.append(rect(wx, wy, 6, 6, p["glass"]) + rect(wx, wy, 6, 1, p["glass2"]))
            if night and rnd.random() < 0.4:
                lights.append(rect(wx, wy, 6, 6, p["lit"]))
    base.append(rect(ox + 3, 86, 18, 13, p["glass"]) + rect(ox + 39, 86, 18, 13, p["glass"])
                + rect(ox + 24, 86, 12, 14, p["glass2"]) + rect(ox + 29, 86, 1, 14, p["frame"]))
    base.append(rect(ox + 5, 94, 14, 1, p["wood"]) + rect(ox + 6, 95, 1, 4, p["wood"]) + rect(ox + 17, 95, 1, 4, p["wood"]))
    base.append(rect(ox + 10, 88, 8, 5, "#C9CDD3") + rect(ox + 9, 93, 10, 1, "#AEB3BA"))
    code = "".join(rect(ox + 11 + (i * 3) % 4, 89 + i, 2 + i % 3, 1, c)
                   for i, c in enumerate(["#7EE787", "#79C0FF", "#FFA657", "#D2A8FF", "#7EE787", "#79C0FF"]))
    lights.append(f'<clipPath id="scr-{mode}"><rect x="{ox+11}" y="89" width="6" height="3"/></clipPath>'
                  f'<rect x="{ox+11}" y="89" width="6" height="3" fill="#0D1117"/>'
                  f'<g clip-path="url(#scr-{mode})"><g class="code">{code}</g></g>')
    base.append(sprite(["..gg..", ".gGgg.", "gggGg.", ".gggg.", "..pp..", "..pp..", ".pppp."],
                       dict(g="#3E8E41", G="#57B05A", p="#B5653D"), ox + 45, 92))

    # --- commit pipe with a junction box, Terraform plaque on the factory
    fx0, fx1 = 264, 396
    base.append(rect(ox + ow, 66, fx0 - ox - ow, 4, p["metal"]) + rect(ox + ow, 66, fx0 - ox - ow, 1, p["metal2"]))
    base.append(rect(253, 60, 11, 5, "#2B2B2B") + rect(254, 61, 9, 1, p["metal2"]) + rect(258, 65, 1, 1, p["metal"]))
    base.append(rect(254, 46, 10, 10, p["plate"]) + logo("terraform", 255, 48))
    for i, c in enumerate(["#7EE787", "#79C0FF", "#D2A8FF", "#FFA657"]):
        interior.append(f'<rect class="commit" style="animation-delay:-{i*0.75:.2f}s" x="{ox+ow}" y="67" '
                        f'width="2" height="2" fill="{c}"/>')

    # --- factory exterior: brick, sawtooth roof, chimney, Grafana billboard
    base.append(rect(fx0, 46, fx1 - fx0, 54, p["brick"]))
    for t in range(7):
        tx = fx0 + t * 19
        for k in range(19):
            if tx + k >= fx1:
                break
            hgt = 1 + k * 8 // 19
            base.append(rect(tx + k, 46 - hgt, 1, hgt, p["roof"]))
    base.append(rect(fx0 + 6, 28, 7, 12, p["chimney"]) + rect(fx0 + 5, 27, 9, 2, p["brick2"]))
    for i in range(3):
        base.append(f'<g class="smoke" style="animation-delay:-{i}s">'
                    f'{sprite([".ss.", "ssss", ".ss."], {"s": p["smoke"]}, fx0 + 7, 23)}</g>')
    bx, by = 362, 18
    base.append(rect(bx + 4, by + 17, 1, 5, p["metal"]) + rect(bx + 27, by + 17, 1, 5, p["metal"])
                + rect(bx, by, 32, 18, "#2B2B2B"))
    lights.append(rect(bx + 1, by + 1, 30, 16, "#111217") + logo("grafana", bx + 2, by + 5))
    graph = [8, 6, 7, 3, 5, 4, 7, 2, 5, 3, 6, 4]
    gpts = [(i, graph[i % len(graph)]) for i in range(48)]
    lights.append(f'<clipPath id="graf-{mode}"><rect x="{bx+11}" y="{by+3}" width="19" height="12"/></clipPath>'
                  f'<g clip-path="url(#graf-{mode})"><g class="graph">'
                  + "".join(rect(bx + 11 + gx, by + 4 + gy, 1, 1, "#F46800") for gx, gy in gpts)
                  + "".join(rect(bx + 11 + gx, by + 5 + gy, 1, 10 - gy, "#3B2414") for gx, gy in gpts)
                  + "</g></g>")

    # --- factory interior, lit at night: the pipeline stations in order
    interior.append(rect(fx0 + 3, 54, fx1 - fx0 - 6, 45, p["interior"]) + rect(fx0 + 3, 98, fx1 - fx0 - 6, 1, p["interior2"]))
    interior.append(rect(fx0, 46, fx1 - fx0, 8, p["panel"]))
    ticker = "AI AGENTS  GITLAB CI  DOCKER  HELM  ARGO CD  KUBERNETES  TERRAFORM  GRAFANA  "
    tw = text_width(ticker) + 2
    interior.append(f'<clipPath id="led-{mode}"><rect x="{fx0+3}" y="47" width="{fx1-fx0-6}" height="6"/></clipPath>'
                    f'<g clip-path="url(#led-{mode})"><g class="ticker">'
                    f'{text(ticker, fx0 + 4, 48, p["led"])}{text(ticker, fx0 + 4 + tw, 48, p["led"])}</g></g>')
    css.append(f".ticker {{ animation: ticker {tw/10:.1f}s steps({tw}) infinite; }}"
               f"@keyframes ticker {{ to {{ transform: translateX(-{tw}px); }} }}")
    interior.append(rect(fx0, 66, 8, 4, p["metal"]) + rect(fx0, 66, 8, 1, p["metal2"]))
    interior.append(rect(fx0 + 3, 62, fx1 - fx0 - 6, 1, p["machine2"]))
    stations = [(279, "CODE", "gitlab"), (301, "BUILD", "docker"), (323, "TEST", "test"),
                (345, "PACK", "helm"), (367, "SYNC", "argo")]
    lamp_colors = ["#FC6D26", "#2496ED", "#2EA043", "#5B6BFF", "#EF7B4D"]
    for i, (cx, label, lg) in enumerate(stations):
        rows, _ = LOGOS[lg]
        interior.append(text_c(label, cx, 56, p["label"])
                        + rect(cx - 5, 63, 1, 1, p["machine2"]) + rect(cx + 4, 63, 1, 1, p["machine2"])
                        + rect(cx - 7, 64, 14, 13, p["machine"]) + rect(cx - 7, 76, 14, 1, p["machine2"])
                        + rect(cx - 6, 65, 12, 10, p["plate"])
                        + logo(lg, cx - len(rows[0]) // 2, 65 + (10 - len(rows)) // 2)
                        + rect(cx - 1, 77, 3, 4, p["machine2"]))
        interior.append(f'<rect class="blink" style="animation-duration:{1.2 + i*0.3:.1f}s" x="{cx-1}" y="81" '
                        f'width="3" height="1" fill="{lamp_colors[i]}"/>')
        if i < len(stations) - 1:
            interior.append(sprite(["#..", "##.", "###", "##.", "#.."], {"#": p["arrow"]}, cx + 9, 68))
    interior.append(text_c("RUN", 386, 56, p["label"]) + logo("k8s", 382, 65) + rect(fx1 - 3, 82, 3, 18, p["door"]))
    belt0, belt1 = fx0 + 4, 406
    interior.append(rect(belt0, 92, belt1 - belt0, 2, p["belt"]))
    interior.append("".join(rect(x + 1, 94, 2, 1, p["roller"]) + rect(x + 2, 95, 1, 4, p["machine2"])
                            for x in range(belt0, belt1, 7)))
    interior.append(f'<clipPath id="belt-{mode}"><rect x="{belt0}" y="92" width="{belt1-belt0}" height="1"/></clipPath>'
                    f'<g clip-path="url(#belt-{mode})"><g class="belt">'
                    + "".join(rect(x, 92, 2, 1, p["roller"]) for x in range(belt0 - 6, belt1 + 6, 6)) + "</g></g>")
    interior.append(rect(398, 96, 12, 4, p["metal"]))

    # --- what travels the belt: code -> image -> tested image -> Helm chart -> package
    states = [
        ("code", ["wwwww.", "wbbbww", "wwwwww", "wggggw", "wwwwww", "wpppww", "wwwwww"],
         dict(w="#FFFFFF", b="#79C0FF", g="#7EE787", p="#D2A8FF")),
        ("image", ["bbbbbbbb", "bLbLbLbb", "bLbLbLbb", "bbbbbbbb", "BBBBBBBB"], dict(b="#2496ED", L="#9FD8FF", B="#1B6FB0")),
        ("tested", ["bbbbbggg", "bLbLbgGg", "bLbLbggg", "bbbbbbbb", "BBBBBBBB"],
         dict(b="#2496ED", L="#9FD8FF", B="#1B6FB0", g="#2EA043", G="#FFFFFF")),
        ("chart", ["nnnnnnnn", "nnnwnwnn", "nnnnwnnn", "nnnwnwnn", "NNNNNNNN"], dict(n="#0F1689", w="#FFFFFF", N="#090E5C")),
        ("release", ["nnnntnnnn", "nnnntnnnn", "nnlllnnnn", "nnlllnnnn", "nnnnnnnnn", "NNNNNNNNN"],
         dict(n="#C8945C", N="#A8743F", t="#E8C994", l="#326CE5")),
    ]
    start, end, move_end = 272, 398, 62.5

    def at(xpos):
        return (xpos - start) / (end - start) * move_end
    edges = [0, at(297), at(319), at(341), at(363), 100]
    for k, (name, _, _) in enumerate(states):
        a, b = edges[k], edges[k + 1]
        kf = ([f"0%, {a - 0.01:.2f}% {{ opacity: 0; }}"] if a > 0 else []) + [f"{a:.2f}% {{ opacity: 1; }}"]
        if b < 100:
            kf.append(f"{b:.2f}%, 100% {{ opacity: 0; }}")
        css.append(f".st-{name} {{ animation: st-{name} {TI}s steps(1,end) infinite; }} "
                   f"@keyframes st-{name} {{ {' '.join(kf)} }}")
    cust_y = walk_y(PERSON_TOP + PERSON_LEGS[0])
    css.append(f"""
.item {{ animation: item {TI}s linear infinite; }}
@keyframes item {{
  0% {{ transform: translate({start}px, 0px); animation-timing-function: steps({end-start}); }}
  {move_end}% {{ transform: translate({end}px, 0px); animation-timing-function: steps(1); }}
  70% {{ transform: translate({end}px, 0px); }}
  70.01% {{ transform: translate(409px, 18px); }}
  90% {{ transform: translate(433px, 18px); opacity: 1; }}
  90.01%, 100% {{ transform: translate(433px, 18px); opacity: 0; }}
}}
.cust {{ animation: cust {TI}s linear infinite; }}
@keyframes cust {{
  0%, 50% {{ transform: translate(428px, {cust_y}px); }}
  {move_end}%, 70% {{ transform: translate(404px, {cust_y}px); }}
  90%, 100% {{ transform: translate(428px, {cust_y}px); }}
}}
.custflip {{ transform-box: fill-box; transform-origin: center; animation: custflip {TI}s linear infinite; }}
@keyframes custflip {{ 0%, 69.9% {{ transform: scaleX(-1); }} 70%, 99.9% {{ transform: scaleX(1); }} 100% {{ transform: scaleX(-1); }} }}
""")
    customers = [dict(r="#2B2118", x="#2A9D8F", p="#264653"), dict(r="#C08552", x="#E76F51", p="#3D405B"),
                 dict(r="#457B9D", x="#6D597A", p="#22223B"), dict(r="#1F1F1F", x="#F4A261", p="#2B2D42")]
    static_x = [276, 298, 320, 342]          # reduced motion: one item at each station
    for i, cc in enumerate(customers):
        delay = f"animation-delay:-{i*4}s"
        cc = dict(SKIN, f="#151515", **cc)
        people.append(f'<g class="cust" style="{delay}" transform="translate(440 {cust_y})"><g class="custflip" style="{delay}">'
                      + sprite(PERSON_TOP, cc)
                      + frames(sprite(PERSON_LEGS[0], cc, 0, 10), sprite(PERSON_LEGS[1], cc, 0, 10))
                      + "</g></g>")
        g = "".join(f'<g class="st-{n}" style="{delay}"{"" if k == i else HIDE} transform="translate(0 {92 - len(r)})">'
                    f'{sprite(r, c)}</g>' for k, (n, r, c) in enumerate(states))
        items.append(f'<g class="item" style="{delay}" transform="translate({static_x[i]} 0)">{g}</g>')

    # --- the family and dad
    dad_seg, wife_seg, girl_seg, son_seg = build_actors()
    dad = Actor("dad", {
        "walk": frames(sprite(DAD_WALK[0], DAD_C), sprite(DAD_WALK[1], DAD_C)),
        "stand": sprite(DAD_STAND, DAD_C),
        "cycle": frames(dad_cycle(0), dad_cycle(1), "f", 0.4),
        "pullup": frames(sprite(DAD_PULL[0], DAD_C), sprite(DAD_PULL[1], DAD_C), "f", 1.4),
        "bench": frames(sprite(DAD_BENCH[0], DAD_C), sprite(DAD_BENCH[1], DAD_C), "f", 0.5),
        "fix": frames(sprite(DAD_FIX[0], DAD_C), sprite(DAD_FIX[1], DAD_C), "f", 0.5),
        "desk": frames(sprite(DAD_DESK[0], DAD_C), sprite(DAD_DESK[1], DAD_C), "f", 0.3),
        "none": "",
    }, dad_seg)
    wife = Actor("wife", {
        "walk": frames(sprite(WIFE_WALK[0], WIFE_C), sprite(WIFE_WALK[1], WIFE_C)),
        "sit": sprite(WIFE_SIT, WIFE_C),
        "cheer": frames(sprite(WIFE_CHEER[0], WIFE_C), sprite(WIFE_CHEER[1], WIFE_C), "f", 0.5),
        "none": "",
    }, wife_seg)
    girl = Actor("girl", {
        "walk": frames(sprite(GIRL_WALK[0], GIRL_C), sprite(GIRL_WALK[1], GIRL_C)),
        "clap": frames(sprite(GIRL_CLAP[0], GIRL_C), sprite(GIRL_CLAP[1], GIRL_C), "f", 0.4),
        "kick": frames(sprite(GIRL_KICK[0], GIRL_C), sprite(GIRL_KICK[1], GIRL_C), "f", 1.2),
        "sit": sprite(GIRL_SEAT, GIRL_C),
        "none": "",
    }, girl_seg)
    son = Actor("son", {
        "walk": frames(sprite(SON_WALK[0], SON_C), sprite(SON_WALK[1], SON_C), "f", 0.5),
        "clap": frames(sprite(SON_CLAP[0], SON_C), sprite(SON_CLAP[1], SON_C), "f", 0.4),
        "kick": frames(sprite(SON_KICK[0], SON_C), sprite(SON_KICK[1], SON_C), "f", 1.2),
        "play": frames(sprite(SON_PLAY[0], SON_C), sprite(SON_PLAY[1], SON_C), "f", 0.6),
        "none": "",
    }, son_seg)
    ball = (f'<g class="ballvis"{HIDE}><g class="ball">'
            f'{sprite(["rr", "rw"], dict(r="#E63946", w="#FFFFFF"))}</g></g>')
    family = [son.svg(), girl.svg(), wife.svg(), dad.svg(), ball]
    css += [dad.css(), wife.css(), girl.css(), son.css(),
            windows_css("ballvis", [(30, 62)], 1),
            windows_css("washbroken", [(51, T)], 0), windows_css("washrun", [(51, T)], 1),
            windows_css("bikehome", [(20.4, 38)], 0), windows_css("bikeoffice", [(23, 35.4)], 1),
            windows_css("dwclosed", [(52.5, 62)], 0), windows_css("dwopen", [(52.5, 62)], 1),
            windows_css("cartable", [(8.6, 18)], 1), windows_css("carfloor", [(18, 30)], 1), windows_css("carfloor2", [(62, 74)], 1),
            windows_css("phonetable", [(66, 74)], 1),
            windows_css("einkflash", [(30, 30.6), (60, 60.6)], 1)]

    # --- title
    title = "HICHAM BOULAHBOUB"
    head = (text(title, 9, 8, p["shadow"], 2) + text(title, 8, 7, p["title"], 2)
            + text("SOFTWARE ENGINEER", 8, 21, p["sub"]) + text("AGENTIC AI AND PLATFORMS", 8, 28, p["sub"]))
    tint = rect(0, 0, W, H, NIGHT_TINT, ' opacity="0.28"') if night else ""

    style = f"""
rect, path, polygon {{ shape-rendering: crispEdges; }}
.fa {{ animation: fa .6s steps(1) infinite; }}
.fb {{ animation: fb .6s steps(1) infinite; }}
@keyframes fa {{ 0% {{ opacity: 1; }} 50% {{ opacity: 0; }} }}
@keyframes fb {{ 0% {{ opacity: 0; }} 50% {{ opacity: 1; }} }}
.pose {{ transform-box: fill-box; transform-origin: center; }}
.ball {{ animation: ball 1.2s infinite; }}
@keyframes ball {{
  0% {{ transform: translate(135px, 96px); animation-timing-function: steps(2); }}
  25% {{ transform: translate(138px, 93px); animation-timing-function: steps(2); }}
  50% {{ transform: translate(141px, 96px); animation-timing-function: steps(2); }}
  75% {{ transform: translate(138px, 93px); animation-timing-function: steps(2); }}
  100% {{ transform: translate(135px, 96px); }}
}}
.carmove {{ animation: carmove 3s infinite; }}
@keyframes carmove {{
  0% {{ transform: translate(136px, 95px); animation-timing-function: steps(8,end); }}
  50% {{ transform: translate(144px, 95px); animation-timing-function: steps(8,end); }}
  100% {{ transform: translate(136px, 95px); }}
}}
.carmove2 {{ animation: carmove2 3s infinite; }}
@keyframes carmove2 {{
  0% {{ transform: translate(142px, 95px); animation-timing-function: steps(7,end); }}
  50% {{ transform: translate(149px, 95px); animation-timing-function: steps(7,end); }}
  100% {{ transform: translate(142px, 95px); }}
}}
.cloud {{ animation: cloud 100s linear infinite; }}
@keyframes cloud {{ from {{ transform: translateX(-20px); }} to {{ transform: translateX({W+20}px); }} }}
.smoke {{ animation: smoke 3s steps(12) infinite; }}
@keyframes smoke {{ from {{ transform: translate(0, 0); opacity: .9; }} to {{ transform: translate(4px, -14px); opacity: 0; }} }}
.commit {{ animation: commit 3s steps(20) infinite; }}
@keyframes commit {{ from {{ transform: translateX(0); }} to {{ transform: translateX(20px); }} }}
.belt {{ animation: belt .6s steps(6) infinite; }}
@keyframes belt {{ to {{ transform: translateX(6px); }} }}
.code {{ animation: code 1.8s steps(3) infinite; }}
@keyframes code {{ to {{ transform: translateY(-3px); }} }}
.graph {{ animation: graph 4.8s steps(24) infinite; }}
@keyframes graph {{ to {{ transform: translateX(-24px); }} }}
.blink {{ animation: blink 2s steps(1) infinite; }}
@keyframes blink {{ 50% {{ opacity: .2; }} }}
.tw {{ animation: tw 3s steps(1) infinite; }}
@keyframes tw {{ 50% {{ opacity: .25; }} }}
{chr(10).join(css)}
@media (prefers-reduced-motion: reduce) {{
  * {{ animation: none !important; }}
}}"""

    desc = ("Pixel-art scene. Title: Hicham Boulahboub, software engineer, agentic AI and platforms. "
            "On the left the family's flat, cut open in an apartment building. The kids play "
            "in the living room with their mum while dad repairs whatever broke: a toy car, the washing machine, "
            "the dishwasher and a phone. In between he cycles to the Claranet office to work at his MacBook Pro, "
            "and back home does a few pull-ups on the bar in the hallway doorway. "
            "In the hallway an old Kindle shows the family's week and a Raspberry Pi blinks on top of a "
            "3D printer that still waits in its box. A pipe carries commits from the office "
            "into a factory built as a CI/CD pipeline: GitLab (code), Docker (build), test, Helm (package), "
            "Argo CD (sync) and Kubernetes (run), watched by Grafana and built with Terraform. Packages leave on a "
            "conveyor belt and customers pick them up.")
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W*2}" height="{H*2}" role="img" aria-labelledby="t-{mode} d-{mode}">
<title id="t-{mode}">Hicham Boulahboub, software engineer</title>
<desc id="d-{mode}">{desc}</desc>
<style>{style}
</style>
{"".join(base)}
{tint}
{"".join(lights)}
{"".join(interior)}
{"".join(people)}
{"".join(items)}
{"".join(family)}
{head}
</svg>
"""


def main():
    OUT.mkdir(exist_ok=True)
    for mode, pal in (("day", DAY), ("night", NIGHT)):
        (OUT / f"scene-{mode}.svg").write_text(scene(pal, mode))
    print("wrote scene-day.svg, scene-night.svg")


if __name__ == "__main__":
    main()
