"""ASCII punctuation, math/coding symbols, arrows, and Latin-1 diacritics for all 6 profiles."""

from __future__ import annotations

import math
import pathops
from .profiles import StyleConfig
from . import geom as G

OP_Y = 335.0


def _cap_style(s: StyleConfig) -> pathops.LineCap:
    return pathops.LineCap.ROUND_CAP if s.profile.rounded_caps else pathops.LineCap.BUTT_CAP


def _finish(p: pathops.Path, s: StyleConfig, allow_italic: bool = True) -> pathops.Path:
    p = pathops.simplify(p, fix_winding=True)
    if allow_italic and s.is_italic:
        p = G.shear_italic(p, s.slant, pivot_y=s.x_height * 0.5)
    return p


def build_notdef(s: StyleConfig) -> pathops.Path:
    L, R = s.left, s.right
    cap = s.cap_height
    t = s.hair * 0.85
    frame = G.diff(G.rect(L, 0.0, R, cap), G.rect(L + t, t, R - t, cap - t))
    d1 = G.diag_bar(L + t, t, R - t, cap - t, t * 0.75, "perp")
    d2 = G.diag_bar(L + t, cap - t, R - t, t, t * 0.75, "perp")
    return G.intersect(G.union_all([frame, d1, d2]), G.rect(L, 0.0, R, cap))


def build_exclam(s: StyleConfig) -> pathops.Path:
    mx, sv = s.mid_x, s.sv
    dot_d = sv * 1.44 * s.profile.punct_scale
    dot_p = G.dot_styled(mx, dot_d * 0.5 - 4.0, dot_d, s.profile.dot_style)
    if s.profile.rounded_caps:
        stem_p = G.stem(mx, dot_d + 92.0, s.cap_height, sv * 0.96, rounded=True)
    else:
        stem_p = G.polygon([
            (mx - sv * 0.52, s.cap_height),
            (mx + sv * 0.52, s.cap_height),
            (mx + sv * 0.42, dot_d + 92.0),
            (mx - sv * 0.42, dot_d + 92.0),
        ])
    return _finish(G.union_all([stem_p, dot_p]), s)


def build_quotedbl(s: StyleConfig) -> pathops.Path:
    mx, cap = s.mid_x, s.cap_height
    w = s.sv * 0.90
    gap = 92.0 * s.wx
    parts = [
        G.stem(mx + dx, cap - 242.0, cap + 10.0, w, rounded=True)
        if s.profile.rounded_caps
        else G.polygon([
            (mx + dx - w * 0.50, cap + 10.0), (mx + dx + w * 0.50, cap + 10.0),
            (mx + dx + w * 0.36, cap - 242.0), (mx + dx - w * 0.36, cap - 242.0),
        ])
        for dx in (-gap, gap)
    ]
    return _finish(G.union_all(parts), s)


def build_quotesingle(s: StyleConfig) -> pathops.Path:
    mx, cap = s.mid_x, s.cap_height
    w = s.sv * 0.94
    if s.profile.rounded_caps:
        return _finish(G.stem(mx, cap - 246.0, cap + 10.0, w, rounded=True), s)
    return _finish(G.polygon([
        (mx - w * 0.52, cap + 10.0), (mx + w * 0.52, cap + 10.0),
        (mx + w * 0.36, cap - 246.0), (mx - w * 0.36, cap - 246.0),
    ]), s)


def build_numbersign(s: StyleConfig) -> pathops.Path:
    L = s.wide_bearing + 10.0 * s.wx
    R = s.advance - L
    mx, cap = s.mid_x, s.cap_height
    sv, sh = s.sv * 0.88, s.sh * 0.92
    dx, sep = 34.0 * s.wx, 96.0 * s.wx
    rd = s.profile.rounded_caps
    return _finish(G.union_all([
        G.diag_bar(mx - sep - dx, 18.0, mx - sep + dx, cap - 18.0, sv, "horizontal"),
        G.diag_bar(mx + sep - dx, 18.0, mx + sep + dx, cap - 18.0, sv, "horizontal"),
        G.bar(L + 10.0 * s.wx, R, cap * 0.65, sh, rounded=rd),
        G.bar(L, R - 10.0 * s.wx, cap * 0.34, sh, rounded=rd),
    ]), s)


def build_dollar(s: StyleConfig) -> pathops.Path:
    L, R = s.left + 8.0 * s.wx, s.right - 8.0 * s.wx
    mx, cap, ov = s.mid_x, s.cap_height, s.overshoot
    sv, sh = s.sv * 0.94, s.sh * 0.94
    y_top, y_bot = cap - 22.0, 22.0
    mid_y = cap * 0.50
    top_c, bot_c = y_top + ov - sh * 0.5, y_bot - ov + sh * 0.5
    xl, xr = L + sv * 0.5, R - sv * 0.5
    dx = 128.0 * s.wx
    cl = G.cubic_chain(
        (xr - 8.0 * s.wx, y_top - 128.0),
        [
            ((xr - 8.0 * s.wx, top_c - 6.0), (mx + dx, top_c), (mx - 4.0 * s.wx, top_c)),
            ((mx - dx, top_c), (xl + 10.0 * s.wx, top_c - 10.0), (xl + 10.0 * s.wx, mid_y + 124.0)),
            ((xl + 10.0 * s.wx, mid_y + 26.0), (xl + 46.0 * s.wx, mid_y + 12.0), (mx + 4.0 * s.wx, mid_y)),
            ((xr - 46.0 * s.wx, mid_y - 14.0), (xr, mid_y - 32.0), (xr, bot_c + 128.0)),
            ((xr, bot_c + 10.0), (mx + dx * 1.04, bot_c), (mx + 2.0 * s.wx, bot_c)),
            ((mx - dx * 1.04, bot_c), (xl, bot_c + 10.0), (xl, y_bot + 144.0)),
        ],
    )
    return _finish(G.union_all([
        G.stroke_aniso(cl, sv, sh, cap=_cap_style(s)),
        G.stem(mx, -88.0, cap + 88.0, s.hair * 1.05, rounded=s.profile.rounded_caps),
    ]), s)


