"""Draws the hero, buttons and project panels into assets/.

    pip install uharfbuzz numpy pillow scipy
    python scripts/art.py            # everything
    python scripts/art.py hero       # just one piece

It also writes README.md (both languages), README.en.md and README.ta.md.

These only change when you edit this file, so nothing runs it on a schedule.
"""
import math
import sys

import numpy as np
from PIL import Image, ImageDraw
from scipy.optimize import linear_sum_assignment

from dots import CLOCK, MODES, ROOT, THEMES, bi, n, save, shape, svg, swap_css, text


# ---------------------------------------------------------------- halftone

def raster(glyphs, w, h, k=4):
    """Fill glyph outlines into a coverage map, k samples per unit."""
    img = Image.new("L", (int(w * k), int(h * k)), 0)
    draw = ImageDraw.Draw(img)
    area = lambda c: sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(c, c[1:] + c[:1]))
    for contours in glyphs:
        contours = [c for c in contours if len(c) > 2]
        if not contours:
            continue
        outer = max(contours, key=lambda c: abs(area(c)))
        sign = area(outer) > 0
        # Largest first, so a hole lands on its letter and the "a" lands inside the "@".
        for c in sorted(contours, key=lambda c: -abs(area(c))):
            draw.polygon([(x * k, y * k) for x, y in c], fill=255 if (area(c) > 0) == sign else 0)
    return np.asarray(img, dtype=float) / 255


def halftone(cover, w, h, pitch, k=4, cut=.42):
    """Sample a coverage map on a staggered grid. Returns (x, y, is_edge)."""
    dy, rad = pitch * math.sqrt(3) / 2, pitch * .5
    keep = {}
    for r in range(int(h / dy)):
        for c in range(int(w / pitch)):
            x, y = (c + .5 + .5 * (r % 2)) * pitch, (r + .5) * dy
            box = cover[int(max(0, (y - rad) * k)):int((y + rad) * k),
                        int(max(0, (x - rad) * k)):int((x + rad) * k)]
            if box.size and box.mean() > cut:
                keep[r, c] = (x, y)
    out = []
    for (r, c), (x, y) in keep.items():
        o = r % 2
        near = [(r, c - 1), (r, c + 1), (r - 1, c - 1 + o), (r - 1, c + o),
                (r + 1, c - 1 + o), (r + 1, c + o)]
        out.append((x, y, any(p not in keep for p in near)))
    return out


def pair(a, b):
    """Match two dot sets one to one with the least total travel."""
    size = max(len(a), len(b))
    grow = lambda s: s + [s[int(i * len(s) / (size - len(s)))] for i in range(size - len(s))]
    a, b = grow(list(a)), grow(list(b))
    A, B = np.array([p[:2] for p in a]), np.array([p[:2] for p in b])
    rows, cols = linear_sum_assignment(((A[:, None] - B[None]) ** 2).sum(-1))
    return [(a[i], b[j]) for i, j in zip(rows, cols)]


# -------------------------------------------------------------------- hero

def morph(theme, mode, en, ta, w, h, pitch, crop=None, title=""):
    """Lettering in dots. en and ta are (text, font, size, x, baseline).

    With both languages the dots travel from one word to the other. With one,
    they stay put and a wave of colour passes through.
    """
    t = THEMES[theme]
    word = lambda v: halftone(raster(shape(v[0], v[1], v[2], v[3], v[4])[2], w, h), w, h, pitch)
    pairs = pair(word(en), word(ta)) if mode == "both" else [(d, d) for d in word(ta if mode == "ta" else en)]
    groups = {}
    for (ax, ay, ae), (bx, by, be) in pairs:
        cls = "ef"[not ae] + "ef"[not be]
        end = f";--b:translate({n(bx)}px,{n(by)}px)" if mode == "both" else ""
        groups.setdefault((int(ax / 40), cls), []).append(f'<circle r="{n(pitch * .43)}" style="--a:translate({n(ax)}px,{n(ay)}px){end}"/>')
    wave = .022 if mode == "both" else .07
    body = "".join(f'<g class="{cls}" style="--t:{col * wave * 1280 / w:.2f}s">{"".join(c)}</g>'
                   for (col, cls), c in sorted(groups.items()))
    css = "circle{transform:var(--a)}"
    if mode == "both":
        css += (f"circle{{animation:m {CLOCK}s ease-in-out var(--t) infinite}}"
                "@keyframes m{0%,42%{transform:var(--a)}51%,89%{transform:var(--b)}98%,to{transform:var(--a)}}")
    marks = "0%,42%{%s}51%,89%{%s}98%,to{%s}" if mode == "both" else "0%,30%{%s}38%,42%{%s}52%,to{%s}"
    for cls in sorted({c for _, c in groups}):
        ca, cb = t["edge" if cls[0] == "e" else "fill"], t["hot_edge" if cls[1] == "e" else "hot_fill"]
        css += (f".{cls}{{fill:{ca};animation:{cls} {CLOCK}s ease-in-out var(--t) infinite}}"
                f"@keyframes {cls}{{" + marks.replace("{%s}", "{{fill:{}}}").format(ca, cb, ca) + "}")
    top, high = crop or (0, h)
    return svg(w, high, f'<g transform="translate(0 {n(-top)})">{body}</g>' if top else body, css, title)


