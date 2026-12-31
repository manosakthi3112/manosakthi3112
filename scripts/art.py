"""Draws the hero, buttons and project panels into assets/.

    pip install uharfbuzz numpy pillow scipy
    python scripts/art.py            # everything
    python scripts/art.py hero       # just one piece

These only change when you edit this file, so nothing runs it on a schedule.
"""
import math
import sys

import numpy as np
from PIL import Image, ImageDraw
from scipy.optimize import linear_sum_assignment

from dots import THEMES, n, save, shape, svg, text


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
        for want in (True, False):          # solids first, then the holes
            for c in contours:
                if (area(c) > 0) == (sign == want):
                    draw.polygon([(x * k, y * k) for x, y in c], fill=255 if want else 0)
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

def hero(theme):
    t = THEMES[theme]
    w, h, pitch = 1280, 330, 9.4

    def word(s, font, width, base):
        size = 100 * width / shape(s, font, 100)[1]
        return halftone(raster(shape(s, font, size, (w - width) / 2, base)[2], w, h), w, h, pitch)

    pairs = pair(word("Manosakthi", "poster", 1240, 262), word("மனோசக்தி", "tamil-poster", 1130, 250))
    groups = {}
    for (ax, ay, ae), (bx, by, be) in pairs:
        cls = "ef"[not ae] + "ef"[not be]
        groups.setdefault((int(ax / 40), cls), []).append(
            f'<circle r="4" style="--a:translate({n(ax)}px,{n(ay)}px);--b:translate({n(bx)}px,{n(by)}px)"/>')
    body = "".join(f'<g class="{cls}" style="--t:{col * .022:.2f}s">{"".join(c)}</g>'
                   for (col, cls), c in sorted(groups.items()))
    css = ("circle{transform:var(--a);animation:m 13s ease-in-out var(--t) infinite}"
           "@keyframes m{0%,40%{transform:var(--a)}52%,86%{transform:var(--b)}98%,to{transform:var(--a)}}")
    for a in "ef":
        for b in "ef":
            ca, cb = t["edge" if a == "e" else "fill"], t["hot_edge" if b == "e" else "hot_fill"]
            css += (f".{a}{b}{{fill:{ca};animation:{a}{b} 13s ease-in-out var(--t) infinite}}"
                    f"@keyframes {a}{b}{{0%,40%{{fill:{ca}}}52%,86%{{fill:{cb}}}98%,to{{fill:{ca}}}}}")
    return svg(w, 236, f'<g transform="translate(0 -70)">{body}</g>', css, "Manosakthi Thiyagarajan")


# ----------------------------------------------------------------- buttons

ICONS = {
    "portfolio": '<circle cx="10" cy="10" r="7.5"/><path d="M2.5 10h15M10 2.5c5 4.600 5 10.400 0 15M10 2.500c-5 4.600-5 10.400 0 15"/>',
    "resume": '<path d="M5 2.500h6.500L15.500 6.500v11H5zM8 10h4.500M8 13.500h4.500"/>',
    "linkedin": '<rect x="2.500" y="2.500" width="15" height="15" rx="3"/><path d="M6.500 9v5M6.500 6.200v.1M10 14V9M10 11.200c0-3 4-3 4 0V14"/>',
    "email": '<rect x="2" y="4" width="16" height="12" rx="2"/><path d="M2.500 5.500 10 11l7.500-5.500"/>',
    "leetcode": '<path d="m7 5-5 5 5 5M13 5l5 5-5 5"/>',
}


def button(key, label, primary=False):
    def draw(theme):
        t = THEMES[theme]
        tw = shape(label, "display", 17)[1]
        w, h = tw + 62, 44
        bg, fg = (t["solid"], t["on_solid"]) if primary else (t["wash"], t["ink"])
        edge = "" if primary else f' stroke="{t["line"]}"'
        return svg(w, h, f'<rect x=".5" y=".5" width="{n(w - 1)}" height="43" rx="21.5" fill="{bg}"{edge}/>'
                   f'<g transform="translate(17 12)" fill="none" stroke="{fg if primary else t["edge"]}" stroke-width="1.7" '
                   f'stroke-linecap="round" stroke-linejoin="round">{ICONS[key]}</g>'
                   + text(label, 45, 28, 17, fg), title=label)
    return draw