def build_percent(s: StyleConfig) -> pathops.Path:
    L = s.wide_bearing + 6.0 * s.wx
    R = s.advance - L
    cap = s.cap_height
    t = s.hair * 1.08
    slash = G.diag_bar(L + 44.0 * s.wx, -10.0, R - 44.0 * s.wx, cap + 10.0, t, "horizontal")
    r_out = 102.0 * min(1.0, s.wx * 1.05)
    rsv, rsh = s.sv * 0.78, s.sh * 0.78
    octa = s.profile.is_octagonal
    tl = G.oval_ring(L, cap - 2.0 * r_out, L + 2.0 * r_out, cap, rsv, rsh, rx=r_out * 0.90, ry=r_out * 0.90, k=s.super_k, octagonal=octa)
    br = G.oval_ring(R - 2.0 * r_out, 0.0, R, 2.0 * r_out, rsv, rsh, rx=r_out * 0.90, ry=r_out * 0.90, k=s.super_k, octagonal=octa)
    return _finish(G.union_all([slash, tl, br]), s)


def build_ampersand(s: StyleConfig) -> pathops.Path:
    L = s.wide_bearing + 6.0 * s.wx
    R = s.advance - L
    cap, ov = s.cap_height, s.overshoot
    sv, sh = s.sv * 0.92, s.sh * 0.90
    top_y, bot_y = cap + ov - sh * 0.5, -ov + sh * 0.5
    w = R - L
    cl = G.cubic_chain(
        (R - 20.0 * s.wx, 0.0),
        [
            ((R - w * 0.22, 125.0), (L + w * 0.21, 396.0), (L + w * 0.19, 566.0)),
            ((L + w * 0.19, top_y - 10.0), (L + w * 0.33, top_y), (L + w * 0.44, top_y)),
            ((L + w * 0.58, top_y), (L + w * 0.68, top_y - 16.0), (L + w * 0.68, 560.0)),
            ((L + w * 0.68, 456.0), (L + w * 0.46, 400.0), (L + w * 0.33, 346.0)),
            ((L + w * 0.11, 265.0), (L + sv * 0.5, 224.0), (L + sv * 0.5, 165.0)),
            ((L + sv * 0.5, bot_y + 14.0), (L + w * 0.17, bot_y), (L + w * 0.39, bot_y)),
            ((L + w * 0.63, bot_y), (R - w * 0.18, 95.0), (R - 24.0 * s.wx, 326.0)),
        ],
    )
    return _finish(G.intersect(G.stroke_aniso(cl, sv, sh, cap=_cap_style(s)), G.rect(L - 20.0, -ov - 10.0, R + 20.0, cap + ov + 10.0)), s)


def build_parenleft(s: StyleConfig) -> pathops.Path:
    mx = s.mid_x
    y_top, y_bot = 775.0, -175.0
    mid_y = (y_top + y_bot) * 0.5
    sv, sh = s.sv * 0.94, s.sh * 0.94
    if s.profile.brace_style == "chamfer":
        pts = [(mx + 115.0 * s.wx, y_top), (mx - 95.0 * s.wx, y_top - 220.0), (mx - 95.0 * s.wx, y_bot + 220.0), (mx + 115.0 * s.wx, y_bot)]
        return _finish(G.stroke_aniso(G.polyline(pts), sv, sh, cap=pathops.LineCap.BUTT_CAP, join=pathops.LineJoin.MITER_JOIN), s)
    cl = G.cubic_chain(
        (mx + 124.0 * s.wx, y_top),
        [
            ((mx - 48.0 * s.wx, y_top - 135.0), (mx - 104.0 * s.wx, mid_y + 188.0), (mx - 104.0 * s.wx, mid_y)),
            ((mx - 104.0 * s.wx, mid_y - 188.0), (mx - 48.0 * s.wx, y_bot + 135.0), (mx + 124.0 * s.wx, y_bot)),
        ],
    )
    return _finish(G.stroke_aniso(cl, sv, sh, cap=_cap_style(s)), s)


def build_parenright(s: StyleConfig) -> pathops.Path:
    return _finish(G.mirror_x(G.shear_italic(build_parenleft(s), -s.slant, pivot_y=s.x_height * 0.5) if s.is_italic else build_parenleft(s), s.mid_x), s)


def build_bracketleft(s: StyleConfig) -> pathops.Path:
    x0, x1 = s.mid_x - 104.0 * s.wx, s.mid_x + 122.0 * s.wx
    y_top, y_bot = 770.0, -170.0
    sv, sh = s.sv * 0.95, s.sh * 0.96
    rd = s.profile.rounded_caps
    return _finish(G.union_all([
        G.rect_styled(x0, y_bot, x0 + sv, y_top, rounded=rd),
        G.rect_styled(x0, y_top - sh, x1, y_top, rounded=rd),
        G.rect_styled(x0, y_bot, x1, y_bot + sh, rounded=rd),
    ]), s)