def hero(theme, mode):
    def fit(s, font, width, base):
        return s, font, 100 * width / shape(s, font, 100)[1], (1280 - width) / 2, base
    return morph(theme, mode, fit("Manosakthi", "poster", 1240, 262), fit("மனோசக்தி", "tamil-poster", 1130, 250),
                 1280, 330, 9.4, (70, 236), "Manosakthi Thiyagarajan")


def heading(en, ta):
    def draw(theme, mode):
        return morph(theme, mode, (en, "poster", 64, 2, 62), (ta, "tamil-poster", 55, 2, 59), 840, 88, 4, title=en if mode != "ta" else ta)
    return draw


def email(theme, mode):
    line = ("manot6114@gmail.com", "poster", 78, 4, 70)
    return morph(theme, "en", line, line, 840, 100, 4.4, title="manot6114@gmail.com")


def intro(theme, mode):
    t = THEMES[theme]
    body = bi(t, mode, ["I build AI that reads medical scans,", "catches fake faces and talks back in Tamil."],
              ["மருத்துவப் படங்களைப் படிக்கும், போலி முகங்களைக்", "கண்டுபிடிக்கும், தமிழில் பேசும் AI உருவாக்குகிறேன்."],
              4, 40, 34, t["ink"], "display", 1.32, 826)
    body += bi(t, mode, ["AI engineer from Pollachi and founder of Junglans Solutions.", "Open to AI and ML roles."],
               ["பொள்ளாச்சியைச் சேர்ந்த AI பொறியாளர், Junglans Solutions நிறுவனர்.", "AI மற்றும் ML வேலைகளுக்குத் தயாராக இருக்கிறேன்."],
               4, 130, 20, t["muted"], "body", 1.5, 826)
    return svg(840, 178, body, swap_css(t) if mode == "both" else "", "About Manosakthi")


# ----------------------------------------------------------------- buttons

ICONS = {
    "portfolio": '<circle cx="10" cy="10" r="7.5"/><path d="M2.5 10h15M10 2.5c5 4.600 5 10.400 0 15M10 2.500c-5 4.600-5 10.400 0 15"/>',
    "resume": '<path d="M5 2.500h6.500L15.500 6.500v11H5zM8 10h4.500M8 13.500h4.500"/>',
    "linkedin": '<rect x="2.500" y="2.500" width="15" height="15" rx="3"/><path d="M6.500 9v5M6.500 6.200v.1M10 14V9M10 11.200c0-3 4-3 4 0V14"/>',
    "email": '<rect x="2" y="4" width="16" height="12" rx="2"/><path d="M2.500 5.500 10 11l7.500-5.500"/>',
    "leetcode": '<path d="m7 5-5 5 5 5M13 5l5 5-5 5"/>',
}


def button(key, en, ta, primary=False):
    def draw(theme, mode):
        t = THEMES[theme]
        wide = {"en": shape(en, "display", 17)[1], "ta": shape(ta, "tamil", 17)[1]}
        w = (max(wide.values()) if mode == "both" else wide[mode]) + 62
        bg, fg = (t["solid"], t["on_solid"]) if primary else (t["wash"], t["ink"])
        edge = "" if primary else f' stroke="{t["line"]}"'
        return svg(w, 44, f'<rect x=".5" y=".5" width="{n(w - 1)}" height="43" rx="21.5" fill="{bg}"{edge}/>'
                   f'<g transform="translate(17 12)" fill="none" stroke="{fg if primary else t["edge"]}" stroke-width="1.7" '
                   f'stroke-linecap="round" stroke-linejoin="round">{ICONS[key]}</g>'
                   + bi(t, mode, en, ta, 45, 28, 17, fg, "display"), swap_css(t) if mode == "both" else "", en)
    return draw


def switch(label, font, value):
    """Language button. It is filled in when its own page is showing."""
    def draw(theme, mode):
        t, on = THEMES[theme], mode == value
        w = shape(label, font, 17)[1] + 36
        return svg(w, 44, f'<rect x=".5" y=".5" width="{n(w - 1)}" height="43" rx="10" fill="{t["hot_edge"] if on else t["hot_wash"]}"/>'
                   + text(label, 18, 28, 17, ("#FFFFFF" if theme == "light" else "#1E0A04") if on else t["ink"], font), title=label)
    return draw


# ------------------------------------------------------------------ panels

W, H = 400, 330


def panel(t, mode, title, lines, art, css, hot=False):
    body = f'<rect width="{W}" height="{H}" rx="18" fill="{t["hot_wash" if hot else "wash"]}"/>' + art
    body += bi(t, mode, *title, 24, 262, 25, t["ink"], "display", room=352)
    body += bi(t, mode, *lines, 24, 286, 14.5, t["muted"], "body", 1.38, 352)
    return svg(W, H, body, css + (swap_css(t) if mode == "both" else ""), title[0])


