"""Generates themes + wallpapers for coral-critters. Run: python build.py"""
import json, os, random

D = os.path.dirname(os.path.abspath(__file__))
PAL = dict(o="#FF7A4D", d="#C4502B", k="#111111", n="#2A4F94", N="#14295A", c="#FBEBD0",
           g="#FFC94D", b="#26262B", w="#E8E8EE", r="#E03A2A", m="#6B3E26", l="#8FB4F5")

def grid(w=16, h=18):
    return [["."] * w for _ in range(h)]

def put(g, rows):  # rows: {y: string}; '.' = transparent
    for y, s in rows.items():
        for x, ch in enumerate(s):
            if ch != ".":
                g[y][x] = ch

def pix(g, pts, ch):
    for x, y in pts:
        g[y][x] = ch

def body(closed=False):
    g = grid()
    put(g, {8: "..oooooooooooo..", 9: ".oooooooooooooo.", 10: ".oooooooooooooo.",
            11: ".oooooooooooooo.", 12: ".oooooooooooooo.", 13: ".oooooooooooooo.",
            14: "..dddddddddddd..", 15: "..oo.oo..oo.oo..", 16: "..oo.oo..oo.oo.."})
    if closed:
        pix(g, [(4, 11), (5, 11), (10, 11), (11, 11)], "k")
    else:
        pix(g, [(5, 10), (5, 11), (10, 10), (10, 11)], "k")
    return g

def wizard():
    g = body()
    put(g, {1: ".......nn.......", 2: "......nnn.......", 3: ".....nnnnn......", 4: ".....nnnnn......",
            5: "....nnnnnnn.....", 6: "....ccccccc.....", 7: "...nnnnnnnnnn...", 8: "..nnnnnnnnnnnn.."})
    pix(g, [(15, y) for y in range(9, 14)], "m")
    pix(g, [(14, 7), (13, 8), (14, 8), (15, 8), (14, 9)], "g")
    return g

def phones():
    g = body(True)
    put(g, {7: "...nnnnnnnnnn...", 8: "..nnoooooooonn.."})
    for y in range(10, 14):
        pix(g, [(0, y), (1, y), (14, y), (15, y)], "n")
    pix(g, [(1, 11), (14, 11)], "l")
    pix(g, [(3, 3), (4, 3), (4, 2), (4, 1), (11, 4), (12, 4), (12, 3)], "g")
    return g

def laptop():
    g = body()
    put(g, {12: "...bbbbbbbbbb...", 13: "...bbbwbbbbb....", 14: "...bbbbwbbbb....", 15: "..bbbbbbbbbbbb..",
            16: "..bbbbbbbbbbbb.."})
    return g

def book():
    g = body(True)
    put(g, {6: "..cccccwccccccc.", 7: ".ccccccmccccccc.", 8: ".mmmmmmmmmmmmmm."})
    return g

def rocketcritter():
    g = body()
    pix(g, [(14, 12), (14, 13)], "o")
    put(g, {13: "..............bb", 12: "..............r."})
    return g

def rocket():
    g = grid(8, 11)
    put(g, {0: "...nn...", 1: "..nnnn..", 2: "..wwww..", 3: "..wllw..", 4: "..wwww..", 5: ".nwwwwn.",
            6: ".nwwwwn.", 7: "nn.bb.nn"})
    pix(g, [(3, 8), (4, 8), (3, 9), (4, 9)], "g")
    return g

SPRITES = {"wiz": wizard(), "hp": phones(), "lap": laptop(), "bk": book(), "rc": rocketcritter(), "rk": rocket()}

def sprite_def(name, g):
    out = ['<g id="%s" shape-rendering="crispEdges">' % name]
    for y, row in enumerate(g):
        x = 0
        while x < len(row):  # merge horizontal runs
            ch = row[x]
            if ch == ".":
                x += 1
                continue
            x2 = x
            while x2 < len(row) and row[x2] == ch:
                x2 += 1
            cls = ' class="fl"' if name == "rk" and ch == "g" else ""
            out.append('<rect x="%d" y="%d" width="%d" height="1" fill="%s"%s/>' % (x, y, x2 - x, PAL[ch], cls))
            x = x2
    out.append("</g>")
    return "".join(out)

CSS = ("@keyframes f1{0%,100%{transform:translate(0,0)}50%{transform:translate(0,-2.5px)}}"
       "@keyframes f2{0%,100%{transform:translate(0,0)}50%{transform:translate(2px,-2px)}}"
       "@keyframes f3{0%,100%{transform:rotate(-4deg)}50%{transform:rotate(4deg) translate(0,-1.5px)}}"
       "@keyframes tw{0%,100%{opacity:.2}50%{opacity:1}}"
       "@keyframes fl{0%,100%{opacity:1}50%{opacity:.35}}"
       ".a{transform-box:fill-box;transform-origin:center;animation-timing-function:ease-in-out;animation-iteration-count:infinite}"
       ".s{animation:tw 3s ease-in-out infinite}.fl{animation:fl .5s steps(2) infinite}"
       "@media (prefers-reduced-motion:reduce){.a,.s,.fl{animation:none}}")