def build_bracketright(s: StyleConfig) -> pathops.Path:
    x0, x1 = s.mid_x - 122.0 * s.wx, s.mid_x + 104.0 * s.wx
    y_top, y_bot = 770.0, -170.0
    sv, sh = s.sv * 0.95, s.sh * 0.96
    rd = s.profile.rounded_caps
    return _finish(G.union_all([
        G.rect_styled(x1 - sv, y_bot, x1, y_top, rounded=rd),
        G.rect_styled(x0, y_top - sh, x1, y_top, rounded=rd),
        G.rect_styled(x0, y_bot, x1, y_bot + sh, rounded=rd),
    ]), s)


def build_braceleft(s: StyleConfig) -> pathops.Path:
    mx = s.mid_x
    y_top, y_bot = 770.0, -170.0
    mid_y = (y_top + y_bot) * 0.5
    sv, sh = s.sv * 0.90, s.sh * 0.90
    xr, xm, xl = mx + 126.0 * s.wx, mx - 18.0 * s.wx, mx - 142.0 * s.wx
    if s.profile.brace_style == "chamfer":
        # Architectural 45-deg sci-fi HUD brace (Voidframe)
        pts = [
            (xr, y_top - sh * 0.45),
            (xm + 56.0 * s.wx, y_top - sh * 0.45),
            (xm, y_top - 78.0),
            (xm, mid_y + 84.0),
            (xl, mid_y),
        ]
        top_half = G.stroke_aniso(G.polyline(pts), sv, sh, cap=pathops.LineCap.BUTT_CAP, join=pathops.LineJoin.MITER_JOIN)
        return _finish(G.union_all([top_half, G.mirror_y(top_half, mid_y)]), s)
    elif s.profile.brace_style == "sharp":
        pts = [
            (xr, y_top - sh * 0.45),
            (xm + 28.0 * s.wx, y_top - sh * 0.45),
            (xm, y_top - 48.0),
            (xm, mid_y + 58.0),
            (xl, mid_y),
        ]
        top_half = G.stroke_aniso(G.polyline(pts), sv, sh, cap=pathops.LineCap.BUTT_CAP, join=pathops.LineJoin.MITER_JOIN)
        return _finish(G.union_all([top_half, G.mirror_y(top_half, mid_y)]), s)

    cl = G.cubic_chain(
        (xr, y_top - sh * 0.45),
        [
            ((xm + 12.0 * s.wx, y_top - sh * 0.45), (xm, y_top - 30.0), (xm, y_top - 122.0)),
            ((xm, mid_y + 120.0), (xm, mid_y + 120.0), (xm, mid_y + 104.0)),
            ((xm, mid_y + 20.0), (xm - 34.0 * s.wx, mid_y), (xl, mid_y)),
        ],
    )
    top_half = G.stroke_aniso(cl, sv, sh, cap=_cap_style(s))
    return _finish(G.union_all([top_half, G.mirror_y(top_half, mid_y)]), s)


def build_braceright(s: StyleConfig) -> pathops.Path:
    raw = G.shear_italic(build_braceleft(s), -s.slant, pivot_y=s.x_height * 0.5) if s.is_italic else build_braceleft(s)
    return _finish(G.mirror_x(raw, s.mid_x), s)


def build_asterisk(s: StyleConfig, cy: float = 540.0, radius: float = 190.0) -> pathops.Path:
    mx = s.mid_x
    r = radius * min(1.0, s.wx * 1.04)
    w = s.sh * 0.88
    n = s.profile.asterisk_points
    step = 360.0 / n
    arms = []
    for k in range(n):
        ang = math.radians(k * step + 90.0)
        ex, ey = mx + math.cos(ang) * r, cy + math.sin(ang) * r
        if s.profile.rounded_caps:
            arms.append(G.stroke_mono(G.polyline([(mx, cy), (ex, ey)]), w, cap=pathops.LineCap.ROUND_CAP))
        else:
            arms.append(G.diag_bar(mx, cy, ex, ey, w, "perp"))
    return _finish(G.union_all(arms), s)


def build_plus(s: StyleConfig) -> pathops.Path:
    mx, arm, t = s.mid_x, 212.0 * min(1.0, s.wx * 1.04), s.sh * 1.00
    rd = s.profile.rounded_caps
    return _finish(G.union_all([G.bar(mx - arm, mx + arm, OP_Y, t, rounded=rd), G.stem(mx, OP_Y - arm, OP_Y + arm, t, rounded=rd)]), s)


def build_hyphen(s: StyleConfig) -> pathops.Path:
    mx, arm = s.mid_x, 200.0 * s.wx
    return _finish(G.bar(mx - arm, mx + arm, OP_Y, s.sh * 1.00, rounded=s.profile.rounded_caps), s)


def build_endash(s: StyleConfig) -> pathops.Path:
    return _finish(G.bar(s.wide_bearing + 4.0 * s.wx, s.advance - (s.wide_bearing + 4.0 * s.wx), OP_Y, s.sh * 0.96, rounded=s.profile.rounded_caps), s)


def build_emdash(s: StyleConfig) -> pathops.Path:
    return _finish(G.bar(12.0, s.advance - 12.0, OP_Y, s.sh * 0.96, rounded=s.profile.rounded_caps), s)