def tile(en, ta, title, art):
    """Small link card: a dot drawing whose dots light up in turn, and a line of text."""
    def draw(theme, mode):
        t = THEMES[theme]
        body = f'<rect width="{W}" height="112" rx="18" fill="{t["wash"]}"/>'
        dots = art()
        for i, (x, y, r, hot) in enumerate(dots):
            body += (f'<circle class="{"h" if hot else "q"}" cx="{n(24 + x)}" cy="{n(22 + y)}" r="{r}" '
                     f'style="--t:{i * 2.4 / len(dots):.2f}s;transform-origin:{n(24 + x)}px {n(22 + y)}px"/>')
        body += bi(t, mode, *title, 116, 52, 21, t["ink"], "display", room=262)
        body += bi(t, mode, en, ta, 116, 78, 14.5, t["muted"], "body", room=262)
        css = (f".q{{fill:{t['fill']};animation:q 4.8s ease-in-out var(--t) infinite}}.h{{fill:{t['hot_edge']};animation:q 4.8s ease-in-out var(--t) infinite}}"
               "@keyframes q{0%,24%,to{transform:none}10%{transform:scale(1.45)}}" + (swap_css(t) if mode == "both" else ""))
        return svg(W, 112, body, css, title[0])
    return draw


def art_curve():      # a model's error falling as it learns
    return [(4 + i * 7.4, 6 + 58 * (1 - math.exp(-i / 2.6)), 3.6, i == 9) for i in range(10)] + [(4 + i * 7.4, 68, 1.8, False) for i in range(10)]


def art_nodes():      # chatbot blocks joined on a canvas
    line = lambda a, b, k: [(a[0] + (b[0] - a[0]) * i / k, a[1] + (b[1] - a[1]) * i / k, 2, False) for i in range(1, k)]
    a, b, c, d = (8, 34), (38, 10), (38, 58), (68, 34)
    return [(*a, 7, False)] + line(a, b, 5) + [(*b, 7, False)] + line(b, d, 5) + line(a, c, 5) + [(*c, 7, False)] + line(c, d, 5) + [(*d, 8, True)]


def art_route():      # a walk to a pin
    pts = [(4, 68), (14, 66), (24, 62), (31, 54), (33, 44), (38, 35), (48, 31), (58, 28)]
    pin = [(66, 20), (58, 12), (74, 12), (60, 3), (72, 3), (66, -1)]
    return [(*p, 3.4, False) for p in pts] + [(*p, 4, True) for p in pin]


def art_branch():     # one line of history, with the AI's part marked
    return [(10, 66 - i * 11, 4, False) for i in range(7)] + [(24, 46, 3, True), (38, 38, 4, True), (38, 27, 4, True), (38, 16, 4, True), (24, 8, 3, True)] + [(56, 38, 2, False), (64, 38, 2, False), (56, 27, 2, False), (64, 27, 2, False), (72, 27, 2, False), (56, 16, 2, False), (64, 16, 2, False)]


def ledger(rows, tall=92):
    """Rows led by a figure in dots. Each row is (figure, title, English, Tamil)."""
    def draw(theme, mode):
        t = THEMES[theme]
        h = tall * len(rows) + 12
        body, k = f'<rect width="{W}" height="{h}" rx="18" fill="{t["wash"]}"/>', 0
        for i, (fig, title, en, ta) in enumerate(rows):
            y = 6 + i * tall
            if fig == "star":
                spokes = [(30 if v % 2 == 0 else 13.5, math.pi * (v / 5 - .5)) for v in range(10)]
                glyphs = [[[(52 + r * math.cos(a), 42 + r * math.sin(a)) for r, a in spokes]]]
            else:
                size = min(60, 60 * 82 / shape(fig, "poster", 60)[1])
                glyphs = shape(fig, "poster", size, 52, 40 + size * .35, "middle")[2]
            columns = {}
            for x, yy, edge in halftone(raster(glyphs, 104, 80), 104, 80, 2.7):
                columns.setdefault((int(x / 13), "e" if edge else "f"), []).append(f"M{n(x + 8)} {n(yy + y + 5)}h0")
            for (col, cls), dots in sorted(columns.items()):
                body += f'<path class="{cls}" style="--t:{i * .5 + col * .1:.2f}s" d="{"".join(dots)}"/>'
            body += bi(t, mode, *title, 112, y + 42, 18, t["ink"], "display", room=270) if isinstance(title, tuple) else text(title, 112, y + 42, 18, t["ink"])
            body += bi(t, mode, en, ta, 112, y + 65, 14, t["muted"], "body", room=270)
        css = "".join(f".{c}{{stroke:{t[a]};stroke-width:2.4;stroke-linecap:round;animation:{c} 8s ease-in-out var(--t) infinite}}@keyframes {c}{{0%,20%,45%,to{{stroke:{t[a]}}}28%,34%{{stroke:{t['hot_' + a]}}}}}"
                      for c, a in (("e", "edge"), ("f", "fill")))
        return svg(W, h, body, css + (swap_css(t) if mode == "both" else ""), "")
    return draw


