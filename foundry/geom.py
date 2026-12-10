"""Multi-architecture Skia PathOps & analytical Bezier geometry engine.

Supports genuinely distinct typeface constructions:
- Pure circular/elliptical bowls ("round")
- Flat-sided Eurostile/Microgramma square-screen superellipses ("eurostile")
- Hard 45-degree chamfered octagonal HUD polygons ("octagonal")
- Heavy-bottom teardrop gravity tapering ("gravity" via sh_bot + top_taper)
- Organic hand-bowed casual Bezier stems ("organic_curve")
- Prominent typewriter slab serifs + teardrop ball terminals
- Sharp Didone wedge spurs + optical inktrap cutouts
"""

from __future__ import annotations

import math
from typing import Iterable, Sequence, Tuple
import pathops

Point = Tuple[float, float]


def new_path() -> pathops.Path:
    return pathops.Path()


def union_all(paths: Iterable[pathops.Path]) -> pathops.Path:
    valid = [p for p in paths if p is not None and len(p.verbs) > 0]
    if not valid:
        return pathops.Path()
    if len(valid) == 1:
        return pathops.simplify(valid[0], fix_winding=True)
    out = pathops.Path()
    pathops.union(valid, out.getPen())
    return pathops.simplify(out, fix_winding=True)


def diff(base: pathops.Path, cutout: pathops.Path) -> pathops.Path:
    if cutout is None or len(cutout.verbs) == 0:
        return pathops.simplify(base, fix_winding=True)
    res = pathops.op(base, cutout, pathops.PathOp.DIFFERENCE, fix_winding=True)
    return pathops.simplify(res, fix_winding=True)


def intersect(a: pathops.Path, b: pathops.Path) -> pathops.Path:
    res = pathops.op(a, b, pathops.PathOp.INTERSECTION, fix_winding=True)
    return pathops.simplify(res, fix_winding=True)


def translate(p: pathops.Path, dx: float, dy: float) -> pathops.Path:
    if len(p.verbs) == 0:
        return new_path()
    return p.transform(1.0, 0.0, 0.0, 1.0, dx, dy)


def scale(p: pathops.Path, sx: float, sy: float, cx: float = 0.0, cy: float = 0.0) -> pathops.Path:
    if len(p.verbs) == 0:
        return new_path()
    out = p
    if cx != 0.0 or cy != 0.0:
        out = out.transform(1.0, 0.0, 0.0, 1.0, -cx, -cy)
    out = out.transform(sx, 0.0, 0.0, sy, 0.0, 0.0)
    if cx != 0.0 or cy != 0.0:
        out = out.transform(1.0, 0.0, 0.0, 1.0, cx, cy)
    return out


def mirror_x(p: pathops.Path, cx: float) -> pathops.Path:
    return pathops.simplify(scale(p, -1.0, 1.0, cx, 0.0), fix_winding=True)


def mirror_y(p: pathops.Path, cy: float) -> pathops.Path:
    return pathops.simplify(scale(p, 1.0, -1.0, 0.0, cy), fix_winding=True)


def rotate(p: pathops.Path, deg: float, cx: float = 0.0, cy: float = 0.0) -> pathops.Path:
    if len(p.verbs) == 0:
        return new_path()
    rad = math.radians(deg)
    c, s = math.cos(rad), math.sin(rad)
    out = p
    if cx != 0.0 or cy != 0.0:
        out = out.transform(1.0, 0.0, 0.0, 1.0, -cx, -cy)
    out = out.transform(c, s, -s, c, 0.0, 0.0)
    if cx != 0.0 or cy != 0.0:
        out = out.transform(1.0, 0.0, 0.0, 1.0, cx, cy)
    return out


def shear_italic(p: pathops.Path, slant: float, pivot_y: float = 275.0) -> pathops.Path:
    if slant == 0.0 or len(p.verbs) == 0:
        return p
    return pathops.simplify(p.transform(1.0, 0.0, slant, 1.0, -slant * pivot_y, 0.0), fix_winding=True)


def rect(x0: float, y0: float, x1: float, y1: float) -> pathops.Path:
    xa, xb = min(x0, x1), max(x0, x1)
    ya, yb = min(y0, y1), max(y0, y1)
    if xb - xa <= 1e-4 or yb - ya <= 1e-4:
        return new_path()
    p = pathops.Path()
    p.moveTo(xa, ya)
    p.lineTo(xb, ya)
    p.lineTo(xb, yb)
    p.lineTo(xa, yb)
    p.close()
    return p