def build_equal(s: StyleConfig) -> pathops.Path:
    mx, arm, gap, t = s.mid_x, 212.0 * s.wx, 94.0, s.sh * 1.00
    rd = s.profile.rounded_caps
    return _finish(G.union_all([G.bar(mx - arm, mx + arm, OP_Y + gap, t, rounded=rd), G.bar(mx - arm, mx + arm, OP_Y - gap, t, rounded=rd)]), s)


def build_less(s: StyleConfig) -> pathops.Path:
    L, R = s.left + 8.0 * s.wx, s.right - 8.0 * s.wx
    cl = G.polyline([(R, OP_Y + 206.0), (L + 20.0 * s.wx, OP_Y), (R, OP_Y - 206.0)])
    join = pathops.LineJoin.ROUND_JOIN if s.profile.rounded_caps else pathops.LineJoin.MITER_JOIN
    return _finish(G.stroke_mono(cl, s.sh * 1.00, cap=_cap_style(s), join=join, miter_limit=6.0), s)


def build_greater(s: StyleConfig) -> pathops.Path:
    L, R = s.left + 8.0 * s.wx, s.right - 8.0 * s.wx
    cl = G.polyline([(L, OP_Y + 206.0), (R - 20.0 * s.wx, OP_Y), (L, OP_Y - 206.0)])
    join = pathops.LineJoin.ROUND_JOIN if s.profile.rounded_caps else pathops.LineJoin.MITER_JOIN
    return _finish(G.stroke_mono(cl, s.sh * 1.00, cap=_cap_style(s), join=join, miter_limit=6.0), s)


def build_period(s: StyleConfig) -> pathops.Path:
    d = s.sv * 1.54 * s.profile.punct_scale
    return _finish(G.dot_styled(s.mid_x, d * 0.5 - 6.0, d, s.profile.dot_style), s)


def build_comma(s: StyleConfig) -> pathops.Path:
    mx, d = s.mid_x, s.sv * 1.48 * s.profile.punct_scale
    head = G.dot_styled(mx + 6.0 * s.wx, d * 0.5 - 6.0, d, s.profile.dot_style)
    tail = G.polygon([
        (mx + 6.0 * s.wx + d * 0.40, d * 0.50), (mx + 6.0 * s.wx + d * 0.40, 8.0),
        (mx - 42.0 * s.wx, -166.0), (mx - 100.0 * s.wx, -148.0), (mx - 12.0 * s.wx, 22.0),
    ])
    return _finish(G.union_all([head, tail]), s)


def build_colon(s: StyleConfig) -> pathops.Path:
    mx, d = s.mid_x, s.sv * 1.48 * s.profile.punct_scale
    return _finish(G.union_all([
        G.dot_styled(mx, d * 0.5 - 6.0, d, s.profile.dot_style),
        G.dot_styled(mx, s.x_height - d * 0.5 + 4.0, d, s.profile.dot_style),
    ]), s)


def build_semicolon(s: StyleConfig) -> pathops.Path:
    mx, d = s.mid_x, s.sv * 1.48 * s.profile.punct_scale
    top_dot = G.dot_styled(mx + 4.0 * s.wx, s.x_height - d * 0.5 + 4.0, d, s.profile.dot_style)
    head = G.dot_styled(mx + 6.0 * s.wx, d * 0.5 - 6.0, d, s.profile.dot_style)
    tail = G.polygon([
        (mx + 6.0 * s.wx + d * 0.40, d * 0.50), (mx + 6.0 * s.wx + d * 0.40, 8.0),
        (mx - 42.0 * s.wx, -166.0), (mx - 100.0 * s.wx, -148.0), (mx - 12.0 * s.wx, 22.0),
    ])
    return _finish(G.union_all([top_dot, head, tail]), s)


def build_slash(s: StyleConfig) -> pathops.Path:
    L, R = s.left + 8.0 * s.wx, s.right - 8.0 * s.wx
    return _finish(G.diag_bar(L + 18.0 * s.wx, -135.0, R - 18.0 * s.wx, 765.0, s.sd * 0.94, "horizontal"), s)


def build_backslash(s: StyleConfig) -> pathops.Path:
    L, R = s.left + 8.0 * s.wx, s.right - 8.0 * s.wx
    return _finish(G.diag_bar(L + 18.0 * s.wx, 765.0, R - 18.0 * s.wx, -135.0, s.sd * 0.94, "horizontal"), s)


def build_bar(s: StyleConfig) -> pathops.Path:
    return _finish(G.stem(s.mid_x, -170.0, 775.0, s.sv * 0.92, rounded=s.profile.rounded_caps), s)


def build_question(s: StyleConfig) -> pathops.Path:
    L, R = s.left + 8.0 * s.wx, s.right - 8.0 * s.wx
    mx, cap, ov, sv, sh = s.mid_x, s.cap_height, s.overshoot, s.sv, s.sh
    top_y = cap + ov - sh * 0.5
    xr, xl = R - sv * 0.5, L + sv * 0.5
    dot_d = sv * 1.44
    dot_p = G.dot_styled(mx, dot_d * 0.5 - 4.0, dot_d, s.profile.dot_style)
    dx = 130.0 * s.wx
    cl = G.cubic_chain(
        (xl + 10.0 * s.wx, cap - 172.0),
        [
            ((xl + 10.0 * s.wx, top_y - 6.0), (mx - dx, top_y), (mx + 2.0 * s.wx, top_y)),
            ((mx + dx, top_y), (xr, top_y - 10.0), (xr, cap - 172.0)),
            ((xr, cap - 285.0), (mx + 82.0 * s.wx, 345.0), (mx, 294.0)),
            ((mx, 245.0), (mx, 225.0), (mx, dot_d + 92.0)),
        ],
    )
    return _finish(G.union_all([G.stroke_aniso(cl, sv * 0.96, sh * 0.96, cap=_cap_style(s)), dot_p]), s)