def jungcode(theme, mode):
    """A real bubble sort: every move below comes from running the algorithm."""
    t = THEMES[theme]
    w, h, step = 840, 356, .55
    vals = [64, 34, 25, 12, 22, 11, 90]
    order, frames, passes = list(range(7)), [], 0
    frames.append((None, 0, list(order)))
    for i in range(6):
        moved = False
        for j in range(6 - i):
            frames.append((j, 1, list(order)))
            if vals[order[j]] > vals[order[j + 1]]:
                order[j], order[j + 1] = order[j + 1], order[j]
                frames.append((j, 2, list(order)))
                moved = True
    frames += [(None, 3, list(order))] * 6
    total, T = len(frames), len(frames) * step
    pct = lambda f: f"{100 * f / total:.2f}%"

    def track(name, values, prop):
        """Keyframes that hold each value for its frame, then ease to the next."""
        out, last = [], None
        for f, v in enumerate(values):
            if v != last:
                if last is not None:
                    out.append(f"{pct(f)}{{{prop(last)}}}")
                out.append(f"{pct(f + .55) if f else '0%'}{{{prop(v)}}}")
                last = v
        out.append(f"to{{{prop(last)}}}")
        return f"@keyframes {name}{{{''.join(out)}}}"

    left, gap, base, p = 440, 53, 236, 9
    shift = lambda v: f"transform:translate({n(v[0])}px,{n(v[1])}px)" + (f";opacity:{v[2]}" if len(v) > 2 else "")
    css, art = "", f'<rect width="{w}" height="{h}" rx="18" fill="{t["wash"]}"/>'
    # comparison marker under the two bars being looked at
    pos = 0
    marks = []
    for j, _, _ in frames:
        pos = j if j is not None else pos
        marks.append((left + pos * gap - 9, 0, 0 if j is None else 1))
    art += f'<rect class="k" y="24" width="{gap * 2 - 7}" height="246" rx="12" fill="{t["soft"]}"/>'
    css += f".k{{opacity:0;animation:k {T:.2f}s linear infinite}}" + track("k", marks, shift)
    for b, v in enumerate(vals):
        rows = max(2, round(v / 90 * 22))
        dots = "".join(
            f'<circle cx="{n(6 + c * p + (p / 2 if r % 2 else 0))}" cy="{n(base - 6 - r * p * .866)}" r="3.8" '
            f'fill="{t["edge" if r in (0, rows - 1) or (c == 0 and r % 2 == 0) or (c == 2 and r % 2) else "fill"]}"/>'
            for r in range(rows) for c in range(3))
        dots += text(str(v), 15, base + 22, 14, t["ink"], "body", "middle")
        art += f'<g class="b{b}">{dots}</g>'
        css += (f".b{b}{{transform:translate({left + b * gap}px,0);animation:b{b} {T:.2f}s linear infinite}}"
                + track(f"b{b}", [(left + o.index(b) * gap, 0) for _, _, o in frames], shift))
    # code, with the running line lit
    code = ["for i in range(n - 1):", "    for j in range(n - 1 - i):", "        if a[j] > a[j + 1]:",
            "            swap(a, j, j + 1)", "print(a)"]
    y0, lh = 82, 38
    line_of = {0: 0, 1: 2, 2: 3, 3: 4}
    css += (f".l{{transform:translate(20px,{y0 - 25}px);animation:l {T:.2f}s linear infinite}}"
            + track("l", [(20, y0 - 25 + line_of[s] * lh) for _, s, _ in frames], shift))
    art += f'<rect class="l" width="372" height="38" rx="9" fill="{t["soft"]}"/>'
    for i, line in enumerate(code):
        body = line.lstrip()
        art += text(body, 32 + (len(line) - len(body)) * 10.2, y0 + i * lh, 17, t["ink"], "mono")
    art += bi(t, mode, "jungCode: watch your code run, line by line", "jungCode: உங்கள் code வரி வரியாக ஓடுவதைப் பாருங்கள்", 32, 322, 25, t["ink"], "display", room=776)
    return svg(w, h, art, css + (swap_css(t) if mode == "both" else ""), "jungCode")


def plancraft(theme, mode):
    """A flat plan whose walls lift into 3D."""
    t = THEMES[theme]
    cols, rows, lv = 19, 13, 6
    wall = set()
    for i in range(cols):
        wall |= {(i, 0), (i, rows - 1)}
    for j in range(rows):
        wall |= {(0, j), (cols - 1, j)}
    wall |= {(11, j) for j in range(rows)} | {(i, 6) for i in range(11)}
    wall -= {(11, 3), (11, 4), (11, 9), (11, 10), (4, 6), (5, 6), (14, 12), (15, 12), (16, 12)}
    flat = lambda i, j: (200 + (i - (cols - 1) / 2) * 12.6, 118 + (j - (rows - 1) / 2) * 12.6)
    iso = lambda i, j, z: (200 + (i - j - 3) * 9.6, 58 + (i + j) * 4.9 + 26 - z * 8.2)
    dots = []
    for i in range(cols):
        for j in range(rows):
            for z in range(lv if (i, j) in wall else 1):
                is_wall = (i, j) in wall
                a, b = flat(i, j), iso(i, j, z)
                col = t["soft"] if not is_wall else t["edge"] if z < lv - 1 else t["fill"]
                dots.append((i + j, z, f'<circle r="{4.3 if is_wall else 2.3}" fill="{col}" style="--a:translate({n(a[0])}px,{n(a[1])}px);'
                             f'--b:translate({n(b[0])}px,{n(b[1])}px);--t:{(i + j) * .02:.2f}s"/>'))
    art = '<g class="d">' + "".join(d for _, _, d in sorted(dots, key=lambda d: d[:2])) + "</g>"
    css = (".d circle{transform:var(--b);animation:m 11s cubic-bezier(.6,0,.2,1) var(--t) infinite both}"
           "@keyframes m{0%,14%{transform:var(--a)}34%,84%{transform:var(--b)}98%,to{transform:var(--a)}}")
    return panel(t, mode, ("PlanCraft3D", "PlanCraft3D"), (["Upload a floor plan image and get a 3D", "model you can edit in the browser."],
                 ["வீட்டு வரைபடத்தைப் பதிவேற்றுங்கள்,", "திருத்தக்கூடிய 3D மாதிரி கிடைக்கும்."]), art, css)


