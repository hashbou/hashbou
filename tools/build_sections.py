#!/usr/bin/env python3
"""Generate the page elements below the banner, in the banner's pixel style.

  assets/h-<section>-<mode>.svg   section headings (icon, pixel lettering, factory rail)
  assets/pipeline-<mode>.svg      the six pipeline stations with what leaves each one
  assets/life-<mode>.svg          animated tiles: family, tinkering at home, sport
  assets/footer-<mode>.svg        the family walking across a strip of pavement
  assets/logo-<name>.svg          pixel logos on a light plate, for the tables

Reuses font, sprites and logos from build_scene.py.

    python3 tools/build_sections.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_scene as bs  # noqa: E402

OUT = bs.OUT
MODES = {
    "day": dict(ink="#1E2A3A", muted="#526A78", rail="#9AA3AE", rivet="#C9CED6", machine="#9AA3AE",
                machine2="#6E7781", plate="#FFFFFF", belt="#3C3C3C", roller="#7A7A7A", sky="#C3E7F5",
                ground="#CFC9BD", grass="#5E9E57", water="#4FB3E0", water2="#8FD6F2", arrow="#B7AFA2"),
    "night": dict(ink="#EAF2FF", muted="#9FB0C4", rail="#4A5563", rivet="#6B7686", machine="#4A5563",
                  machine2="#323A45", plate="#F3F4F6", belt="#2A2A2A", roller="#5A5A5A", sky="#1B305E",
                  ground="#4B4B57", grass="#1F4B2B", water="#1E4E6E", water2="#2F6E92", arrow="#6B7686"),
}
ROOM = ("room", "room2", "floorw", "floorw2", "wood", "wood2", "cabinet2", "carton", "carton2")
for _mode, _pal in (("day", bs.DAY), ("night", bs.NIGHT)):
    MODES[_mode].update({k: _pal[k] for k in ROOM})

BASE_CSS = """
rect, path { shape-rendering: crispEdges; }
.fa { animation: fa .6s steps(1) infinite; }
.fb { animation: fb .6s steps(1) infinite; }
@keyframes fa { 0% { opacity: 1; } 50% { opacity: 0; } }
@keyframes fb { 0% { opacity: 0; } 50% { opacity: 1; } }
.slide { animation: slide .8s steps(8) infinite; }
@keyframes slide { to { transform: translateX(-8px); } }
@media (prefers-reduced-motion: reduce) { * { animation: none !important; } }
"""


def svg(w, h, body, title, css=BASE_CSS, scale=2):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w*scale}" height="{h*scale}" '
            f'role="img" aria-label="{title}"><title>{title}</title><style>{css}</style>{body}</svg>\n')


def scaled(content, x, y, k=2):
    return f'<g transform="translate({x} {y}) scale({k})">{content}</g>'


# ------------------------------------------------------------------ section icons (14 x 14)
ICONS = {
    "work": ([".........a....", ".........a....", "..nnnnnnnnnn..", "..nwwnwwnwwn..", "..nnnnnnnnnn..",
              "..nwwnwwnwwn..", "..nnnnnnnnnn..", "..nwwnwwnwwn..", "..nnnnnnnnnn..", "..nwwnggnwwn..",
              "..nwwnggnwwn..", "..nnnnggnnnn..", "gggggggggggggg", ".............."],
             dict(a="#FF3B30", n="#36516C", w="#86BAD9", g="#5E9E57")),
    "pipeline": (["..............", "..............", "...bbbbbb.....", "...bttbbb.....", "...bbtbbb.....",
                  "...BBBBBB.....", "kkkkkkkkkkkkkk", "kkkkkkkkkkkkkk", ".r..r..r..r..r", "..............",
                  "..............", "..............", "..............", ".............."],
                 dict(b="#C8945C", B="#A8743F", t="#E8C994", k="#3C3C3C", r="#7A7A7A")),
    "tooling": (["..............", "..mm..........", ".m..m.........", ".m..mm........", "..mm.mm.......",
                 ".....mm.......", "......mm..ooo.", ".......mmo.o.o", "........ooooo.", ".......o.ooo.o",
                 "........ooooo.", ".........o.o.o", "..........ooo.", ".............."],
                dict(m="#8A8F98", o="#F4A261")),
    "built": (["..............", "..hhhhh.......", "..hhhhhh......", "..hhhhh.......", "....ww........",
               "....ww........", "....ww........", "....ww...bbbbb", "....ww...bnnnb", "....ww...bnnnb",
               "....ww...bbbbb", "....ww........", "..............", ".............."],
              dict(h="#6E7781", w="#9C6B3F", b="#C8945C", n="#E8C994")),
    "life": (["..............", "..rr....rr....", ".rRRr..rRRr...", "rRRRRrrRRRRr..", "rRRRRRRRRRRr..",
              "rRRRRRRRRRRr..", ".rRRRRRRRRr...", "..rRRRRRRr....", "...rRRRRr.....", "....rRRr......",
              ".....rr.......", "..............", "..............", ".............."],
             dict(r="#C0392B", R="#E74C3C")),
    "how": (["..............", ".....yyyy.....", "....yYYYYy....", "...yYYYYYYy...", "...yYYYYYYy...",
             "...yYYYYYYy...", "....yYYYYy....", ".....yyyy.....", ".....mmmm.....", ".....MMMM.....",
             ".....mmmm.....", "......MM......", "..............", ".............."],
            dict(y="#E0A800", Y="#FFD34E", m="#8A8F98", M="#B8BDC4")),
}


def header(slug, label, p):
    w, h = 420, 18
    body = bs.sprite(*ICONS[slug], 0, 2)
    tx = 20
    body += bs.text(label, tx, 4, p["ink"], 2)
    x0 = tx + bs.text_width(label, 2) + 8
    body += bs.rect(x0, 12, w - x0, 2, p["rail"])
    body += "".join(bs.rect(x, 12, 1, 1, p["rivet"]) for x in range(x0 + 3, w, 10))
    return svg(w, h, body, label.title())


# ------------------------------------------------------------------ pipeline diagram
STAGES = [("CODE", "GITLAB", "gitlab", "code"), ("BUILD", "DOCKER", "docker", "image"),
          ("TEST", "TESTS", "test", "tested"), ("PACK", "HELM", "helm", "chart"),
          ("SYNC", "ARGO CD", "argo", "release"), ("RUN", "KUBERNETES", "k8s", None)]
ARTIFACTS = {
    "code": (["wwwww.", "wbbbww", "wwwwww", "wggggw", "wwwwww", "wpppww", "wwwwww"],
             dict(w="#FFFFFF", b="#79C0FF", g="#7EE787", p="#D2A8FF")),
    "image": (["bbbbbbbb", "bLbLbLbb", "bLbLbLbb", "bbbbbbbb", "BBBBBBBB"], dict(b="#2496ED", L="#9FD8FF", B="#1B6FB0")),
    "tested": (["bbbbbggg", "bLbLbgGg", "bLbLbggg", "bbbbbbbb", "BBBBBBBB"],
               dict(b="#2496ED", L="#9FD8FF", B="#1B6FB0", g="#2EA043", G="#FFFFFF")),
    "chart": (["nnnnnnnn", "nnnwnwnn", "nnnnwnnn", "nnnwnwnn", "NNNNNNNN"], dict(n="#0F1689", w="#FFFFFF", N="#090E5C")),
    "release": (["nnnntnnnn", "nnnntnnnn", "nnlllnnnn", "nnlllnnnn", "nnnnnnnnn", "NNNNNNNNN"],
                dict(n="#C8945C", N="#A8743F", t="#E8C994", l="#326CE5")),
}


def pipeline(p):
    w, h, col = 420, 104, 70
    body = []
    for i, (stage, tool, lg, art) in enumerate(STAGES):
        c = col // 2 + i * col
        body.append(bs.rect(c - 17, 4, 34, 30, p["machine"]) + bs.rect(c - 17, 33, 34, 1, p["machine2"])
                    + bs.rect(c - 14, 7, 28, 24, p["plate"]))
        rows, colors = bs.LOGOS[lg]
        body.append(scaled(bs.sprite(rows, colors), c - len(rows[0]), 19 - len(rows), 2))
        body.append(bs.text(stage, c - bs.text_width(stage, 2) // 2, 40, p["ink"], 2))
        body.append(bs.text_c(tool, c, 54, p["muted"]))
        if i < len(STAGES) - 1:
            body.append(scaled(bs.sprite(["#..", "##.", "###", "##.", "#.."], {"#": p["arrow"]}), c + 22, 14, 2))
        if art:
            rows, colors = ARTIFACTS[art]
            body.append(scaled(bs.sprite(rows, colors), c - len(rows[0]), 90 - 2 * len(rows), 2))
        else:   # RUN: a customer walks off with the package
            person = bs.sprite(bs.PERSON_TOP + bs.PERSON_LEGS[0], dict(bs.SKIN, f="#151515", r="#2B2118", x="#2A9D8F", p="#264653"))
            box = bs.sprite(ARTIFACTS["release"][0], ARTIFACTS["release"][1])
            body.append(scaled(person, c - 10, 66, 2) + scaled(box, c - 1, 80, 1.4))
    body.append(bs.rect(0, 91, w, 2, p["belt"]))
    body.append("".join(bs.rect(x, 93, 2, 1, p["roller"]) for x in range(3, w, 7)))
    body.append(f'<g class="slide">{"".join(bs.rect(x, 91, 2, 1, p["roller"]) for x in range(0, w + 8, 8))}</g>')
    title = "Pipeline: code in GitLab, build with Docker, test, package with Helm, sync with Argo CD, run on Kubernetes"
    return svg(w, h, "".join(body), title)


# ------------------------------------------------------------------ life tiles
def room(p, w):
    """Inside the flat, at half scale: a wall and the wooden floor (top row 25)."""
    return (bs.rect(0, 0, w, 25, p["room"]) + bs.rect(0, 24, w, 1, p["room2"]) + bs.rect(0, 25, w, 5, p["floorw"])
            + "".join(bs.rect(x, 25, 1, 5, p["floorw2"]) for x in range(4, w, 9)))


def dad(pose, dur):
    return bs.frames(bs.sprite(pose[0], bs.DAD_C), bs.sprite(pose[1], bs.DAD_C), "f", dur)


def tinkering(p, w):
    """The work table: the washing machine spins again, a toy car and a phone on the
    table, the 3D printer still in its box."""
    c = [room(p, w)]
    c.append(bs.rect(30, 3, 19, 7, p["cabinet2"]) + bs.rect(32, 4, 1, 3, "#2F6FA7") + bs.rect(32, 7, 1, 2, "#9AA3AE")
             + bs.rect(35, 4, 1, 4, "#D1495B") + bs.rect(37, 4, 1, 4, "#D1495B") + bs.rect(40, 4, 4, 1, "#6E7781")
             + bs.rect(41, 5, 1, 4, p["wood"]) + bs.rect(45, 4, 2, 2, "#F4A261") + bs.rect(46, 6, 1, 3, "#6E7781"))
    c.append(bs.sprite(*bs.WASHER, 3, 13) + bs.frames(bs.laundry(1, 3, 13), bs.laundry(2, 3, 13), "f", 0.3)
             + bs.rect(12, 14, 1, 1, "#2EA043"))
    c.append(bs.rect(29, 17, 17, 1, p["wood"]) + bs.rect(29, 18, 17, 1, p["wood2"])
             + bs.rect(30, 19, 1, 6, p["wood2"]) + bs.rect(44, 19, 1, 6, p["wood2"])
             + bs.rect(33, 21, 6, 4, "#D1495B") + bs.rect(35, 20, 2, 1, "#6E7781"))
    c.append(bs.sprite(*bs.PHONE, 31, 13) + bs.sprite(*bs.CAR, 37, 14)
             + '<rect class="spark" x="30" y="15" width="1" height="1" fill="#FFA657"/>')
    c.append(dad(bs.DAD_BENCH, 0.5).join(['<g transform="translate(20 9)">', "</g>"]))
    c.append(bs.rect(52, 17, 13, 8, p["carton"]) + bs.rect(52, 17, 13, 1, p["carton2"]) + bs.text("P2S", 53, 19, "#6B4A2B"))
    return "".join(c)


SPORTS = ("PULL-UPS", "CYCLING", "RUNNING", "SWIMMING")


def sport(p, x0, w):
    """One tile, four sports in turn, three seconds each."""
    road = lambda: f'<g class="slide">{"".join(bs.rect(x, 55, 4, 1, "#FFFFFF") for x in range(x0, x0 + w + 8, 8))}</g>'
    cx = x0 + w // 2
    scenes = [
        bs.rect(cx - 18, 8, 3, 42, "#8A8F98") + bs.rect(cx + 15, 8, 3, 42, "#8A8F98") + bs.rect(cx - 18, 8, 36, 2, "#B8BDC4")
        + scaled(dad(bs.DAD_PULL, 1.4), cx - 8, 2, 2),
        scaled(bs.frames(bs.dad_cycle(0), bs.dad_cycle(1), "f", 0.4), cx - 15, 16, 2) + road(),
        scaled(dad(bs.DAD_RUN, 0.36), cx - 8, 18, 2) + road(),
        bs.rect(x0, 34, w, 26, p["water"])
        + f'<g class="slide">{"".join(bs.rect(x, 38, 3, 1, p["water2"]) + bs.rect(x + 4, 50, 3, 1, p["water2"]) for x in range(x0, x0 + w + 8, 8))}</g>'
        + scaled(dad(bs.DAD_SWIM, 0.8), cx - 10, 30, 2),
    ]
    out = [bs.rect(x0, 0, w, 60, p["sky"]), bs.rect(x0, 50, w, 10, p["ground"]), bs.rect(x0, 50, w, 1, p["grass"])]
    out += [f'<g class="sp sp{k}"{"" if k == 0 else bs.HIDE}>{s}</g>' for k, s in enumerate(scenes)]
    return "".join(out)


def life(p):
    w, h, tw, gap = 420, 78, 136, 6
    tiles = []
    for i, label in enumerate(["FAMILY", "TINKERING", "SPORT"]):
        x0 = i * (tw + gap)
        if label == "FAMILY":
            t = [bs.rect(x0, 0, tw, 60, p["sky"]), bs.rect(x0, 50, tw, 10, p["ground"]), bs.rect(x0, 50, tw, 1, p["grass"])]
            group = (f'<g transform="translate(0 8)">{bs.frames(bs.sprite(bs.SON_WALK[0], bs.SON_C), bs.sprite(bs.SON_WALK[1], bs.SON_C), "f", 0.5)}</g>'
                     f'<g transform="translate(6 5)">{bs.frames(bs.sprite(bs.GIRL_WALK[0], bs.GIRL_C), bs.sprite(bs.GIRL_WALK[1], bs.GIRL_C))}</g>'
                     f'<g transform="translate(15 1)">{bs.frames(bs.sprite(bs.WIFE_WALK[0], bs.WIFE_C), bs.sprite(bs.WIFE_WALK[1], bs.WIFE_C))}</g>'
                     f'<g transform="translate(21 0)">{bs.frames(bs.sprite(bs.DAD_WALK[0], bs.DAD_C), bs.sprite(bs.DAD_WALK[1], bs.DAD_C))}</g>')
            t.append(scaled(group, x0 + tw // 2 - 29, 18, 2))
            t.append(f'<g class="slide">{"".join(bs.rect(x, 54, 1, 6, "#B2AB9E") for x in range(x0, x0 + tw + 8, 8))}</g>')
        elif label == "TINKERING":
            t = [scaled(tinkering(p, tw // 2 + 1), x0, 0, 2)]
        else:
            t = [sport(p, x0, tw)]
        tiles.append(f'<svg x="{x0}" y="0" width="{tw}" height="60" viewBox="{x0} 0 {tw} 60" overflow="hidden">{"".join(t)}</svg>')
        tiles.append(bs.text(label, x0 + (tw - bs.text_width(label, 2)) // 2, 66, p["ink"], 2))
    n = len(SPORTS)
    css = BASE_CSS + ".spark { animation: spark .5s steps(1) infinite; }\n@keyframes spark { 50% { opacity: 0; } }\n"
    css += f".sp {{ animation: sp {3 * n}s steps(1) infinite; }}\n"
    css += f"@keyframes sp {{ 0% {{ opacity: 1; }} {100 / n:.3f}%, 100% {{ opacity: 0; }} }}\n"
    css += "".join(f".sp{k} {{ animation-delay: -{3 * (n - k) % (3 * n)}s; }}\n" for k in range(n))
    return svg(w, h, "".join(tiles), "Outside work: family first, tinkering at home (repair first, buy used second, "
               "buy new last) and sport for fun: pull-ups, cycling, running and swimming", css)


# ------------------------------------------------------------------ footer
def footer(p):
    w, h = 420, 30
    walk = (f'<g transform="translate(0 8)">{bs.frames(bs.sprite(bs.SON_WALK[0], bs.SON_C), bs.sprite(bs.SON_WALK[1], bs.SON_C), "f", 0.5)}</g>'
            f'<g transform="translate(6 5)">{bs.frames(bs.sprite(bs.GIRL_WALK[0], bs.GIRL_C), bs.sprite(bs.GIRL_WALK[1], bs.GIRL_C))}</g>'
            f'<g transform="translate(15 1)">{bs.frames(bs.sprite(bs.WIFE_WALK[0], bs.WIFE_C), bs.sprite(bs.WIFE_WALK[1], bs.WIFE_C))}</g>'
            f'<g transform="translate(21 0)">{bs.frames(bs.sprite(bs.DAD_WALK[0], bs.DAD_C), bs.sprite(bs.DAD_WALK[1], bs.DAD_C))}</g>')
    css = BASE_CSS + f"""