def build_at(s: StyleConfig) -> pathops.Path:
    L = s.wide_bearing - 2.0 * s.wx
    R = s.advance - L
    mx = s.mid_x
    sv, sh = s.sv * 0.78, s.sh * 0.78
    k, octa = s.super_k, s.profile.is_octagonal
    y0, y1 = -105.0, 715.0
    wrap = G.diff(G.oval_ring(L, y0, R, y1, sv, sh, rx=225.0 * s.wx, ry=255.0, k=k, octagonal=octa), G.rect(mx + 60.0 * s.wx, y0 - 20.0, R + 40.0, 145.0))
    il, ir = L + sv + 48.0 * s.wx, R - sv - 48.0 * s.wx
    iy0, iy1 = 138.0, 505.0
    inner_a = G.oval_ring(il, iy0, ir, iy1, sv * 0.96, sh * 0.94, rx=110.0 * s.wx, ry=112.0, k=k, octagonal=octa)
    conn_cl = G.cubic_chain(
        (ir - sv * 0.48, iy1 - 22.0),
        [
            ((ir - sv * 0.48, iy0 + 80.0), (ir - sv * 0.48, iy0 + 18.0), (ir + 26.0 * s.wx, iy0 + 18.0)),
            ((R - sv * 0.5, iy0 + 18.0), (R - sv * 0.5, iy0 + 68.0), (R - sv * 0.5, 290.0)),
        ],
    )
    return _finish(G.union_all([wrap, inner_a, G.stroke_aniso(conn_cl, sv * 0.95, sh * 0.92, cap=_cap_style(s))]), s)


def build_asciicircum(s: StyleConfig) -> pathops.Path:
    mx = s.mid_x
    L, R = s.left + 18.0 * s.wx, s.right - 18.0 * s.wx
    cl = G.polyline([(L, 448.0), (mx, 725.0), (R, 448.0)])
    join = pathops.LineJoin.ROUND_JOIN if s.profile.rounded_caps else pathops.LineJoin.MITER_JOIN
    return _finish(G.stroke_mono(cl, s.sh * 0.98, cap=_cap_style(s), join=join, miter_limit=6.0), s)


def build_underscore(s: StyleConfig) -> pathops.Path:
    return _finish(G.bar(20.0 * s.wx, s.advance - 20.0 * s.wx, -142.0, s.sh * 0.98, rounded=s.profile.rounded_caps), s, allow_italic=False)


def build_grave(s: StyleConfig) -> pathops.Path:
    mx = s.mid_x
    return _finish(G.diag_bar(mx - 84.0 * s.wx, 748.0, mx + 74.0 * s.wx, 588.0, s.sv * 0.86, "horizontal"), s)


def build_asciitilde(s: StyleConfig) -> pathops.Path:
    L, R = s.left - 4.0 * s.wx, s.right + 4.0 * s.wx
    mx = s.mid_x
    amp = 74.0
    cl = G.cubic_chain(
        (L, OP_Y - 38.0),
        [
            ((L + 58.0 * s.wx, OP_Y + amp + 48.0), (mx - 62.0 * s.wx, OP_Y + amp + 48.0), (mx, OP_Y)),
            ((mx + 62.0 * s.wx, OP_Y - amp - 48.0), (R - 58.0 * s.wx, OP_Y - amp - 48.0), (R, OP_Y + 38.0)),
        ],
    )
    return _finish(G.stroke_aniso(cl, s.sv * 0.92, s.sh * 0.98, cap=_cap_style(s)), s)


def build_multiply(s: StyleConfig) -> pathops.Path:
    mx, d, t = s.mid_x, 160.0 * min(1.0, s.wx * 1.04), s.sh * 0.98
    return _finish(G.union_all([G.diag_bar(mx - d, OP_Y - d, mx + d, OP_Y + d, t, "perp"), G.diag_bar(mx - d, OP_Y + d, mx + d, OP_Y - d, t, "perp")]), s)


def build_divide(s: StyleConfig) -> pathops.Path:
    mx, arm, d = s.mid_x, 204.0 * s.wx, s.sv * 1.40
    return _finish(G.union_all([
        G.bar(mx - arm, mx + arm, OP_Y, s.sh * 0.98, rounded=s.profile.rounded_caps),
        G.dot_styled(mx, OP_Y + 158.0, d, s.profile.dot_style),
        G.dot_styled(mx, OP_Y - 158.0, d, s.profile.dot_style),
    ]), s)


def build_plusminus(s: StyleConfig) -> pathops.Path:
    mx, arm, t = s.mid_x, 198.0 * s.wx, s.sh * 0.96
    rd = s.profile.rounded_caps
    return _finish(G.union_all([G.bar(mx - arm, mx + arm, OP_Y + 86.0, t, rounded=rd), G.stem(mx, OP_Y + 86.0 - 155.0, OP_Y + 86.0 + 155.0, t, rounded=rd), G.bar(mx - arm, mx + arm, OP_Y - 160.0, t, rounded=rd)]), s)


def build_notequal(s: StyleConfig) -> pathops.Path:
    eq = build_equal(s)
    slash = _finish(G.diag_bar(s.mid_x - 130.0 * s.wx, OP_Y - 210.0, s.mid_x + 130.0 * s.wx, OP_Y + 210.0, s.sh * 0.94, "perp"), s)
    return G.union_all([eq, slash])