def aura(theme, mode):
    """One reply, three ways of writing it."""
    t = THEMES[theme]
    says = [("I'm here with you", "body", 16), ("Naan unnoda irukken", "body", 16), ("நான் உன்னோட இருக்கேன்", "tamil", 18)]
    T, bh = 12, 40
    # The message being answered stays put, so the panel is never empty.
    ask = "It was a hard day"
    aw = shape(ask, "body", 16)[1] + 36
    art = (f'<path fill="{t["ink"]}" d="M{n(W - 24 - aw + 16)} 22h{n(aw - 32)}a16 16 0 0 1 16 16v20a4 4 0 0 1-4 4h{n(-(aw - 20))}a16 16 0 0 1-16-16v-8a16 16 0 0 1 16-16z"/>'
           + text(ask, W - 24 - aw + 18, 47.5, 16, t["hot_wash"], "body"))
    css = ".w{opacity:0}.p{animation:p .9s ease-in-out infinite}@keyframes p{50%{transform:translateY(-5px)}}"
    for i, (s, font, size) in enumerate(says):
        y, bw = 72 + i * 49, shape(s, font, size)[1] + 36
        fill, fg = [(t["soft"], t["ink"]), (t["fill"], "#07130E"), (t["hot_edge"], "#FFFFFF" if theme == "light" else "#1E0A04")][i]
        wait = "".join(f'<circle class="p" style="animation-delay:{d * .16:.2f}s" cx="{38 + d * 13}" cy="{y + 21}" r="4" fill="{t["hot_edge"]}"/>' for d in range(3))
        art += (f'<g class="w w{i}">{wait}</g><g class="s{i}"><path fill="{fill}" d="M40 {y}h{n(bw - 32)}a16 16 0 0 1 16 16v{bh - 32}a16 16 0 0 1-16 16H28a4 4 0 0 1-4-4V{y + 16}a16 16 0 0 1 16-16z"/>'
                + text(s, 42, y + 25.5, size, fg, font) + "</g>")
        a = 1 + i * 17
        css += (f".w{i}{{animation:w{i} {T}s linear infinite}}@keyframes w{i}{{0%,{a}%{{opacity:0}}{a + 1}%,{a + 10}%{{opacity:1}}{a + 11}%,to{{opacity:0}}}}"
                f".s{i}{{transform-origin:24px {y + bh}px;animation:s{i} {T}s cubic-bezier(.2,.9,.3,1.2) infinite}}"
                f"@keyframes s{i}{{0%,{a + 11}%{{opacity:0;transform:scale(.7)}}{a + 14}%,95%{{opacity:1;transform:none}}99%,to{{opacity:0;transform:none}}}}")
    return panel(t, mode, ("Aura", "Aura"), (["An emotional companion that answers in", "English, Tanglish and Tamil."],
                 ["ஆங்கிலம், Tanglish, தமிழ் மூன்றிலும்", "ஆறுதலாகப் பேசும் துணை."]), art, css, hot=True)


def retina(theme, mode):
    """A fundus image in dots, with the heatmap finding the lesion."""
    t = THEMES[theme]
    cx, cy, R, p = 200, 121, 100, 8.4
    lesion, disc = (238, 146), (152, 112)
    vessels = []
    for bend, lean in [(-1.25, .2), (1.25, .2), (-.55, 1), (.6, 1), (-2.3, -.6), (2.3, -.6)]:
        for k in range(60):
            u = k / 59
            ang = bend * (.55 + .45 * (1 - u)) if lean > 0 else bend
            vessels.append((disc[0] + math.cos(ang) * u * 165, disc[1] + math.sin(ang) * u * 118))
    cool, warm = [], []
    for r in range(28):
        for c in range(28):
            x, y = cx - R - 6 + (c + .5 * (r % 2)) * p, cy - R - 2 + r * p * .866
            d = math.hypot(x - cx, y - cy)
            if d > R:
                continue
            dl, dd = math.dist((x, y), lesion), math.dist((x, y), disc)
            near = min(math.dist((x, y), v) for v in vessels)
            col = t["fill"] if dd < 17 else t["edge"] if near < 4.4 or d > R - 7 else t["soft"]
            size = 3.6 if col != t["soft"] else 3.1
            if dl < 41:
                heat = t["hot_edge"] if dl < 22 else t["hot_fill"]
                warm.append(f'<circle cx="{n(x)}" cy="{n(y)}" r="{size}" fill="{col}"/>'
                            f'<circle class="h" cx="{n(x)}" cy="{n(y)}" r="{4.3 if dl < 22 else 3.7}" fill="{heat}" style="--t:{dl * .022:.2f}s;transform-origin:{n(x)}px {n(y)}px"/>')
            else:
                cool.append(f'<circle cx="{n(x)}" cy="{n(y)}" r="{size}" fill="{col}"/>')
    css = (".h{animation:h 9s ease-in-out var(--t) infinite both}"
           "@keyframes h{0%,18%{opacity:0;transform:scale(.2)}28%,80%{opacity:1;transform:none}90%,to{opacity:0;transform:scale(.2)}}")
    return panel(t, mode, ("Retinoblastoma detection", "கண் புற்றுநோய் கண்டறிதல்"), (["Screens retinal images for a childhood eye", "cancer and shows where the model looked."],
                 ["குழந்தைகளின் விழித்திரைப் படங்களை ஆராய்ந்து,", "AI எங்கே கவனித்தது என்பதையும் காட்டும்."]), "".join(cool + warm), css)