.walkers {{ animation: walkers 40s steps(470) -18s infinite; }}
@keyframes walkers {{ from {{ transform: translate(-40px, 6px); }} to {{ transform: translate({w+10}px, 6px); }} }}
"""
    body = (bs.rect(0, 22, w, 8, p["ground"]) + bs.rect(0, 22, w, 1, p["grass"])
            + "".join(bs.rect(x, 23, 1, 7, "#B2AB9E" if p is MODES["day"] else "#3C3C47") for x in range(6, w, 16))
            + f'<g class="walkers" transform="translate(190 6)">{walk}</g>')
    return svg(w, h, body, "The family walking by", css)


# ------------------------------------------------------------------ logo icons for the tables
EXTRA_LOGOS = {
    "ai": (["..a..a..", "..aaaa..", ".gggggg.", ".gwggwg.", ".gggggg.", ".gmmmmg.", "..gggg..", ".g....g."],
           dict(a="#8A8F98", g="#5B6BFF", w="#FFFFFF", m="#2B2B2B")),
    "shield": ([".gggggg.", "gGGGGGGg", "gGGwGGGg", "gGwwwGGg", "gGGwGGGg", ".gGGGGg.", "..gGGg..", "...gg..."],
               dict(g="#1F6FEB", G="#58A6FF", w="#FFFFFF")),
    "terminal": (["kkkkkkkk", "kwkkkkkk", "kkwkkkkk", "kwkkkkkk", "kkkkwwwk", "kkkkkkkk"],
                 dict(k="#24292F", w="#7EE787")),
}


def logo_icon(name):
    rows, colors = bs.LOGOS.get(name) or EXTRA_LOGOS[name]
    s = 14
    body = bs.rect(0, 0, s, s, "#FFFFFF") + bs.rect(0, 0, s, 1, "#D0D7DE") + bs.rect(0, s - 1, s, 1, "#D0D7DE") \
        + bs.rect(0, 0, 1, s, "#D0D7DE") + bs.rect(s - 1, 0, 1, s, "#D0D7DE")
    body += bs.sprite(rows, colors, (s - len(rows[0])) // 2, (s - len(rows)) // 2)
    return svg(s, s, body, name, css="rect, path { shape-rendering: crispEdges; }", scale=2)


def main():
    sections = {"work": "AT WORK", "pipeline": "THE PIPELINE", "tooling": "AROUND THE PIPELINE",
                "built": "RECENTLY BUILT", "life": "OUTSIDE WORK", "how": "HOW I WORK"}
    for mode, p in MODES.items():
        for slug, label in sections.items():
            (OUT / f"h-{slug}-{mode}.svg").write_text(header(slug, label, p))
        (OUT / f"pipeline-{mode}.svg").write_text(pipeline(p))
        (OUT / f"life-{mode}.svg").write_text(life(p))
        (OUT / f"footer-{mode}.svg").write_text(footer(p))
    for name in list(bs.LOGOS) + list(EXTRA_LOGOS):
        (OUT / f"logo-{name}.svg").write_text(logo_icon(name))
    print("wrote", len(list(OUT.glob("*.svg"))), "svg files")


if __name__ == "__main__":
    main()