def build_lessequal(s: StyleConfig) -> pathops.Path:
    L, R = s.left + 10.0 * s.wx, s.right - 10.0 * s.wx
    t = s.sh * 0.96
    join = pathops.LineJoin.ROUND_JOIN if s.profile.rounded_caps else pathops.LineJoin.MITER_JOIN
    chev = G.stroke_mono(G.polyline([(R, OP_Y + 235.0), (L + 20.0 * s.wx, OP_Y + 75.0), (R, OP_Y - 85.0)]), t, cap=_cap_style(s), join=join, miter_limit=6.0)
    if s.profile.slanted_leq:
        bar_s = G.diag_bar(L + 16.0 * s.wx, OP_Y - 72.0, R, OP_Y - 232.0, t, "perp")
    else:
        bar_s = G.bar(L + 10.0 * s.wx, R, OP_Y - 196.0, t, rounded=s.profile.rounded_caps)
    return _finish(G.union_all([chev, bar_s]), s)


def build_greaterequal(s: StyleConfig) -> pathops.Path:
    L, R = s.left + 10.0 * s.wx, s.right - 10.0 * s.wx
    t = s.sh * 0.96
    join = pathops.LineJoin.ROUND_JOIN if s.profile.rounded_caps else pathops.LineJoin.MITER_JOIN
    chev = G.stroke_mono(G.polyline([(L, OP_Y + 235.0), (R - 20.0 * s.wx, OP_Y + 75.0), (L, OP_Y - 85.0)]), t, cap=_cap_style(s), join=join, miter_limit=6.0)
    if s.profile.slanted_leq:
        bar_s = G.diag_bar(R - 16.0 * s.wx, OP_Y - 72.0, L, OP_Y - 232.0, t, "perp")
    else:
        bar_s = G.bar(L, R - 10.0 * s.wx, OP_Y - 196.0, t, rounded=s.profile.rounded_caps)
    return _finish(G.union_all([chev, bar_s]), s)


def build_arrow(s: StyleConfig, direction: str) -> pathops.Path:
    L = s.wide_bearing + 10.0 * s.wx
    R = s.advance - L
    mx, t = s.mid_x, s.sh * 0.96
    head = 154.0 * min(1.0, s.wx * 1.05)
    rd = s.profile.rounded_caps
    join = pathops.LineJoin.ROUND_JOIN if rd else pathops.LineJoin.MITER_JOIN
    if direction == "right":
        return _finish(G.union_all([G.bar(L, R - 34.0 * s.wx, OP_Y, t, rounded=rd), G.stroke_mono(G.polyline([(R - head, OP_Y + head), (R - 18.0 * s.wx, OP_Y), (R - head, OP_Y - head)]), t, cap=_cap_style(s), join=join, miter_limit=6.0)]), s)
    if direction == "left":
        return _finish(G.union_all([G.bar(L + 34.0 * s.wx, R, OP_Y, t, rounded=rd), G.stroke_mono(G.polyline([(L + head, OP_Y + head), (L + 18.0 * s.wx, OP_Y), (L + head, OP_Y - head)]), t, cap=_cap_style(s), join=join, miter_limit=6.0)]), s)
    if direction == "up":
        y0, y1 = 20.0, 690.0
        return _finish(G.union_all([G.stem(mx, y0, y1 - 34.0, t, rounded=rd), G.stroke_mono(G.polyline([(mx - head, y1 - head), (mx, y1 - 18.0), (mx + head, y1 - head)]), t, cap=_cap_style(s), join=join, miter_limit=6.0)]), s)
    if direction == "down":
        y0, y1 = 20.0, 690.0
        return _finish(G.union_all([G.stem(mx, y0 + 34.0, y1, t, rounded=rd), G.stroke_mono(G.polyline([(mx - head, y0 + head), (mx, y0 + 18.0), (mx + head, y0 + head)]), t, cap=_cap_style(s), join=join, miter_limit=6.0)]), s)
    h2 = 130.0 * min(1.0, s.wx * 1.05)
    return _finish(G.union_all([
        G.bar(L + 34.0 * s.wx, R - 34.0 * s.wx, OP_Y, t, rounded=rd),
        G.stroke_mono(G.polyline([(L + h2, OP_Y + h2), (L + 18.0 * s.wx, OP_Y), (L + h2, OP_Y - h2)]), t, cap=_cap_style(s), join=join, miter_limit=6.0),
        G.stroke_mono(G.polyline([(R - h2, OP_Y + h2), (R - 18.0 * s.wx, OP_Y), (R - h2, OP_Y - h2)]), t, cap=_cap_style(s), join=join, miter_limit=6.0),
    ]), s)


def build_ellipsis(s: StyleConfig) -> pathops.Path:
    mx, d = s.mid_x, s.sv * 1.16
    cy = d * 0.5 - 4.0
    sep = 162.0 * s.wx
    return _finish(G.union_all([G.dot_styled(mx - sep, cy, d, s.profile.dot_style), G.dot_styled(mx, cy, d, s.profile.dot_style), G.dot_styled(mx + sep, cy, d, s.profile.dot_style)]), s)


def build_bullet(s: StyleConfig) -> pathops.Path:
    return _finish(G.dot_styled(s.mid_x, OP_Y, s.sv * 2.30, s.profile.dot_style), s)