def pill_rect(x0: float, y0: float, x1: float, y1: float, r: float | None = None) -> pathops.Path:
    xa, xb = min(x0, x1), max(x0, x1)
    ya, yb = min(y0, y1), max(y0, y1)
    w, h = xb - xa, yb - ya
    if w <= 1e-4 or h <= 1e-4:
        return new_path()
    rad = min(w, h) * 0.49 if r is None else min(r, w * 0.49, h * 0.49)
    return squircle(xa, ya, xb, yb, rx=rad, ry=rad, k=0.55228475)


def polygon(pts: Sequence[Point]) -> pathops.Path:
    p = pathops.Path()
    if len(pts) < 3:
        return p
    p.moveTo(*pts[0])
    for pt in pts[1:]:
        p.lineTo(*pt)
    p.close()
    return pathops.simplify(p, fix_winding=True)


def stem(x_center: float, y0: float, y1: float, width: float, rounded: bool = False) -> pathops.Path:
    if rounded:
        return pill_rect(x_center - width / 2.0, y0, x_center + width / 2.0, y1, r=width * 0.48)
    return rect(x_center - width / 2.0, y0, x_center + width / 2.0, y1)


def bar(x0: float, x1: float, y_center: float, thickness: float, rounded: bool = False) -> pathops.Path:
    if rounded:
        return pill_rect(x0, y_center - thickness / 2.0, x1, y_center + thickness / 2.0, r=thickness * 0.48)
    return rect(x0, y_center - thickness / 2.0, x1, y_center + thickness / 2.0)


def rect_styled(x0: float, y0: float, x1: float, y1: float, rounded: bool = False) -> pathops.Path:
    if rounded:
        xa, xb = min(x0, x1), max(x0, x1)
        ya, yb = min(y0, y1), max(y0, y1)
        return pill_rect(xa, ya, xb, yb, r=min(xb - xa, yb - ya) * 0.48)
    return rect(x0, y0, x1, y1)


def organic_stem(x0: float, y0: float, y1: float, sv: float, bow: float = 14.0) -> pathops.Path:
    """Gently bowed handwritten/casual stem with full rounded pill caps (Veloflux Mono)."""
    cx = x0 + sv * 0.5
    h = y1 - y0
    if h < sv * 1.4:
        return pill_rect(x0, y0, x0 + sv, y1, r=sv * 0.48)
    r = sv * 0.48
    cl = cubic_chain(
        (cx, y0 + r),
        [((cx + bow, y0 + h * 0.35), (cx - bow * 0.45, y0 + h * 0.70), (cx, y1 - r))],
    )
    return stroke_mono(cl, sv, cap=pathops.LineCap.ROUND_CAP, join=pathops.LineJoin.ROUND_JOIN)


def organic_bar(x0: float, x1: float, y_center: float, sh: float, tilt: float = 9.0) -> pathops.Path:
    """Subtle friendly arched/tilted crossbar for casual organic mono (Veloflux Mono)."""
    w = x1 - x0
    r = sh * 0.48
    if w < sh * 1.5:
        return pill_rect(x0, y_center - sh * 0.5, x1, y_center + sh * 0.5, r=r)
    cl = cubic_chain(
        (x0 + r, y_center - tilt * 0.45),
        [((x0 + w * 0.35, y_center + tilt * 0.55), (x0 + w * 0.68, y_center + tilt * 0.35), (x1 - r, y_center + tilt * 0.40))],
    )
    return stroke_mono(cl, sh, cap=pathops.LineCap.ROUND_CAP, join=pathops.LineJoin.ROUND_JOIN)


def gravity_stem(x0: float, y0: float, y1: float, sv: float, bot_mult: float = 1.42, top_mult: float = 0.78) -> pathops.Path:
    """True heavy-bottom teardrop gravity stem tapering smoothly upward (Gravhelm Mono)."""
    cx = x0 + sv * 0.5
    wb = sv * bot_mult * 0.5
    wt = sv * top_mult * 0.5
    h = y1 - y0
    ym = y0 + h * 0.42
    p = pathops.Path()
    p.moveTo(cx - wb, y0)
    p.lineTo(cx + wb, y0)
    p.cubicTo(cx + wb, y0 + h * 0.24, cx + wt, ym, cx + wt, y1)
    p.lineTo(cx - wt, y1)
    p.cubicTo(cx - wt, ym, cx - wb, y0 + h * 0.24, cx - wb, y0)
    p.close()
    return pathops.simplify(p, fix_winding=True)