def spoof(theme, mode):
    """Two matching faces. The scan passes both; only one is a person."""
    t = THEMES[theme]
    p = 6.1

    def face(ox, fake):
        out, lit = [], {}
        for r in range(36):
            for c in range(30):
                x, y = -90 + (c + .5 * (r % 2)) * p, -90 + r * p * .866
                ax = abs(x)
                skull = (ax / (60 - max(0, y) * .13)) ** 2.5 + (abs(y) / 84) ** 2.5
                ear = math.hypot((ax - 63) / .6, y - 2) < 13
                if skull > 1 and not ear:
                    continue
                hair = y < -44 + 9 * math.sin((x + 30) / 26) or (ax > 50 and y < -14)
                eye = math.hypot((ax - 25) / 1.5, y + 8) < 5.6
                brow = ax > 13 and ax < 38 and abs(y + 25 - (ax - 25) ** 2 / 60) < 3
                nose = ax < 7 and abs(y - 17) < 3
                mouth = ax < 23 and abs(y - 43 + (x / 11) ** 2) < 3.6
                strong = hair or eye or brow or nose or mouth or skull > .84
                size = 2.9 if strong else 2.3
                dot = f'<circle cx="{n(ox + x)}" cy="{n(112 + y)}" r="{size}" fill="{t["edge" if strong else "fill"]}"/>'
                if fake:
                    lit.setdefault(y, []).append(f'<circle cx="{n(ox + x)}" cy="{n(112 + y)}" r="{size + .25:.2f}" fill="{t["hot_edge" if strong else "hot_fill"]}"/>')
                out.append(dot)
        for y, dots in lit.items():
            out.append(f'<g class="h" style="--t:{(y + 82) * .009:.2f}s">{"".join(dots)}</g>')
        return "".join(out)

    art = face(108, False) + face(292, True)
    art += f'<rect class="b" x="34" y="24" width="332" height="3" rx="1.5" fill="{t["ink"]}"/>'
    art += '<g class="v">' + bi(t, mode, "Real person", "உண்மையான நபர்", 108, 220, 15, t["edge"], "display", anchor="middle") + bi(t, mode, "Replayed video", "திரை வீடியோ", 292, 220, 15, t["hot_edge"], "display", anchor="middle") + "</g>"
    css = (".h{animation:h 8s linear var(--t) infinite both}@keyframes h{0%,12%{opacity:0}14%,88%{opacity:1}96%,to{opacity:0}}"
           ".b{opacity:0;animation:b 8s linear infinite}@keyframes b{0%,10%{opacity:0;transform:none}12%{opacity:1;transform:translateY(4px)}30%{opacity:1;transform:translateY(172px)}32%,to{opacity:0;transform:translateY(176px)}}"
           ".v{animation:v 8s linear infinite}@keyframes v{0%,31%{opacity:0}35%,90%{opacity:1}96%,to{opacity:0}}")
    return panel(t, mode, ("Three-stage anti-spoofing", "மூன்று நிலை முகச் சோதனை"), (["Tells a live face from a printed photo or", "a video replayed on a screen."],
                 ["உண்மையான முகமா, அச்சிட்ட படமா, திரையில்", "ஓடும் வீடியோவா என்று கண்டுபிடிக்கும்."]), art, css)


G = "https://github.com/manosakthi3112/"
MINE = "manosakthi3112/manosakthi3112"
PAGES = {"both": ("README.md", "https://github.com/manosakthi3112"),
         "en": ("README.en.md", G + "manosakthi3112/blob/main/README.en.md"),
         "ta": ("README.ta.md", G + "manosakthi3112/blob/main/README.ta.md")}

