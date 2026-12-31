"""Redraws assets/activity-*.svg from public GitHub data.

    pip install uharfbuzz
    python scripts/activity.py

Needs no secrets. If GitHub can't be read or the page changes shape, it stops
before writing, so the README keeps showing the last good picture.
"""
import json
import os
import re
import urllib.request
from collections import Counter
from datetime import date

from dots import MODES, THEMES, bi, n, save, svg, swap_css, text

USER = os.environ.get("PROFILE_USER", "manosakthi3112")
LEVELS = {
    "light": ["#CDE9DD", "#8FDEC0", "#2CC795", "#0F8F68", "#0B5C44"],
    "dark": ["#1B3B30", "#1F6B52", "#159A72", "#3FD0A0", "#84EDC5"],
}
NAMES = {"Jupyter Notebook": "Notebooks"}


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "profile-readme"})
    token = os.environ.get("GITHUB_TOKEN")
    if token and url.startswith("https://api.github.com/"):
        req.add_header("Authorization", f"Bearer {token}")
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read().decode("utf-8")


def contributions():
    """[(date, level, count)] for the last year, oldest first."""
    page = get(f"https://github.com/users/{USER}/contributions")
    tips = dict(re.findall(r'<tool-tip[^>]*\bfor="([^"]+)"[^>]*>([^<]*)', page))
    days = []
    for cell in re.findall(r"<td[^>]*\bdata-date=[^>]*>", page):
        attr = dict(re.findall(r'([\w-]+)="([^"]*)"', cell))
        count = re.match(r"([\d,]+) contribution", tips.get(attr["id"], ""))
        days.append((attr["data-date"], int(attr["data-level"]), int(count[1].replace(",", "")) if count else 0))
    days.sort()
    if len(days) < 360 or any(level and not count for _, level, count in days):
        raise SystemExit("The contributions page has changed; nothing was written.")
    return days


def languages():
    """How many of the public repositories use each main language."""
    repos, page = [], 1
    while True:
        batch = json.loads(get(f"https://api.github.com/users/{USER}/repos?per_page=100&page={page}"))
        repos += batch
        if len(batch) < 100:
            break
        page += 1
    return Counter(r["language"] for r in repos if r["language"] and not r["fork"] and r["name"] != USER).most_common()


def draw(theme, mode, days, langs):
    t, ramp = THEMES[theme], LEVELS[theme]
    p, left, top, T = 15.3, 24, 62, 44
    weeks = (len(days) + 6) // 7
    w, h = 840, 306
    at = lambda i: (left + (i // 7) * p, top + (i % 7) * p)

    # The snake goes down one week and up the next.
    stops = [(-60, top)]
    for c in range(weeks):
        ends = [(left + c * p, top), (left + c * p, top + 6 * p)]
        stops += ends if c % 2 == 0 else ends[::-1]
    stops.append((w + 60, stops[-1][1]))
    dist = [0]
    for a, b in zip(stops, stops[1:]):
        dist.append(dist[-1] + abs(a[0] - b[0]) + abs(a[1] - b[1]))
    total = dist[-1]
    frames = "".join(f"{100 * d / total:.2f}%{{transform:translate({n(x)}px,{n(y)}px)}}" for d, (x, y) in zip(dist, stops))
    css = (f".s{{transform:translate(-60px,{top}px);animation:s {T}s linear infinite both}}@keyframes s{{{frames}}}"
           f".c{{animation:c {T}s linear infinite both}}@keyframes c{{0%{{transform:none}}1%,55%{{transform:scale(.3)}}70%,to{{transform:none}}}}") + (swap_css(t) if mode == "both" else "")

    total_count = sum(c for *_, c in days)
    title = f"{total_count:,} contributions in the last year"
    body = bi(t, mode, title, f"கடந்த ஆண்டில் {total_count:,} பங்களிப்புகள்", left - 4, 32, 21, t["ink"], "display")
    for i, (_, level, count) in enumerate(days):
        x, y = at(i)
        if not level:
            body += f'<circle cx="{n(x)}" cy="{n(y)}" r="2.4" fill="{ramp[0]}"/>'
            continue
        c, r = divmod(i, 7)
        reach = dist[1 + 2 * c] + (r if c % 2 == 0 else 6 - r) * p
        body += (f'<circle class="c" style="transform-origin:{n(x)}px {n(y)}px;animation-delay:{T * reach / total:.2f}s" '
                 f'cx="{n(x)}" cy="{n(y)}" r="{3.2 + level * .9:.1f}" fill="{ramp[level]}"/>')
    for k in range(7):
        body += (f'<circle class="s" style="animation-delay:{k * .085:.3f}s" r="{6.4 - k * .55:.2f}" '
                 f'fill="{t["hot_edge"] if k < 3 else t["hot_fill"]}"/>')

    month = None
    for c in range(weeks - 2):
        first = date.fromisoformat(days[c * 7][0])
        if first.month != month and (c or first.day < 15):
            body += text(first.strftime("%b"), left - 4 + c * p, top + 6 * p + 24, 12, t["muted"], "body")
        month = first.month

    y0 = top + 7 * p + 54
    body += bi(t, mode, "What my public code is written in", "என் பொது code எழுதப்பட்ட மொழிகள்", left - 4, y0, 16, t["ink"], "display")
    shown = langs[:6]
    for i, (name, count) in enumerate(shown):
        x, y = left - 4 + (i // 3) * 440, y0 + 27 + (i % 3) * 21
        body += text(NAMES.get(name, name), x, y, 14, t["muted"], "body")
        dots = min(count, 24)
        for k in range(dots):
            body += f'<circle cx="{n(x + 92 + k * 12)}" cy="{n(y - 5)}" r="4.4" fill="{t["fill"]}"/>'
        body += text(str(count), x + 92 + dots * 12 + 2, y, 14, t["ink"], "body")
    return svg(w, h, body, css, title)


if __name__ == "__main__":
    days, langs = contributions(), languages()
    for theme in THEMES:
        for mode in MODES:
            print(save("activity", theme, draw(theme, mode, days, langs), mode))
    print(sum(c for *_, c in days), "contributions;", langs)