def diag_bar(
    x0: float,
    y0: float,
    x1: float,
    y1: float,
    width: float,
    flat_caps: str = "horizontal",
) -> pathops.Path:
    dx, dy = x1 - x0, y1 - y0
    length = math.hypot(dx, dy)
    if length < 1e-6:
        return new_path()
    if flat_caps == "horizontal" and abs(dy) > 1e-3:
        hw = width * length / abs(dy)
        return polygon([(x0 - hw / 2.0, y0), (x0 + hw / 2.0, y0), (x1 + hw / 2.0, y1), (x1 - hw / 2.0, y1)])
    elif flat_caps == "vertical" and abs(dx) > 1e-3:
        vh = width * length / abs(dx)
        return polygon([(x0, y0 - vh / 2.0), (x1, y1 - vh / 2.0), (x1, y1 + vh / 2.0), (x0, y0 + vh / 2.0)])
    else:
        nx = -dy / length * (width / 2.0)
        ny = dx / length * (width / 2.0)
        return polygon([(x0 - nx, y0 - ny), (x0 + nx, y0 + ny), (x1 + nx, y1 + ny), (x1 - nx, y1 - ny)])


def squircle(
    x0: float,
    y0: float,
    x1: float,
    y1: float,
    rx: float,
    ry: float | None = None,
    k: float = 0.60,
    r_tl: tuple[float, float] | None = None,
    r_tr: tuple[float, float] | None = None,
    r_br: tuple[float, float] | None = None,
    r_bl: tuple[float, float] | None = None,
) -> pathops.Path:
    if ry is None:
        ry = rx
    w, h = x1 - x0, y1 - y0
    if w <= 0 or h <= 0:
        return new_path()

    def clamp_r(pair: tuple[float, float] | None) -> tuple[float, float]:
        crx, cry = pair if pair is not None else (rx, ry)
        return (min(max(crx, 0.0), w / 2.0), min(max(cry, 0.0), h / 2.0))

    bl_x, bl_y = clamp_r(r_bl)
    br_x, br_y = clamp_r(r_br)
    tr_x, tr_y = clamp_r(r_tr)
    tl_x, tl_y = clamp_r(r_tl)

    p = pathops.Path()
    p.moveTo(x0 + bl_x, y0)
    if x1 - br_x > x0 + bl_x + 1e-4:
        p.lineTo(x1 - br_x, y0)
    if br_x > 1e-4 or br_y > 1e-4:
        p.cubicTo(x1 - br_x * (1.0 - k), y0, x1, y0 + br_y * (1.0 - k), x1, y0 + br_y)
    if y1 - tr_y > y0 + br_y + 1e-4:
        p.lineTo(x1, y1 - tr_y)
    if tr_x > 1e-4 or tr_y > 1e-4:
        p.cubicTo(x1, y1 - tr_y * (1.0 - k), x1 - tr_x * (1.0 - k), y1, x1 - tr_x, y1)
    if x0 + tl_x < x1 - tr_x - 1e-4:
        p.lineTo(x0 + tl_x, y1)
    if tl_x > 1e-4 or tl_y > 1e-4:
        p.cubicTo(x0 + tl_x * (1.0 - k), y1, x0, y1 - tl_y * (1.0 - k), x0, y1 - tl_y)
    if y0 + bl_y < y1 - tl_y - 1e-4:
        p.lineTo(x0, y0 + bl_y)
    if bl_x > 1e-4 or bl_y > 1e-4:
        p.cubicTo(x0, y0 + bl_y * (1.0 - k), x0 + bl_x * (1.0 - k), y0, x0 + bl_x, y0)
    p.close()
    return p