def build_periodcentered(s: StyleConfig) -> pathops.Path:
    return _finish(G.dot_styled(s.mid_x, OP_Y, s.sv * 1.54, s.profile.dot_style), s)


def build_degree(s: StyleConfig) -> pathops.Path:
    r = 102.0 * min(1.0, s.wx * 1.05)
    cy = s.cap_height - r - 8.0
    return _finish(G.oval_ring(s.mid_x - r, cy - r, s.mid_x + r, cy + r, s.hair * 1.05, s.hair * 1.05, rx=r * 0.92, ry=r * 0.92, k=0.5523, octagonal=s.profile.is_octagonal), s)


def build_check(s: StyleConfig) -> pathops.Path:
    L = s.wide_bearing + 10.0 * s.wx
    R = s.advance - L
    cl = G.polyline([(L + 15.0 * s.wx, 290.0), (s.mid_x - 42.0 * s.wx, 88.0), (R - 10.0 * s.wx, 645.0)])
    return _finish(G.stroke_mono(cl, s.sv * 0.98, cap=_cap_style(s), join=pathops.LineJoin.MITER_JOIN, miter_limit=5.0), s)


def build_cross_mark(s: StyleConfig) -> pathops.Path:
    mx, d, t = s.mid_x, 190.0 * min(1.0, s.wx * 1.05), s.sv * 0.98
    return _finish(G.union_all([G.diag_bar(mx - d, OP_Y - d, mx + d, OP_Y + d, t, "perp"), G.diag_bar(mx - d, OP_Y + d, mx + d, OP_Y - d, t, "perp")]), s)


def _accent_acute(s: StyleConfig, y_base: float) -> pathops.Path:
    mx = s.mid_x
    return _finish(G.diag_bar(mx - 62.0 * s.wx, y_base, mx + 78.0 * s.wx, y_base + 142.0, s.sv * 0.82, "horizontal"), s)


def _accent_grave(s: StyleConfig, y_base: float) -> pathops.Path:
    mx = s.mid_x
    return _finish(G.diag_bar(mx - 78.0 * s.wx, y_base + 142.0, mx + 62.0 * s.wx, y_base, s.sv * 0.82, "horizontal"), s)


def _accent_circumflex(s: StyleConfig, y_base: float) -> pathops.Path:
    mx = s.mid_x
    cl = G.polyline([(mx - 120.0 * s.wx, y_base + 12.0), (mx, y_base + 130.0), (mx + 120.0 * s.wx, y_base + 12.0)])
    return _finish(G.stroke_mono(cl, s.sh * 0.86, join=pathops.LineJoin.MITER_JOIN, miter_limit=5.0), s)


def _accent_dieresis(s: StyleConfig, y_base: float) -> pathops.Path:
    mx, d, sep = s.mid_x, s.sv * 1.22, 90.0 * s.wx
    cy = y_base + d * 0.5 + 14.0
    return _finish(G.union_all([G.dot_styled(mx - sep, cy, d, s.profile.dot_style), G.dot_styled(mx + sep, cy, d, s.profile.dot_style)]), s)


def _accent_tilde(s: StyleConfig, y_base: float) -> pathops.Path:
    mx, cy = s.mid_x, y_base + 70.0
    w = 140.0 * s.wx
    cl = G.cubic_chain(
        (mx - w, cy - 22.0),
        [((mx - w * 0.65, cy + 56.0), (mx - w * 0.22, cy + 56.0), (mx, cy)), ((mx + w * 0.22, cy - 56.0), (mx + w * 0.65, cy - 56.0), (mx + w, cy + 22.0))],
    )
    return _finish(G.stroke_aniso(cl, s.sv * 0.78, s.sh * 0.84, cap=_cap_style(s)), s)


def _accent_ring(s: StyleConfig, y_base: float) -> pathops.Path:
    mx, r = s.mid_x, 74.0 * min(1.0, s.wx * 1.05)
    cy = y_base + r + 12.0
    return _finish(G.oval_ring(mx - r, cy - r, mx + r, cy + r, s.hair * 0.95, s.hair * 0.95, rx=r * 0.9, ry=r * 0.9, k=0.5523, octagonal=s.profile.is_octagonal), s)


def _dotless_i(s: StyleConfig) -> pathops.Path:
    mx, xh, sv, sh = s.mid_x, s.x_height, s.sv, s.sh
    stem_l = mx - sv * 0.42
    rd = s.profile.rounded_caps
    return _finish(G.union_all([
        G.rect_styled(stem_l, 0.0, stem_l + sv, xh, rounded=rd),
        G.rect_styled(stem_l - 122.0 * s.wx, xh - sh, stem_l + sv, xh, rounded=rd),
        G.rect_styled(stem_l - 124.0 * s.wx, 0.0, stem_l + sv + 124.0 * s.wx, sh, rounded=rd),
    ]), s)