NAMES = list(SPRITES)
# (x, y, scale, sprite) -- edges only; centre column (x 480-1120) kept clear
HOME = [(130, 60, 6, "wiz"), (430, 90, 5, "rk"), (1040, 80, 5, "lap"), (1340, 60, 6, "bk"),
        (280, 250, 5, "rc"), (1200, 230, 5, "hp"), (1390, 270, 5, "rk"),
        (130, 420, 6, "lap"), (1400, 430, 6, "rc"),
        (380, 345, 6, "wiz"), (1110, 345, 6, "hp"),
        (380, 580, 5, "hp"), (1150, 580, 5, "wiz"), (700, 620, 5, "lap")]
CHAT_FAR = [(40, 80, 14, "wiz"), (1330, 40, 14, "hp"), (20, 560, 14, "rc"), (1350, 520, 14, "bk")]
CHAT_NEAR = [(250, 300, 6, "lap"), (1230, 250, 6, "wiz"), (230, 760, 6, "hp"), (1270, 780, 6, "rc"),
             (100, 340, 5, "bk"), (1450, 380, 5, "rk")]

def inst(items, seed):
    rnd = random.Random(seed)
    out = []
    for i, (x, y, s, n) in enumerate(items):
        anim = rnd.choice(["f1", "f2", "f3"])
        out.append('<g transform="translate(%d %d) scale(%d)"><g class="a" style="animation-name:%s;animation-duration:%.1fs;animation-delay:-%.1fs"><use href="#%s"/></g></g>'
                   % (x, y, s, anim, rnd.uniform(3.5, 7), rnd.uniform(0, 6), n))
    return "".join(out)

def stars(seed, n, color):
    rnd = random.Random(seed)
    return "".join('<rect class="s" x="%d" y="%d" width="%d" height="%d" fill="%s" style="animation-delay:-%.1fs"/>'
                   % (rnd.randrange(1600), rnd.randrange(900), 4, 4, color, rnd.uniform(0, 3)) for _ in range(n))

def backdrop(mode, op):
    if mode == "dark":
        return '<g opacity="%s">%s</g>' % (op, stars(7, 60, "#FBEBD0"))
    return ('<defs><pattern id="gp" width="40" height="40" patternUnits="userSpaceOnUse"><path d="M40 0H0V40" fill="none" stroke="#D9511F" stroke-width="1"/></pattern></defs>'
            '<rect width="1600" height="900" fill="url(#gp)" opacity="%s"/>' % op)

def svg(body_):
    defs = "".join(sprite_def(n, g) for n, g in SPRITES.items())
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 900" preserveAspectRatio="xMidYMid slice">'
            '<style>%s</style><defs>%s<filter id="b1" x="-20%%" y="-20%%" width="140%%" height="140%%"><feGaussianBlur stdDeviation="3"/></filter>'
            '<filter id="b2" x="-20%%" y="-20%%" width="140%%" height="140%%"><feGaussianBlur stdDeviation="9"/></filter></defs>%s</svg>'
            % (CSS, defs, body_))


FONT = {
 "A":["01110","10001","10001","11111","10001","10001","10001"],
 "B":["11110","10001","10001","11110","10001","10001","11110"],
 "C":["01110","10001","10000","10000","10000","10001","01110"],
 "D":["11110","10001","10001","10001","10001","10001","11110"],
 "E":["11111","10000","10000","11110","10000","10000","11111"],
 "G":["01110","10001","10000","10111","10001","10001","01111"],
 "H":["10001","10001","10001","11111","10001","10001","10001"],
 "I":["01110","00100","00100","00100","00100","00100","01110"],
 "L":["10000","10000","10000","10000","10000","10000","11111"],
 "M":["10001","11011","10101","10101","10001","10001","10001"],
 "N":["10001","11001","10101","10011","10001","10001","10001"],
 "O":["01110","10001","10001","10001","10001","10001","01110"],
 "R":["11110","10001","10001","11110","10100","10010","10001"],
 "T":["11111","00100","00100","00100","00100","00100","00100"],
 "U":["10001","10001","10001","10001","10001","10001","01110"],
 "W":["10001","10001","10001","10101","10101","11011","10001"],
 "Y":["10001","10001","01010","00100","00100","00100","00100"],
 "?":["01110","10001","00001","00110","00100","00000","00100"],
 ",":["00000","00000","00000","00000","00110","00100","01000"],
 " ":["00000"]*7,
}
def ptext(txt, cx, y, sc, col, shadow):
    w = len(txt) * 6 * sc - sc
    x0 = cx - w // 2
    out = []
    for dx, dy, c in ((sc, sc, shadow), (0, 0, col)):
        out.append('<g fill="%s" shape-rendering="crispEdges">' % c)
        for i, ch in enumerate(txt):
            for r, row in enumerate(FONT[ch]):
                for q, v in enumerate(row):
                    if v == "1":
                        out.append('<rect x="%d" y="%d" width="%d" height="%d"/>' % (x0 + i * 6 * sc + q * sc + dx, y + r * sc + dy, sc, sc))
        out.append("</g>")
    return "".join(out)