# name: (drawing, link, alt text in English, alt text in Tamil)
PIECES = {
    "hero": (hero, None, "Manosakthi Thiyagarajan", "மனோசக்தி தியாகராஜன்"),
    "lang-both": (switch("English + தமிழ்", "tamil", "both"), PAGES["both"][1], "Both languages", "இரண்டு மொழிகளும்"),
    "lang-en": (switch("English", "display", "en"), PAGES["en"][1], "Read in English", "ஆங்கிலத்தில் படிக்க"),
    "lang-ta": (switch("தமிழ்", "tamil", "ta"), PAGES["ta"][1], "Read in Tamil", "தமிழில் படிக்க"),
    "intro": (intro, None, "I build AI that reads medical scans, catches fake faces and talks back in Tamil. AI engineer from Pollachi and founder of Junglans Solutions. Open to AI and ML roles.",
              "மருத்துவப் படங்களைப் படிக்கும், போலி முகங்களைக் கண்டுபிடிக்கும், தமிழில் பேசும் AI உருவாக்குகிறேன். பொள்ளாச்சியைச் சேர்ந்த AI பொறியாளர், Junglans Solutions நிறுவனர்."),
    "btn-portfolio": (button("portfolio", "Portfolio", "என் தளம்", True), "https://manosakthi3112.github.io", "Portfolio", "என் தளம்"),
    "btn-resume": (button("resume", "Résumé", "சுயவிவரம்"), G + "manosakthi3112/blob/main/Mano_one_page.pdf", "Résumé", "சுயவிவரம்"),
    "btn-linkedin": (button("linkedin", "LinkedIn", "LinkedIn"), "https://www.linkedin.com/in/manosakthi-thiyagarajan-5141a51b4", "LinkedIn", "LinkedIn"),
    "btn-leetcode": (button("leetcode", "LeetCode", "LeetCode"), "https://leetcode.com/u/manot6114", "LeetCode", "LeetCode"),
    "btn-junglans": (button("portfolio", "Junglans", "Junglans"), "https://www.junglans.in", "Junglans Solutions", "Junglans Solutions"),
    "head-try": (heading("Try these", "முயன்று பாருங்கள்"), None, "Try these", "முயன்று பாருங்கள்"),
    "work-jungcode": (jungcode, "https://jungcode.junglans.in", "jungCode: watch your code run, line by line", "jungCode: உங்கள் code வரி வரியாக ஓடுவதைப் பாருங்கள்"),
    "tile-jungvis": (tile("Watch ML models learn", "ML மாடல்கள் கற்பதைப் பாருங்கள்", ("JungVis", "JungVis"), art_curve), "https://jungvis.junglans.in", "JungVis: watch machine learning models learn", "JungVis: ML மாடல்கள் கற்பதைப் பாருங்கள்"),
    "tile-forge": (tile("Design a chatbot on a canvas", "உங்கள் chatbot-ஐ வடிவமையுங்கள்", ("JunglansForge", "JunglansForge"), art_nodes), "https://jungforge.junglans.in", "JunglansForge: design a chatbot on a canvas", "JunglansForge: உங்கள் chatbot-ஐ வடிவமையுங்கள்"),
    "tile-ar": (tile("Follow a route through your camera", "கேமரா வழியே பாதையைப் பாருங்கள்", ("AR directions", "AR வழிகாட்டி"), art_route), "https://location-markerless.vercel.app", "AR directions: follow a route through your camera", "AR வழிகாட்டி: கேமரா வழியே பாதையைப் பாருங்கள்"),
    "tile-jung": (tile("See which code AI wrote, and why", "AI எழுதிய code எது என்று பாருங்கள்", ("pip install jung", "pip install jung"), art_branch), "https://pypi.org/project/jung/", "pip install jung: see which code AI wrote, and why", "pip install jung: AI எழுதிய code எது என்று பாருங்கள்"),
    "head-work": (heading("My work", "என் படைப்புகள்"), None, "My work", "என் படைப்புகள்"),
    "work-plancraft": (plancraft, G + "floor_plan", "PlanCraft3D: upload a floor plan image and get a 3D model you can edit", "PlanCraft3D: வீட்டு வரைபடத்திலிருந்து 3D மாதிரி"),
    "work-aura": (aura, G + "Emotional", "Aura: an emotional companion that answers in English, Tanglish and Tamil", "Aura: ஆறுதலாகப் பேசும் துணை"),
    "work-retina": (retina, G + "RETINOBLASTAMA-DETECTION-USING-DEEP-LEARNING", "Retinoblastoma detection: screens retinal images for a childhood eye cancer", "கண் புற்றுநோய் கண்டறிதல்"),
    "work-spoof": (spoof, G + "Three-Stage-Face-Anti-Spoofing-", "Three-stage anti-spoofing: tells a live face from a photo or replayed video", "மூன்று நிலை முகச் சோதனை"),
    "head-activity": (heading("Activity", "செயல்பாடு"), None, "Activity", "செயல்பாடு"),
    "head-awards": (heading("Awards", "விருதுகள்"), None, "Awards", "விருதுகள்"),
    "awards-a": (ledger([
        ("20", "Convolve 3.0, Pan-IIT", "Top 20, IIT Guwahati, Dec 2024", "முதல் 20 இடம், IIT Guwahati, 2024"),
        ("16", "Code Fusion 2.0", "Top 16, UIE Chandigarh, Jan 2025", "முதல் 16 இடம், UIE Chandigarh, 2025"),
        ("1", ("Paper presentation", "கட்டுரை சமர்ப்பிப்பு"), "First prize, KPR Institute, Nov 2022", "முதல் பரிசு, KPR Institute, 2022"),
    ]), None, "Top 20 at Convolve 3.0, IIT Guwahati, Dec 2024. Top 16 at Code Fusion 2.0, UIE Chandigarh, Jan 2025. First prize for a paper presentation, KPR Institute, Nov 2022.", "Convolve 3.0 முதல் 20 இடம். Code Fusion 2.0 முதல் 16 இடம். கட்டுரை சமர்ப்பிப்பு முதல் பரிசு."),
    "awards-b": (ledger([
        ("star", "YESIST12", "Finalist, IEEE Tunisia Section, Sep 2024", "இறுதிச்சுற்று, IEEE Tunisia, 2024"),
        ("star", "Prometeo '25", "Finalist, IIT Jodhpur, Jan 2025", "இறுதிச்சுற்று, IIT Jodhpur, 2025"),
        ("star", "Hackfest 2.0, H! Hacks 2.0", "Finalist, CMR and Anna Univ., Feb 2025", "இறுதிச்சுற்று, CMR, Anna Univ., 2025"),
    ]), None, "Finalist at YESIST12, IEEE Tunisia Section, Sep 2024. Finalist at Prometeo '25, IIT Jodhpur, Jan 2025. Finalist at Hackfest 2.0, CMR College, and H! Hacks 2.0, Anna University, Feb 2025.", "YESIST12, Prometeo '25, Hackfest 2.0, H! Hacks 2.0 இறுதிச்சுற்று."),
    "head-experience": (heading("Experience", "அனுபவம்"), None, "Experience", "அனுபவம்"),
    "exp-a": (ledger([
        ("'25", ("Robotics and AI intern", "ரோபாட்டிக்ஸ், AI பயிற்சி"), "iHub School of Learning, Coimbatore", "iHub School of Learning, கோவை"),
        ("'24", ("Machine learning intern", "Machine learning பயிற்சி"), "Live Stream Technologies, Coimbatore", "Live Stream Technologies, கோவை"),
    ]), None, "Robotics and AI intern, iHub School of Learning, Coimbatore, 2025. Machine learning intern, Live Stream Technologies, Coimbatore, 2024.", "iHub School of Learning, 2025. Live Stream Technologies, 2024."),
    "exp-b": (ledger([
        ("'24", ("Data science intern", "Data science பயிற்சி"), "Neha Solutions, Pollachi", "Neha Solutions, பொள்ளாச்சி"),
        ("8.8", ("B.Tech, AI and Data Science", "B.Tech, AI மற்றும் Data Science"), "GPA out of 10, P.A. College, 2022 to 2026", "GPA (10-க்கு), P.A. College, 2022-2026"),
    ]), None, "Data science intern, Neha Solutions, Pollachi, 2024. B.Tech in AI and Data Science, P.A. College of Engineering and Technology, 2022 to 2026, GPA 8.8 out of 10.", "Neha Solutions, 2024. B.Tech, AI மற்றும் Data Science, GPA 8.8/10."),
    "head-hello": (heading("Say hello", "வணக்கம் சொல்லுங்கள்"), None, "Say hello", "வணக்கம் சொல்லுங்கள்"),
    "email": (email, "mailto:manot6114@gmail.com", "Email manot6114@gmail.com", "manot6114@gmail.com"),
    "activity": (None, None, "A year of GitHub contributions, and public repositories counted by language", "ஒரு ஆண்டின் GitHub பங்களிப்புகள்"),
}
LAYOUT = [("hero", "100%"), (["lang-both", "lang-en", "lang-ta"], None), ("intro", "100%"),
          (["btn-portfolio", "btn-resume", "btn-linkedin", "btn-leetcode", "btn-junglans"], None),
          ("head-try", "100%"), ("work-jungcode", "100%"), (["tile-jungvis", "tile-forge", "tile-ar", "tile-jung"], "410"),
          ("head-work", "100%"), (["work-plancraft", "work-aura", "work-retina", "work-spoof"], "410"),
          ("head-activity", "100%"), ("activity", "100%"),
          ("head-awards", "100%"), (["awards-a", "awards-b"], "410"),
          ("head-experience", "100%"), (["exp-a", "exp-b"], "410"),
          ("head-hello", "100%"), ("email", "100%")]