def build_all_punct(s: StyleConfig, latin_glyphs: dict[str, pathops.Path]) -> dict[str, pathops.Path]:
    comma_p = build_comma(s)
    q_dx = 92.0 * s.wx
    glyphs: dict[str, pathops.Path] = {
        ".notdef": build_notdef(s), "space": G.new_path(),
        "exclam": build_exclam(s), "quotedbl": build_quotedbl(s), "numbersign": build_numbersign(s),
        "dollar": build_dollar(s), "percent": build_percent(s), "ampersand": build_ampersand(s),
        "quotesingle": build_quotesingle(s), "parenleft": build_parenleft(s), "parenright": build_parenright(s),
        "asterisk": build_asterisk(s), "plus": build_plus(s), "comma": comma_p,
        "hyphen": build_hyphen(s), "period": build_period(s), "slash": build_slash(s),
        "colon": build_colon(s), "semicolon": build_semicolon(s), "less": build_less(s),
        "equal": build_equal(s), "greater": build_greater(s), "question": build_question(s),
        "at": build_at(s), "bracketleft": build_bracketleft(s), "backslash": build_backslash(s),
        "bracketright": build_bracketright(s), "asciicircum": build_asciicircum(s),
        "underscore": build_underscore(s), "grave": build_grave(s), "braceleft": build_braceleft(s),
        "bar": build_bar(s), "braceright": build_braceright(s), "asciitilde": build_asciitilde(s),
        "endash": build_endash(s), "emdash": build_emdash(s), "ellipsis": build_ellipsis(s),
        "bullet": build_bullet(s), "periodcentered": build_periodcentered(s), "degree": build_degree(s),
        "multiply": build_multiply(s), "divide": build_divide(s), "plusminus": build_plusminus(s),
        "notequal": build_notequal(s), "lessequal": build_lessequal(s), "greaterequal": build_greaterequal(s),
        "arrowleft": build_arrow(s, "left"), "arrowup": build_arrow(s, "up"),
        "arrowright": build_arrow(s, "right"), "arrowdown": build_arrow(s, "down"),
        "arrowboth": build_arrow(s, "both"),
        "quoteleft": _finish(G.translate(G.rotate(comma_p, 180.0, s.mid_x, 0.0), 0.0, 625.0), s, allow_italic=False),
        "quoteright": _finish(G.translate(comma_p, 0.0, 635.0), s, allow_italic=False),
        "quotedblleft": G.union_all([
            G.translate(G.rotate(comma_p, 180.0, s.mid_x, 0.0), -q_dx, 625.0),
            G.translate(G.rotate(comma_p, 180.0, s.mid_x, 0.0), q_dx, 625.0),
        ]),
        "quotedblright": G.union_all([
            G.translate(comma_p, -q_dx, 635.0),
            G.translate(comma_p, q_dx, 635.0),
        ]),
        "checkmark": build_check(s), "ballotx": build_cross_mark(s), "dotlessi": _dotless_i(s),
    }

    y_lc, y_uc = s.x_height + 64.0, s.cap_height + 54.0
    acc_lc = {"acute": _accent_acute(s, y_lc), "grave": _accent_grave(s, y_lc), "circumflex": _accent_circumflex(s, y_lc), "dieresis": _accent_dieresis(s, y_lc), "tilde": _accent_tilde(s, y_lc), "ring": _accent_ring(s, y_lc)}
    acc_uc = {"acute": _accent_acute(s, y_uc), "grave": _accent_grave(s, y_uc), "circumflex": _accent_circumflex(s, y_uc), "dieresis": _accent_dieresis(s, y_uc), "tilde": _accent_tilde(s, y_uc), "ring": _accent_ring(s, y_uc)}
    diacritic_map = [
        ("Agrave", "A", "grave"), ("Aacute", "A", "acute"), ("Acircumflex", "A", "circumflex"),
        ("Atilde", "A", "tilde"), ("Adieresis", "A", "dieresis"), ("Aring", "A", "ring"),
        ("Egrave", "E", "grave"), ("Eacute", "E", "acute"), ("Ecircumflex", "E", "circumflex"), ("Edieresis", "E", "dieresis"),
        ("Igrave", "I", "grave"), ("Iacute", "I", "acute"), ("Icircumflex", "I", "circumflex"), ("Idieresis", "I", "dieresis"),
        ("Ntilde", "N", "tilde"),
        ("Ograve", "O", "grave"), ("Oacute", "O", "acute"), ("Ocircumflex", "O", "circumflex"),
        ("Otilde", "O", "tilde"), ("Odieresis", "O", "dieresis"),
        ("Ugrave", "U", "grave"), ("Uacute", "U", "acute"), ("Ucircumflex", "U", "circumflex"), ("Udieresis", "U", "dieresis"),
        ("Yacute", "Y", "acute"),
        ("agrave", "a", "grave"), ("aacute", "a", "acute"), ("acircumflex", "a", "circumflex"),
        ("atilde", "a", "tilde"), ("adieresis", "a", "dieresis"), ("aring", "a", "ring"),
        ("egrave", "e", "grave"), ("eacute", "e", "acute"), ("ecircumflex", "e", "circumflex"), ("edieresis", "e", "dieresis"),
        ("igrave", "dotlessi", "grave"), ("iacute", "dotlessi", "acute"), ("icircumflex", "dotlessi", "circumflex"), ("idieresis", "dotlessi", "dieresis"),
        ("ntilde", "n", "tilde"),
        ("ograve", "o", "grave"), ("oacute", "o", "acute"), ("ocircumflex", "o", "circumflex"),
        ("otilde", "o", "tilde"), ("odieresis", "o", "dieresis"),
        ("ugrave", "u", "grave"), ("uacute", "u", "acute"), ("ucircumflex", "u", "circumflex"), ("udieresis", "u", "dieresis"),
        ("yacute", "y", "acute"), ("ydieresis", "y", "dieresis"),
    ]
    for name, base_name, acc_name in diacritic_map:
        base_p = glyphs[base_name] if base_name in glyphs else latin_glyphs[base_name]
        glyphs[name] = G.union_all([base_p, acc_uc[acc_name] if base_name.isupper() else acc_lc[acc_name]])
    return glyphs