def chamfer_box(
    x0: float,
    y0: float,
    x1: float,
    y1: float,
    rx: float,
    ry: float | None = None,
    r_tl: tuple[float, float] | None = None,
    r_tr: tuple[float, float] | None = None,
    r_br: tuple[float, float] | None = None,
    r_bl: tuple[float, float] | None = None,
) -> pathops.Path:
    """True 45-degree beveled octagonal polygon box (Voidframe Mono)."""
    if ry is None:
        ry = rx
    w, h = x1 - x0, y1 - y0
    if w <= 0 or h <= 0:
        return new_path()

    def clamp_c(pair: tuple[float, float] | None) -> tuple[float, float]:
        crx, cry = pair if pair is not None else (rx, ry)
        c = min(max(crx, 0.0) * 0.72, max(cry, 0.0) * 0.72, w * 0.44, h * 0.44)
        return (c, c)

    bl_x, bl_y = clamp_c(r_bl)
    br_x, br_y = clamp_c(r_br)
    tr_x, tr_y = clamp_c(r_tr)
    tl_x, tl_y = clamp_c(r_tl)

    pts: list[Point] = [
        (x0 + bl_x, y0), (x1 - br_x, y0), (x1, y0 + br_y), (x1, y1 - tr_y),
        (x1 - tr_x, y1), (x0 + tl_x, y1), (x0, y1 - tl_y), (x0, y0 + bl_y),
    ]
    clean: list[Point] = []
    for pt in pts:
        if not clean or math.hypot(pt[0] - clean[-1][0], pt[1] - clean[-1][1]) > 1e-3:
            clean.append(pt)
    if len(clean) >= 2 and math.hypot(clean[0][0] - clean[-1][0], clean[0][1] - clean[-1][1]) <= 1e-3:
        clean.pop()
    return polygon(clean)


def gravity_pear_box(
    x0: float,
    y0: float,
    x1: float,
    y1: float,
    rx: float,
    ry: float | None = None,
    r_tl: tuple[float, float] | None = None,
    r_tr: tuple[float, float] | None = None,
    r_br: tuple[float, float] | None = None,
    r_bl: tuple[float, float] | None = None,
) -> pathops.Path:
    """Pear-shaped teardrop gravity bowl: slightly narrower crown, wider fuller weighted base (Gravhelm)."""
    w, h = x1 - x0, y1 - y0
    if w <= 0 or h <= 0:
        return new_path()
    # Slight top pinch on rounded sides (never pinches flat stem joins where r==0)
    pinch_l = 0.0 if (r_tl == (0, 0) and r_bl == (0, 0)) else min(w * 0.075, 28.0)
    pinch_r = 0.0 if (r_tr == (0, 0) and r_br == (0, 0)) else min(w * 0.075, 28.0)
    if ry is None:
        ry = rx
    # Build smooth pear contour with wider bottom belly and lighter narrower top
    base_box = squircle(x0, y0, x1, y1, rx=rx, ry=ry, k=0.58, r_tl=r_tl, r_tr=r_tr, r_br=r_br, r_bl=r_bl)
    if pinch_l == 0.0 and pinch_r == 0.0:
        return base_box
    # Smoothly flare bottom + taper top via clean union of lower full-width squircle and upper slightly narrower squircle
    ym = y0 + h * 0.44
    lower = squircle(x0, y0, x1, ym + ry * 0.65, rx=rx, ry=ry * 0.92, k=0.60, r_tl=(rx * 0.9, ry * 0.8), r_tr=(rx * 0.9, ry * 0.8), r_br=r_br, r_bl=r_bl)
    upper = squircle(x0 + pinch_l, ym - ry * 0.35, x1 - pinch_r, y1, rx=max(rx - (pinch_l + pinch_r) * 0.4, 24.0), ry=ry, k=0.55, r_tl=r_tl, r_tr=r_tr, r_br=(rx * 0.8, ry * 0.7), r_bl=(rx * 0.8, ry * 0.7))
    return union_all([lower, upper])