def readme(mode):
    raw = f"https://raw.githubusercontent.com/{MINE}/main/assets"

    def item(name, width):
        _, url, en, ta = PIECES[name]
        size = f' width="{width}"' if width else ' height="44"'
        pic = (f'<picture><source media="(prefers-color-scheme: dark)" srcset="{raw}/{name}-{mode}-dark.svg">'
               f'<img src="{raw}/{name}-{mode}-light.svg" alt="{ta if mode == "ta" else en}"{size}></picture>')
        return f'<a href="{url}">{pic}</a>' if url else pic

    rows = []
    for names, width in LAYOUT:
        rows.append("\n".join(item(v, width) for v in ([names] if isinstance(names, str) else names)))
        if isinstance(names, str) and names.startswith("head-"):
            rows[-1] = f"<h2>{rows[-1]}</h2>"
        else:
            rows[-1] = f"<p>\n{rows[-1]}\n</p>"
    (ROOT / PAGES[mode][0]).write_text("<!-- Written by scripts/art.py. Change the words there. -->\n\n" + "\n\n".join(rows) + "\n", encoding="utf-8", newline="\n")


def make(name):
    draw = PIECES[name][0]
    return [save(name, theme, draw(theme, mode), mode) for theme in THEMES for mode in MODES]


if __name__ == "__main__":
    from multiprocessing import Pool
    names = [v for v in (sys.argv[1:] or PIECES) if PIECES[v][0]]
    with Pool(min(5, len(names))) as pool:
        for paths in pool.imap_unordered(make, names, chunksize=1):
            print(f"{paths[0].name:34}{paths[0].stat().st_size / 1024:7.1f} KB")
    for mode in MODES:
        readme(mode)
