"""Shared drawing helpers: colours, text as outlines, halftone sampling.

Text is drawn as paths, not <text>, so it looks the same everywhere GitHub
shows the image, whatever fonts the reader has.
"""
from functools import lru_cache
from pathlib import Path

import uharfbuzz as hb

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
FONTS = Path(__file__).resolve().parent / "fonts"

# Junglans greens, with the portfolio's coral as the second voice.
THEMES = {
    "light": dict(
        ink="#07130E", muted="#4A5F55", edge="#0B5C44", fill="#2CC795",
        soft="#BFEBD8", wash="#EDFAF4", line="#CDE9DD", solid="#067A57",
        on_solid="#FFFFFF", hot_edge="#D9431F", hot_fill="#FF9A5C", hot_wash="#FFF1EA",
    ),
    "dark": dict(
        ink="#EAF6F0", muted="#9DB3A8", edge="#159A72", fill="#84EDC5",
        soft="#1D4A3B", wash="#0D1F19", line="#1B3B30", solid="#0A8A63",
        on_solid="#FFFFFF", hot_edge="#F4633D", hot_fill="#FFC078", hot_wash="#2A1711",
    ),
}


def n(v):
    """Short number for SVG output."""
    s = f"{v:.1f}"
    s = s[:-2] if s.endswith(".0") else s
    return "0" if s == "-0" else s


@lru_cache(None)
def _font(name):
    return hb.Font(hb.Face(hb.Blob.from_file_path(str(FONTS / f"{name}.ttf"))))


class _Pen:
    def __init__(self, scale, dx, dy):
        self.s, self.dx, self.dy, self.out, self.contours = scale, dx, dy, [], []

    def _p(self, p):
        return p[0] * self.s + self.dx, self.dy - p[1] * self.s

    def moveTo(self, p):
        p = self._p(p)
        self.contours.append([p])
        self.out.append(f"M{n(p[0])} {n(p[1])}")

    def lineTo(self, p):
        p = self._p(p)
        self.contours[-1].append(p)
        self.out.append(f"L{n(p[0])} {n(p[1])}")

    def _curve(self, pts, cmd):
        start = self.contours[-1][-1]
        pts = [self._p(p) for p in pts]
        self.out.append(cmd + " ".join(f"{n(x)} {n(y)}" for x, y in pts))
        ctrl = [start] + pts
        for i in range(1, 9):
            t, work = i / 8, ctrl
            while len(work) > 1:
                work = [((1 - t) * a[0] + t * b[0], (1 - t) * a[1] + t * b[1])
                        for a, b in zip(work, work[1:])]
            self.contours[-1].append(work[0])

    def qCurveTo(self, *pts):
        self._curve(pts, "Q")

    def curveTo(self, *pts):
        self._curve(pts, "C")

    def closePath(self):
        self.out.append("Z")

    endPath = closePath


def shape(text, font, size, x=0, y=0, anchor="start", track=0):
    """Lay out a line of text. Returns (path data, width, glyph contours)."""
    f = _font(font)
    buf = hb.Buffer()
    buf.add_str(text)
    buf.guess_segment_properties()
    hb.shape(f, buf)
    s = size / f.face.upem
    width = sum(p.x_advance for p in buf.glyph_positions) * s + track * (len(buf.glyph_infos) - 1)
    cx = x - {"start": 0, "middle": width / 2, "end": width}[anchor]
    data, glyphs = [], []
    for info, pos in zip(buf.glyph_infos, buf.glyph_positions):
        pen = _Pen(s, cx + pos.x_offset * s, y - pos.y_offset * s)
        f.draw_glyph_with_pen(info.codepoint, pen)
        data += pen.out
        glyphs.append(pen.contours)
        cx += pos.x_advance * s + track
    return "".join(data), width, glyphs


def text(s, x, y, size, fill, font="display", anchor="start", track=0, extra=""):
    return f'<path fill="{fill}" d="{shape(s, font, size, x, y, anchor, track)[0]}"{extra}/>'


def svg(w, h, body, css="", title=""):
    still = "@media(prefers-reduced-motion:reduce){*{animation:none!important}}" if css else ""
    style = f"<style>{css}{still}</style>" if css else ""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {n(w)} {n(h)}" '
            f'width="{n(w)}" height="{n(h)}" role="img"><title>{title}</title>{style}{body}</svg>')


def save(name, theme, content):
    ASSETS.mkdir(exist_ok=True)
    path = ASSETS / f"{name}-{theme}.svg"
    path.write_text(content, encoding="utf-8", newline="\n")
    return path