def bowl_box(
    x0: float,
    y0: float,
    x1: float,
    y1: float,
    rx: float,
    ry: float | None = None,
    k: float = 0.60,
    bowl_style: str = "squircle",
    r_tl: tuple[float, float] | None = None,
    r_tr: tuple[float, float] | None = None,
    r_br: tuple[float, float] | None = None,
    r_bl: tuple[float, float] | None = None,
) -> pathops.Path:
    w, h = x1 - x0, y1 - y0
    if ry is None:
        ry = rx
    if bowl_style == "octagonal":
        return chamfer_box(x0, y0, x1, y1, rx, ry, r_tl=r_tl, r_tr=r_tr, r_br=r_br, r_bl=r_bl)
    elif bowl_style == "gravity":
        return gravity_pear_box(x0, y0, x1, y1, rx, ry, r_tl=r_tl, r_tr=r_tr, r_br=r_br, r_bl=r_bl)
    elif bowl_style == "round":
        rrx = min(w * 0.50, rx * 1.38)
        rry = min(h * 0.495, ry * 1.48)
        return squircle(x0, y0, x1, y1, rx=rrx, ry=rry, k=0.55228475, r_tl=r_tl, r_tr=r_tr, r_br=r_br, r_bl=r_bl)
    elif bowl_style == "eurostile":
        erx = min(w * 0.26, rx * 0.54)
        ery = min(h * 0.25, ry * 0.52)
        return squircle(x0, y0, x1, y1, rx=erx, ry=ery, k=0.80, r_tl=r_tl, r_tr=r_tr, r_br=r_br, r_bl=r_bl)
    return squircle(x0, y0, x1, y1, rx, ry, k=k, r_tl=r_tl, r_tr=r_tr, r_br=r_br, r_bl=r_bl)


def oval_ring(
    x0: float,
    y0: float,
    x1: float,
    y1: float,
    sv: float,
    sh: float,
    rx: float | None = None,
    ry: float | None = None,
    k: float = 0.60,
    bowl_style: str = "squircle",
    sh_bot: float | None = None,
    sh_top: float | None = None,
) -> pathops.Path:
    w, h = x1 - x0, y1 - y0
    if rx is None:
        rx = w * 0.48
    if ry is None:
        ry = min(h * 0.40, rx * 1.12)
    sb = sh if sh_bot is None else sh_bot
    st = sh if sh_top is None else sh_top

    outer = bowl_box(x0, y0, x1, y1, rx=rx, ry=ry, k=k, bowl_style=bowl_style)
    if bowl_style == "octagonal":
        c_out = min(rx * 0.72, ry * 0.72, w * 0.44, h * 0.44)
        c_in = max(c_out - (sv + sh) * 0.24, 14.0)
        inner = chamfer_box(x0 + sv, y0 + sb, x1 - sv, y1 - st, rx=c_in / 0.72, ry=c_in / 0.72)
    elif bowl_style == "gravity":
        # OpenDyslexic-style pear counter shifted noticeably upward so bottom is dramatically heavy!
        sv_top = sv * 0.80
        pinch = min(w * 0.055, 22.0)
        irx = max(rx - sv * 0.90, 18.0)
        iry_t = max(ry - st * 0.92, 18.0)
        iry_b = max(ry - sb * 0.85, 16.0)
        inner = squircle(
            x0 + sv_top + pinch * 0.45, y0 + sb, x1 - sv_top - pinch * 0.45, y1 - st,
            rx=irx, ry=iry_t, k=0.56,
            r_bl=(irx, iry_b), r_br=(irx, iry_b),
            r_tl=(irx, iry_t), r_tr=(irx, iry_t),
        )
    elif bowl_style == "round":
        iw, ih = max(w - 2.0 * sv, 24.0), max(h - sb - st, 24.0)
        irx, iry = iw * 0.50, ih * 0.495
        inner = squircle(x0 + sv, y0 + sb, x1 - sv, y1 - st, rx=irx, ry=iry, k=0.55228475)
    elif bowl_style == "eurostile":
        erx = min(w * 0.26, rx * 0.54)
        ery = min(h * 0.25, ry * 0.52)
        irx = max(erx - sv * 0.72, 10.0)
        iry_t = max(ery - st * 0.72, 10.0)
        iry_b = max(ery - sb * 0.72, 10.0)
        inner = squircle(
            x0 + sv, y0 + sb, x1 - sv, y1 - st,
            rx=irx, ry=iry_t, k=0.76,
            r_bl=(irx, iry_b), r_br=(irx, iry_b),
            r_tl=(irx, iry_t), r_tr=(irx, iry_t),
        )
    else:
        irx = max(rx - sv * 0.94, 16.0)
        iry_t = max(ry - st * 0.94, 16.0)
        iry_b = max(ry - sb * 0.94, 16.0)
        inner = squircle(
            x0 + sv, y0 + sb, x1 - sv, y1 - st,
            rx=irx, ry=iry_t, k=k * 0.94,
            r_bl=(irx, iry_b), r_br=(irx, iry_b),
            r_tl=(irx, iry_t), r_tr=(irx, iry_t),
        )
    return diff(outer, inner)