# ------------------------------------------------------------------ panels

W, H = 400, 330


def panel(t, title, lines, art, css, hot=False, note=None):
    body = f'<rect width="{W}" height="{H}" rx="18" fill="{t["hot_wash" if hot else "wash"]}"/>' + art
    body += text(title, 24, 262, 25, t["ink"])
    for i, line in enumerate(lines):
        body += text(line, 24, 286 + i * 20, 14.5, t["muted"], "body")
    return svg(W, H, body, css, title)


def jungcode(theme):
    """A real bubble sort: every move below comes from running the algorithm."""
    t = THEMES[theme]
    w, h, step = 840, 300, .55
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
    return svg(w, h, art, css, "jungCode")


def plancraft(theme):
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
    art = "".join(d for _, _, d in sorted(dots, key=lambda d: d[:2]))
    css = ("circle{transform:var(--b);animation:m 11s cubic-bezier(.6,0,.2,1) var(--t) infinite both}"
           "@keyframes m{0%,14%{transform:var(--a)}34%,84%{transform:var(--b)}98%,to{transform:var(--a)}}")
    return panel(t, "PlanCraft3D", ["Upload a floor plan image and get a 3D", "model you can edit in the browser."], art, css)


def aura(theme):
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
    return panel(t, "Aura", ["An emotional companion that answers in", "English, Tanglish and Tamil."], art, css, hot=True)


def retina(theme):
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
    return panel(t, "Retinoblastoma detection", ["Screens retinal images for a childhood eye", "cancer and shows where the model looked."], "".join(cool + warm), css)


def spoof(theme):
    """Two matching faces. The scan passes both; only one is a person."""
    t = THEMES[theme]
    p = 6.1

    def face(ox, fake):
        out = []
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
                    dot += (f'<circle class="h" style="--t:{(y + 82) * .009:.2f}s" cx="{n(ox + x)}" cy="{n(112 + y)}" '
                            f'r="{size + .25:.2f}" fill="{t["hot_edge" if strong else "hot_fill"]}"/>')
                out.append(dot)
        return "".join(out)

    art = face(108, False) + face(292, True)
    art += f'<rect class="b" x="34" y="24" width="332" height="3" rx="1.5" fill="{t["ink"]}"/>'
    art += '<g class="v">' + text("Real person", 108, 220, 15, t["edge"], "display", "middle") + text("Replayed video", 292, 220, 15, t["hot_edge"], "display", "middle") + "</g>"
    css = (".h{animation:h 8s linear var(--t) infinite both}@keyframes h{0%,12%{opacity:0}14%,88%{opacity:1}96%,to{opacity:0}}"
           ".b{opacity:0;animation:b 8s linear infinite}@keyframes b{0%,10%{opacity:0;transform:none}12%{opacity:1;transform:translateY(4px)}30%{opacity:1;transform:translateY(172px)}32%,to{opacity:0;transform:translateY(176px)}}"
           ".v{animation:v 8s linear infinite}@keyframes v{0%,31%{opacity:0}35%,90%{opacity:1}96%,to{opacity:0}}")
    return panel(t, "Three-stage anti-spoofing", ["Tells a live face from a printed photo or", "a video replayed on a screen."], art, css)


PIECES = {
    "hero": hero,
    "btn-portfolio": button("portfolio", "Portfolio", True),
    "btn-resume": button("resume", "Résumé"),
    "btn-linkedin": button("linkedin", "LinkedIn"),
    "btn-email": button("email", "Email me"),
    "btn-leetcode": button("leetcode", "LeetCode"),
    "work-jungcode": jungcode,
    "work-plancraft": plancraft,
    "work-aura": aura,
    "work-retina": retina,
    "work-spoof": spoof,
}

if __name__ == "__main__":
    want = sys.argv[1:] or list(PIECES)
    for name in want:
        for theme in THEMES:
            path = save(name, theme, PIECES[name](theme))
            print(f"{path.name:32}{path.stat().st_size / 1024:7.1f} KB")