def welcome(mode):
    a, b, sh = ("#FFC94D", "#FBEBD0", "#C4502B") if mode == "dark" else ("#C2410C", "#14295A", "#FBEBD0")
    return ptext("YO CEO, WELCOME", 800, 175, 8, a, sh) + ptext("WHAT ARE WE BUILDING TODAY?", 800, 255, 4, b, sh)

def write(name, s):
    with open(os.path.join(D, "assets", name), "w") as f:
        f.write(s)

os.makedirs(os.path.join(D, "assets"), exist_ok=True)
for mode in ("dark", "light"):
    write("home-%s.svg" % mode, svg(backdrop(mode, 0.9 if mode == "dark" else 0.10) + inst(HOME, 1)))
    write("chat-%s.svg" % mode, svg(
        backdrop(mode, 0.25 if mode == "dark" else 0.05)
        + '<g filter="url(#b2)" opacity=".45">%s</g>' % inst(CHAT_FAR, 2)
        + '<g filter="url(#b1)" opacity=".55">%s</g>' % inst(CHAT_NEAR, 3)))

def wp(mode):
    return {"home": {"src": "assets/home-%s.svg" % mode, "rendering": "pixelated"},
            "chat": {"src": "assets/chat-%s.svg" % mode, "opacity": 0.8}}

THEMES = {
 "coral-night": dict(label="Coral Critters", mode="dark", wp="dark",
    seeds=dict(background="#12141C", foreground="#FBEBD0", primary="#FF7A4D", primaryForeground="#1B1B1F", codeForeground="#FFC94D",
               card="#1E2B4F", sidebar="#0E1017", link="#7FA6F0", success="#7ED9A0", warning="#FFC94D", error="#FF6B6B"),
    syntax=dict(comment="#8A93A8", keyword="#FF7A4D", string="#FFC94D", function="#7FA6F0", number="#FFC94D", className="#FBEBD0")),
 "coral-paper": dict(label="Coral Critters", mode="light", wp="light",
    seeds=dict(background="#FFF6E6", foreground="#1B1B1F", primary="#C2410C", primaryForeground="#FFFFFF", codeForeground="#2A4F94",
               card="#FBEBD0", sidebar="#F6E4C4", link="#2A4F94", success="#1E7A47", warning="#8A5A00", error="#B3261E"),
    syntax=dict(comment="#6B6458", keyword="#C2410C", string="#8A5A00", function="#2A4F94", number="#8A5A00")),
 "coral-dusk": dict(label="Coral Dusk", mode="dark", wp="dark",
    seeds=dict(background="#1A1026", foreground="#FFE8D6", primary="#FF8A5B", primaryForeground="#1A1026", codeForeground="#FFC94D",
               card="#2A1A3D", sidebar="#140B1E", link="#C9A7FF", success="#7ED9A0", warning="#FFC94D", error="#FF7A8A"),
    syntax=dict(comment="#9A8AB0", keyword="#FF8A5B", string="#FFC94D", function="#C9A7FF", number="#FFC94D")),
 "coral-contrast": dict(label="Coral Contrast", mode="dark", wp="dark",
    seeds=dict(background="#000000", foreground="#FFFFFF", primary="#FF9A70", primaryForeground="#000000", codeForeground="#FFD866",
               card="#0D0D12", sidebar="#000000", link="#8FB8FF", success="#6FF0A0", warning="#FFD866", error="#FF8A8A"),
    syntax=dict(comment="#B0B0C0", keyword="#FF9A70", string="#FFD866", function="#8FB8FF", number="#FFD866")),
}

def lum(h):
    c = [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    c = [x / 12.92 if x <= .03928 else ((x + .055) / 1.055) ** 2.4 for x in c]
    return .2126 * c[0] + .7152 * c[1] + .0722 * c[2]

def cr(a, b):
    la, lb = sorted((lum(a), lum(b)), reverse=True)
    return (la + .05) / (lb + .05)

fails = 0
for tid, t in THEMES.items():
    s = t["seeds"]
    checks = [("fg/bg", s["foreground"], s["background"], 4.5), ("fg/card", s["foreground"], s["card"], 4.5),
              ("pf/primary", s["primaryForeground"], s["primary"], 4.5)]
    for k in ("codeForeground", "link", "success", "warning", "error"):
        for bgk in ("background", "card"):
            checks.append((k + "/" + bgk, s[k], s[bgk], 3))
    for bgk in ("background", "card"):
        checks.append(("comment/" + bgk, t["syntax"]["comment"], s[bgk], 3))
    for n, a, b, need in checks:
        r = cr(a, b)
        if r < need:
            fails += 1
            print("FAIL", tid, n, round(r, 2), "<", need)
    with open(os.path.join(D, "themes", tid + ".json"), "w") as f:
        json.dump(dict(id=tid, label=t["label"], mode=t["mode"], seeds=s, syntax=t["syntax"], wallpapers=wp(t["wp"])), f, indent=1)
print("contrast fails:", fails)
for n in os.listdir(os.path.join(D, "assets")):
    print(n, os.path.getsize(os.path.join(D, "assets", n)))