def circle(cx: float, cy: float, r: float, k: float = 0.55228475) -> pathops.Path:
    return squircle(cx - r, cy - r, cx + r, cy + r, rx=r, ry=r, k=k)


def dot_styled(cx: float, cy: float, diameter: float, style: str = "circle") -> pathops.Path:
    r = diameter * 0.50
    if style == "round_soft":
        return circle(cx, cy, r * 1.06)
    elif style == "diamond":
        dr = r * 1.22
        return polygon([(cx, cy + dr), (cx + dr, cy), (cx, cy - dr), (cx - dr, cy)])
    elif style == "octagon":
        return chamfer_box(cx - r * 1.04, cy - r * 1.04, cx + r * 1.04, cy + r * 1.04, rx=r * 0.85, ry=r * 0.85)
    elif style == "square":
        sr = r * 0.94
        return squircle(cx - sr, cy - sr, cx + sr, cy + sr, rx=sr * 0.24, ry=sr * 0.24, k=0.75)
    elif style == "pill":
        rx, ry = r * 0.84, r * 1.18
        return squircle(cx - rx, cy - ry, cx + rx, cy + ry, rx=rx * 0.92, ry=rx * 0.92, k=0.58)
    elif style == "lozenge":
        rx, ry = r * 0.92, r * 1.28
        return polygon([(cx, cy + ry), (cx + rx, cy), (cx, cy - ry), (cx - rx, cy)])
    return circle(cx, cy, r)


def stroke_aniso(
    centerline: pathops.Path,
    sv: float,
    sh: float,
    cap: pathops.LineCap = pathops.LineCap.BUTT_CAP,
    join: pathops.LineJoin = pathops.LineJoin.ROUND_JOIN,
    miter_limit: float = 4.0,
) -> pathops.Path:
    if len(centerline.verbs) == 0:
        return new_path()
    ratio = sv / sh
    work = centerline.transform(1.0, 0.0, 0.0, ratio, 0.0, 0.0)
    work.stroke(sv, cap, join, miter_limit)
    work.convertConicsToQuads()
    work = work.transform(1.0, 0.0, 0.0, 1.0 / ratio, 0.0, 0.0)
    return pathops.simplify(work, fix_winding=True)


def stroke_mono(
    centerline: pathops.Path,
    width: float,
    cap: pathops.LineCap = pathops.LineCap.BUTT_CAP,
    join: pathops.LineJoin = pathops.LineJoin.MITER_JOIN,
    miter_limit: float = 4.0,
) -> pathops.Path:
    if len(centerline.verbs) == 0:
        return new_path()
    work = pathops.Path()
    centerline.draw(work.getPen())
    work.stroke(width, cap, join, miter_limit)
    work.convertConicsToQuads()
    return pathops.simplify(work, fix_winding=True)


def cubic_chain(start: Point, segments: Sequence[tuple[Point, Point, Point]]) -> pathops.Path:
    p = pathops.Path()
    p.moveTo(*start)
    for c1, c2, end in segments:
        p.cubicTo(c1[0], c1[1], c2[0], c2[1], end[0], end[1])
    return p


def polyline(pts: Sequence[Point], close: bool = False) -> pathops.Path:
    p = pathops.Path()
    if not pts:
        return p
    p.moveTo(*pts[0])
    for pt in pts[1:]:
        p.lineTo(*pt)
    if close:
        p.close()
    return p


def arch_top_right(
    x_left: float,
    x_right: float,
    y_bot: float,
    y_top: float,
    sv: float,
    sh: float,
    rx: float,
    ry: float,
    k: float = 0.60,
    join_drop: float = 44.0,
    bowl_style: str = "squircle",
) -> pathops.Path:
    w = x_right - x_left
    h = y_top - y_bot
    if bowl_style == "round":
        rrx = min(w * 0.50, rx * 1.32)
        rry = min(h * 0.48, ry * 1.28)
        outer = squircle(x_left, y_bot, x_right, y_top, rx=rrx, ry=rry, k=0.55228475, r_bl=(0, 0), r_br=(0, 0), r_tl=(rrx * 0.92, rry * 0.96), r_tr=(rrx, rry))
        irx = max(rrx - sv * 0.94, 16.0)
        iry = max(rry - sh * 0.94, 16.0)
        inner = squircle(x_left + sv, y_bot - 40.0, x_right - sv, y_top - sh, rx=irx, ry=iry, k=0.55228475, r_bl=(0, 0), r_br=(0, 0), r_tl=(irx * 0.92, iry * 0.95), r_tr=(irx, iry))
    elif bowl_style == "eurostile":
        erx = min(w * 0.30, rx * 0.62)
        ery = min(h * 0.28, ry * 0.60)
        outer = squircle(x_left, y_bot, x_right, y_top, rx=erx, ry=ery, k=0.78, r_bl=(0, 0), r_br=(0, 0), r_tl=(erx * 0.88, ery * 0.94), r_tr=(erx, ery))
        irx = max(erx - sv * 0.78, 12.0)
        iry = max(ery - sh * 0.78, 12.0)
        inner = squircle(x_left + sv, y_bot - 40.0, x_right - sv, y_top - sh, rx=irx, ry=iry, k=0.72, r_bl=(0, 0), r_br=(0, 0), r_tl=(irx * 0.88, iry * 0.94), r_tr=(irx, iry))
    elif bowl_style == "octagonal":
        outer = chamfer_box(x_left, y_bot, x_right, y_top, rx=rx, ry=ry, r_bl=(0, 0), r_br=(0, 0), r_tl=(rx * 0.90, ry * 0.96), r_tr=(rx, ry))
        c_out = min(rx * 0.72, ry * 0.72, w * 0.44, h * 0.44)
        c_in = max(c_out - (sv + sh) * 0.24, 14.0) / 0.72
        inner = chamfer_box(x_left + sv, y_bot - 40.0, x_right - sv, y_top - sh, rx=c_in, ry=c_in, r_bl=(0, 0), r_br=(0, 0), r_tl=(c_in * 0.88, c_in * 0.88), r_tr=(c_in, c_in))
    else:
        outer = squircle(x_left, y_bot, x_right, y_top, rx=rx, ry=ry, k=k, r_bl=(0, 0), r_br=(0, 0), r_tl=(rx * 0.90, ry * 0.96), r_tr=(rx, ry))
        irx = max(rx - sv * 0.95, 16.0)
        iry = max(ry - sh * 0.95, 16.0)
        inner = squircle(x_left + sv, y_bot - 40.0, x_right - sv, y_top - sh, rx=irx, ry=iry, k=k * 0.94, r_bl=(0, 0), r_br=(0, 0), r_tl=(irx * 0.90, iry * 0.95), r_tr=(irx, iry))
    arch = diff(outer, inner)
    cut_left = rect(x_left - 20.0, y_bot - 50.0, x_left + sv * 0.92, y_top - ry - join_drop)
    return diff(arch, cut_left)


def slab_foot(x_left: float, x_right: float, y: float, sh: float, ext_l: float, ext_r: float, top: bool = False, soft: bool = False) -> pathops.Path:
    h = sh * 0.88
    if top:
        return pill_rect(x_left - ext_l, y - h, x_right + ext_r, y, r=h * 0.46) if soft else rect(x_left - ext_l, y - h, x_right + ext_r, y)
    return pill_rect(x_left - ext_l, y, x_right + ext_r, y + h, r=h * 0.46) if soft else rect(x_left - ext_l, y, x_right + ext_r, y + h)


def wedge_spur(x_left: float, y_top: float, sv: float, sh: float, ext: float = 54.0) -> pathops.Path:
    """Sharp triangular Didone/chiseled wedge spur on top-left of stems (Pyrelith Mono)."""
    return polygon([
        (x_left - ext, y_top - sh * 0.25),
        (x_left + sv * 0.35, y_top),
        (x_left + sv * 0.35, y_top - sh * 1.45),
    ])


def inktrap_wedge(cx: float, cy: float, w: float, h: float, pointing_up: bool = True) -> pathops.Path:
    if pointing_up:
        return polygon([(cx - w * 0.5, cy), (cx + w * 0.5, cy), (cx, cy + h)])
    return polygon([(cx - w * 0.5, cy), (cx + w * 0.5, cy), (cx, cy - h)])
