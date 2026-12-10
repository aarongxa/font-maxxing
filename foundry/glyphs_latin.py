"""Core Latin glyphs (A-Z, a-z, 0-9 + zero alternates) for the 6 Sci-Fi/Fantasy profiles.

Adapts horizontally to any cell width (500u Warpwell .. 640u Voidframe) and renders
deeply distinct structural anatomy per archetype:
- Duskloom: pill-rounded stroke caps & warm soft curves
- Runewake: architectural slab serifs, diamond dots, double-story g, barred zero
- Voidframe: 45-degree chamfered octagonal bowls/arches/S/digits, octagonal dots
- Warpwell: ultra-dense 500u condensed vertical stadium bowls, pill dots
- Pyrelith: high-contrast 0.73 modulation, inktrap vertex notches, chiseled tops, crossed 7
- Emberfen: airy humanist soft ovals, diagonal aperture cuts, double-story g
"""

from __future__ import annotations

import pathops
from .profiles import StyleConfig
from . import geom as G


def _cap_style(s: StyleConfig) -> pathops.LineCap:
    return pathops.LineCap.ROUND_CAP if s.profile.rounded_caps else pathops.LineCap.BUTT_CAP


def _finish(p: pathops.Path, s: StyleConfig, allow_italic: bool = True) -> pathops.Path:
    p = pathops.simplify(p, fix_winding=True)
    if allow_italic and s.is_italic:
        p = G.shear_italic(p, s.slant, pivot_y=s.x_height * 0.5)
    return p


def _chisel_top(x0: float, x1: float, y_top: float, sv: float, left_cut: bool = True) -> pathops.Path:
    """Subtle chiseled diagonal top terminal for Pyrelith Mono stems."""
    drop = sv * 0.34
    if left_cut:
        return G.polygon([(x0, y_top - drop), (x1, y_top), (x1, y_top + 10.0), (x0, y_top + 10.0)])
    return G.polygon([(x0, y_top), (x1, y_top - drop), (x1, y_top + 10.0), (x0, y_top + 10.0)])


def _sh_bot(s: StyleConfig, mult: float = 1.0) -> float:
    return s.sh * (1.0 + (s.profile.bottom_weight - 1.0) * mult)


def _vstem(
    x0: float,
    y0: float,
    y1: float,
    sv: float,
    s: StyleConfig,
    chisel_top: bool = False,
    anchor_base: bool = True,
) -> pathops.Path:
    p = G.rect_styled(x0, y0, x0 + sv, y1, rounded=s.profile.rounded_caps)
    # Gravity-weighted baseline flare for dyslexia anchor fonts (Gravhelm / Veloflux / Navdeck)
    bw = s.profile.bottom_weight
    if anchor_base and bw >= 1.15 and y0 <= 10.0 and y1 > 180.0:
        extra = sv * min(0.32, (bw - 1.0) * 0.52)
        h_flare = min(195.0, (y1 - y0) * 0.36)
        flare = G.polygon([
            (x0 - extra * 0.55, y0),
            (x0 + sv + extra * 0.55, y0),
            (x0 + sv, y0 + h_flare),
            (x0, y0 + h_flare),
        ])
        p = G.union_all([p, flare])
    if chisel_top and s.profile.terminal_style == "chisel":
        p = G.diff(p, _chisel_top(x0 - 2.0, x0 + sv + 2.0, y1, sv, left_cut=True))
    return p


def _hbar(x0: float, x1: float, y0: float, y1: float, s: StyleConfig) -> pathops.Path:
    return G.rect_styled(x0, y0, x1, y1, rounded=s.profile.rounded_caps)


def _italic_exit_foot(x_stem_left: float, s: StyleConfig) -> pathops.Path:
    sv, sh, ov = s.sv, s.sh, s.overshoot
    ext = 44.0 * s.wx
    x0 = x_stem_left
    cx_end = x0 + sv + ext
    cl = G.cubic_chain(
        (x0 + sv * 0.5, 145.0),
        [((x0 + sv * 0.5, 32.0), (x0 + sv * 0.5 + 16.0 * s.wx, sh * 0.48 - ov * 0.35), (cx_end, sh * 0.52))],
    )
    return G.stroke_aniso(cl, sv, sh * 0.94, cap=_cap_style(s))


def _slab_ext(s: StyleConfig, mult: float = 1.0) -> float:
    return 44.0 * s.wx * mult


# ---------------------------------------------------------------------------
# UPPERCASE A - Z
# ---------------------------------------------------------------------------

def build_A(s: StyleConfig) -> pathops.Path:
    L = s.wide_bearing + 6.0 * s.wx
    R = s.advance - L
    mx, cap = s.mid_x, s.cap_height
    sv, sh, sd = s.sv, s.sh, s.sd
    apex_half = sv * 0.50
    parts = [
        G.diag_bar(L + sd * 0.55, 0.0, mx - apex_half + sd * 0.28, cap, sd, "horizontal"),
        G.diag_bar(R - sd * 0.55, 0.0, mx + apex_half - sd * 0.28, cap, sd, "horizontal"),
        G.rect(mx - apex_half, cap - sh, mx + apex_half, cap),
        _hbar(L + 78.0 * s.wx, R - 78.0 * s.wx, cap * 0.305 - sh * 0.48, cap * 0.305 + sh * 0.48, s),
    ]
    if s.profile.has_slabs:
        ext = _slab_ext(s, 0.90)
        parts.append(G.slab_foot(L, L + sd * 1.15, 0.0, sh, ext * 0.65, ext * 0.85))
        parts.append(G.slab_foot(R - sd * 1.15, R, 0.0, sh, ext * 0.85, ext * 0.65))
    res = G.union_all(parts)
    if s.profile.has_inktraps:
        res = G.diff(res, G.inktrap_wedge(mx, cap - sh * 1.35, sv * 0.42, sh * 0.95, pointing_up=True))
    return _finish(res, s)


def build_B(s: StyleConfig) -> pathops.Path:
    L = s.left + 8.0 * s.wx
    R_bot = s.right - 2.0 * s.wx
    R_top = R_bot - 20.0 * s.wx
    cap = s.cap_height
    mid = cap * 0.53
    sv, sh, thin, k = s.sv, s.sh, s.thin, s.super_k
    octa = s.profile.is_octagonal

    vstem = G.rect(L, 0.0, L + sv, cap)
    tr = 136.0 * min(1.0, s.wx * 1.05)
    top_o = G.bowl_box(L, mid - thin * 0.5, R_top, cap, rx=tr, ry=tr, k=k, octagonal=octa, r_tl=(0, 0), r_bl=(0, 0))
    ir_t = max(tr - sv * 0.92, 16.0)
    top_i = G.bowl_box(L + sv, mid + thin * 0.5, R_top - sv, cap - sh, rx=ir_t, ry=max(tr - sh * 0.92, 16.0), k=k * 0.95, octagonal=octa, r_tl=(0, 0), r_bl=(0, 0))
    br = 150.0 * min(1.0, s.wx * 1.05)
    sb = _sh_bot(s, 0.85)
    bot_o = G.bowl_box(L, 0.0, R_bot, mid + thin * 0.5, rx=br, ry=br, k=k, octagonal=octa, r_tl=(0, 0), r_bl=(0, 0))
    ir_b = max(br - sv * 0.92, 16.0)
    bot_i = G.bowl_box(L + sv, sb, R_bot - sv, mid - thin * 0.5, rx=ir_b, ry=max(br - sb * 0.92, 16.0), k=k * 0.95, octagonal=octa, r_tl=(0, 0), r_bl=(0, 0))
    parts = [vstem, G.diff(top_o, top_i), G.diff(bot_o, bot_i)]
    if s.profile.has_slabs:
        ext = _slab_ext(s, 0.85)
        parts.append(G.slab_foot(L, L + sv, 0.0, sh, ext, 0.0))
        parts.append(G.slab_foot(L, L + sv, cap, sh, ext, 0.0, top=True))
    return _finish(G.union_all(parts), s)


def build_C(s: StyleConfig) -> pathops.Path:
    L, R = s.left, s.right
    cap, ov = s.cap_height, s.overshoot
    rx, ry = 185.0 * s.wx, 190.0
    sb = _sh_bot(s, 0.92)
    ring = G.oval_ring(L, -ov, R, cap + ov, s.sv, s.sh, rx=rx, ry=ry, k=s.super_k, octagonal=s.profile.is_octagonal, sh_bot=sb)
    ap_lo = 0.215 if s.profile.wide_aperture else 0.255
    ap_hi = 0.785 if s.profile.wide_aperture else 0.745
    if s.profile.terminal_style == "angled":
        cut = G.polygon([
            (s.mid_x + 14.0 * s.wx, cap * (ap_lo + 0.045)),
            (R + 40.0, cap * (ap_lo - 0.045)),
            (R + 40.0, cap * (ap_hi + 0.045)),
            (s.mid_x + 14.0 * s.wx, cap * (ap_hi - 0.045)),
        ])
    else:
        cut = G.rect(s.mid_x + 22.0 * s.wx, cap * ap_lo, R + 40.0, cap * ap_hi)
    res = G.diff(ring, cut)
    if s.profile.rounded_caps:
        r_cap = s.sv * 0.44
        res = G.union_all([res, G.circle(R - s.sv * 0.5, cap * ap_hi, r_cap), G.circle(R - s.sv * 0.5, cap * ap_lo, r_cap)])
    elif s.profile.has_slabs:
        res = G.union_all([res, G.rect(R - s.sv, cap * ap_hi - 32.0, R, cap * ap_hi + 6.0)])
    return _finish(res, s)


def build_D(s: StyleConfig) -> pathops.Path:
    L, R = s.left + 4.0 * s.wx, s.right + 2.0 * s.wx
    cap = s.cap_height
    sv, sh, k = s.sv, s.sh, s.super_k
    sb = _sh_bot(s, 0.90)
    octa = s.profile.is_octagonal
    rx, ry = 198.0 * s.wx, 215.0
    o = G.bowl_box(L, 0.0, R, cap, rx=rx, ry=ry, k=k, octagonal=octa, r_tl=(0, 0), r_bl=(0, 0))
    i = G.bowl_box(L + sv, sb, R - sv, cap - sh, rx=max(rx - sv * 0.94, 20.0), ry=max(ry - sb * 0.94, 20.0), k=k * 0.95, octagonal=octa, r_tl=(0, 0), r_bl=(0, 0))
    parts = [G.diff(o, i)]
    if s.profile.has_slabs:
        ext = _slab_ext(s, 0.85)
        parts.append(G.slab_foot(L, L + sv, 0.0, sh, ext, 0.0))
        parts.append(G.slab_foot(L, L + sv, cap, sh, ext, 0.0, top=True))
    return _finish(G.union_all(parts), s)


def build_E(s: StyleConfig) -> pathops.Path:
    L = s.narrow_bearing - 6.0 * s.wx
    R = s.advance - (s.narrow_bearing - 14.0 * s.wx)
    cap = s.cap_height
    sv, sh = s.sv, s.sh
    sb = _sh_bot(s, 0.92)
    parts = [
        _vstem(L, 0.0, cap, sv, s),
        _hbar(L, R, cap - sh, cap, s),
        _hbar(L, R - 32.0 * s.wx, cap * 0.52 - sh * 0.48, cap * 0.52 + sh * 0.48, s),
        _hbar(L, R, 0.0, sb, s),
    ]
    if s.profile.has_slabs:
        ext = _slab_ext(s, 0.80)
        parts.extend([
            G.slab_foot(L, L + sv, 0.0, sh, ext, 0.0),
            G.slab_foot(L, L + sv, cap, sh, ext, 0.0, top=True),
            G.rect(R - sh * 0.86, cap - sh - 40.0, R, cap),
            G.rect(R - sh * 0.86, 0.0, R, sh + 40.0),
        ])
    return _finish(G.union_all(parts), s)


def build_F(s: StyleConfig) -> pathops.Path:
    L = s.narrow_bearing - 4.0 * s.wx
    R = s.advance - (s.narrow_bearing - 16.0 * s.wx)
    cap = s.cap_height
    sv, sh = s.sv, s.sh
    parts = [
        _vstem(L, 0.0, cap, sv, s),
        _hbar(L, R, cap - sh, cap, s),
        _hbar(L, R - 36.0 * s.wx, cap * 0.51 - sh * 0.48, cap * 0.51 + sh * 0.48, s),
    ]
    if s.profile.has_slabs:
        ext = _slab_ext(s, 0.85)
        parts.extend([
            G.slab_foot(L, L + sv, 0.0, sh, ext, ext),
            G.slab_foot(L, L + sv, cap, sh, ext, 0.0, top=True),
            G.rect(R - sh * 0.86, cap - sh - 40.0, R, cap),
        ])
    return _finish(G.union_all(parts), s)


def build_G(s: StyleConfig) -> pathops.Path:
    L, R = s.left, s.right
    cap, ov = s.cap_height, s.overshoot
    sv, sh = s.sv, s.sh
    sb = _sh_bot(s, 0.92)
    rx, ry = 185.0 * s.wx, 190.0
    ring = G.oval_ring(L, -ov, R, cap + ov, sv, sh, rx=rx, ry=ry, k=s.super_k, octagonal=s.profile.is_octagonal, sh_bot=sb)
    ap_hi = 0.785 if s.profile.wide_aperture else 0.745
    base = G.diff(ring, G.rect(s.mid_x + 22.0 * s.wx, cap * 0.44, R + 40.0, cap * ap_hi))
    bar_y = cap * 0.455
    spur = _hbar(s.mid_x + 4.0 * s.wx, R, bar_y - sh, bar_y, s)
    drop = G.rect(R - sv, 0.0, R, bar_y)
    parts = [base, spur, drop]
    if s.profile.rounded_caps:
        parts.append(G.circle(R - sv * 0.5, cap * ap_hi, sv * 0.44))
    return _finish(G.union_all(parts), s)


def build_H(s: StyleConfig) -> pathops.Path:
    L, R = s.left + 8.0 * s.wx, s.right - 8.0 * s.wx
    cap, sv, sh = s.cap_height, s.sv, s.sh
    parts = [
        _vstem(L, 0.0, cap, sv, s),
        _vstem(R - sv, 0.0, cap, sv, s),
        _hbar(L, R, cap * 0.52 - sh * 0.48, cap * 0.52 + sh * 0.48, s),
    ]
    if s.profile.has_slabs:
        ext = _slab_ext(s, 0.72)
        for sx in (L, R - sv):
            parts.append(G.slab_foot(sx, sx + sv, 0.0, sh, ext, ext))
            parts.append(G.slab_foot(sx, sx + sv, cap, sh, ext, ext, top=True))
    return _finish(G.union_all(parts), s)


def build_I(s: StyleConfig) -> pathops.Path:
    mx, cap, sv, sh = s.mid_x, s.cap_height, s.sv, s.sh
    sb = _sh_bot(s, 0.90)
    w_bar = 152.0 * s.wx if (s.profile.has_slabs or s.profile.anti_mirror) else 132.0 * s.wx
    return _finish(G.union_all([
        _vstem(mx - sv * 0.5, 0.0, cap, sv, s),
        _hbar(mx - w_bar, mx + w_bar, cap - sh, cap, s),
        _hbar(mx - w_bar, mx + w_bar, 0.0, sb, s),
    ]), s)


def build_J(s: StyleConfig) -> pathops.Path:
    L, R = s.left + 10.0 * s.wx, s.right - 16.0 * s.wx
    cap, ov = s.cap_height, s.overshoot
    sv, sh, k = s.sv, s.sh, s.super_k
    sb = _sh_bot(s, 0.90)
    octa = s.profile.is_octagonal
    rx, ry = 178.0 * s.wx, 185.0
    o = G.bowl_box(L, -ov, R, cap, rx=rx, ry=ry, k=k, octagonal=octa, r_tl=(0, 0), r_tr=(0, 0))
    i = G.bowl_box(L + sv, -ov + sb, R - sv, cap + 40.0, rx=max(rx - sv * 0.94, 18.0), ry=max(ry - sb * 0.94, 18.0), k=k * 0.95, octagonal=octa, r_tl=(0, 0), r_tr=(0, 0))
    hook = G.diff(G.diff(o, i), G.rect(L - 40.0, cap * 0.34, R - sv - 1.0, cap + 60.0))
    parts = [hook]
    if s.profile.has_slabs or s.profile.anti_mirror:
        ext = _slab_ext(s, 0.80 if s.profile.has_slabs else 0.72)
        parts.append(G.slab_foot(R - sv, R, cap, sh, ext, ext * 0.6, top=True))
    elif s.profile.rounded_caps:
        parts.append(G.circle(L + sv * 0.5, cap * 0.34, sv * 0.44))
        parts.append(G.circle(R - sv * 0.5, cap - sv * 0.42, sv * 0.44))
    return _finish(G.union_all(parts), s)


def build_K(s: StyleConfig) -> pathops.Path:
    L, R = s.left + 10.0 * s.wx, s.right - 2.0 * s.wx
    cap, sv, sh, sd = s.cap_height, s.sv, s.sh, s.sd
    vstem = _vstem(L, 0.0, cap, sv, s)
    jx, jy = L + sv * 0.65, cap * 0.41
    up = G.diag_bar(jx, jy, R - sd * 0.48, cap, sd, "horizontal")
    t = 0.29
    bx = jx + (R - sd * 0.48 - jx) * t
    by = jy + (cap - jy) * t
    dn = G.diag_bar(bx, by, R - sd * 0.42, 0.0, sd * 1.02, "horizontal")
    parts = [vstem, up, dn]
    if s.profile.has_slabs:
        ext = _slab_ext(s, 0.72)
        parts.extend([
            G.slab_foot(L, L + sv, 0.0, sh, ext, ext),
            G.slab_foot(L, L + sv, cap, sh, ext, ext, top=True),
            G.slab_foot(R - sd * 1.15, R, 0.0, sh, ext * 0.7, ext * 0.4),
        ])
    res = G.intersect(G.union_all(parts), G.rect(L - 60.0, 0.0, R + 60.0, cap))
    if s.profile.has_inktraps:
        res = G.diff(res, G.inktrap_wedge(L + sv + 14.0 * s.wx, jy - 8.0, sv * 0.38, sh * 0.9, pointing_up=False))
    return _finish(res, s)


def build_L(s: StyleConfig) -> pathops.Path:
    L = s.narrow_bearing - 4.0 * s.wx
    R = s.advance - (s.narrow_bearing - 16.0 * s.wx)
    cap, sv, sh = s.cap_height, s.sv, s.sh
    sb = _sh_bot(s, 0.92)
    parts = [_vstem(L, 0.0, cap, sv, s), _hbar(L, R, 0.0, sb, s)]
    if s.profile.has_slabs:
        ext = _slab_ext(s, 0.80)
        parts.extend([
            G.slab_foot(L, L + sv, cap, sh, ext, ext, top=True),
            G.slab_foot(L, L + sv, 0.0, sh, ext, 0.0),
            G.rect(R - sh * 0.86, 0.0, R, sh + 44.0),
        ])
    return _finish(G.union_all(parts), s)


def build_M(s: StyleConfig) -> pathops.Path:
    L = s.wide_bearing + 2.0 * s.wx
    R = s.advance - L
    mx, cap = s.mid_x, s.cap_height
    sv, sh, sd = s.sv * 0.94, s.sh, s.sd * 0.92
    apex_y = cap * s.profile.m_apex_ratio
    parts = [
        _vstem(L, 0.0, cap, sv, s),
        _vstem(R - sv, 0.0, cap, sv, s),
        G.diag_bar(L + sv * 0.55, cap, mx - sd * 0.20, apex_y, sd, "horizontal"),
        G.diag_bar(R - sv * 0.55, cap, mx + sd * 0.20, apex_y, sd, "horizontal"),
        G.rect(mx - sd * 0.42, apex_y, mx + sd * 0.42, apex_y + sh * 0.92),
    ]
    if s.profile.has_slabs:
        ext = _slab_ext(s, 0.60)
        parts.extend([
            G.slab_foot(L, L + sv, 0.0, sh, ext, ext),
            G.slab_foot(R - sv, R, 0.0, sh, ext, ext),
            G.slab_foot(L, L + sv, cap, sh, ext, 0.0, top=True),
            G.slab_foot(R - sv, R, cap, sh, 0.0, ext, top=True),
        ])
    res = G.intersect(G.union_all(parts), G.rect(L - 50.0, 0.0, R + 50.0, cap))
    if s.profile.has_inktraps:
        res = G.diff(res, G.inktrap_wedge(mx, apex_y + sh * 1.15, sv * 0.36, sh * 0.95, pointing_up=False))
    return _finish(res, s)


def build_N(s: StyleConfig) -> pathops.Path:
    L, R = s.left + 6.0 * s.wx, s.right - 6.0 * s.wx
    cap, sv, sh, sd = s.cap_height, s.sv * 0.96, s.sh, s.sd * 0.96
    parts = [
        _vstem(L, 0.0, cap, sv, s),
        _vstem(R - sv, 0.0, cap, sv, s),
        G.diag_bar(L + sv * 0.55, cap, R - sv * 0.55, 0.0, sd, "horizontal"),
    ]
    if s.profile.has_slabs:
        ext = _slab_ext(s, 0.68)
        parts.extend([
            G.slab_foot(L, L + sv, 0.0, sh, ext, ext),
            G.slab_foot(L, L + sv, cap, sh, ext, 0.0, top=True),
            G.slab_foot(R - sv, R, cap, sh, ext, ext, top=True),
        ])
    res = G.intersect(G.union_all(parts), G.rect(L - 50.0, 0.0, R + 50.0, cap))
    if s.profile.has_inktraps:
        res = G.diff(res, G.inktrap_wedge(R - sv - 12.0 * s.wx, sh * 1.5, sv * 0.34, sh * 0.9, pointing_up=False))
    return _finish(res, s)


def build_O(s: StyleConfig) -> pathops.Path:
    L, R = s.left, s.right
    cap, ov = s.cap_height, s.overshoot
    sb = _sh_bot(s, 0.92)
    return _finish(
        G.oval_ring(L, -ov, R, cap + ov, s.sv, s.sh, rx=186.0 * s.wx, ry=192.0, k=s.super_k, octagonal=s.profile.is_octagonal, sh_bot=sb),
        s,
    )


def build_P(s: StyleConfig) -> pathops.Path:
    L, R = s.left + 8.0 * s.wx, s.right - 2.0 * s.wx
    cap, sv, sh, k = s.cap_height, s.sv, s.sh, s.super_k
    octa = s.profile.is_octagonal
    bowl_bot = cap * 0.42
    rx = 160.0 * min(1.0, s.wx * 1.05)
    o = G.bowl_box(L, bowl_bot, R, cap, rx=rx, ry=162.0, k=k, octagonal=octa, r_tl=(0, 0), r_bl=(0, 0))
    i = G.bowl_box(L + sv, bowl_bot + sh, R - sv, cap - sh, rx=max(rx - sv * 0.94, 16.0), ry=max(162.0 - sh * 0.94, 16.0), k=k * 0.95, octagonal=octa, r_tl=(0, 0), r_bl=(0, 0))
    parts = [_vstem(L, 0.0, cap, sv, s), G.diff(o, i)]
    if s.profile.has_slabs:
        ext = _slab_ext(s, 0.80)
        parts.extend([G.slab_foot(L, L + sv, 0.0, sh, ext, ext), G.slab_foot(L, L + sv, cap, sh, ext, 0.0, top=True)])
    return _finish(G.union_all(parts), s)


def build_Q(s: StyleConfig) -> pathops.Path:
    L, R = s.left, s.right
    cap, ov = s.cap_height, s.overshoot
    sb = _sh_bot(s, 0.90)
    ring = G.oval_ring(L, -ov, R, cap + ov, s.sv, s.sh, rx=186.0 * s.wx, ry=192.0, k=s.super_k, octagonal=s.profile.is_octagonal, sh_bot=sb)
    qstyle = s.profile.q_tail_style
    if qstyle == "slash":
        tail = G.diag_bar(s.mid_x + 12.0 * s.wx, 185.0, R - 4.0 * s.wx, -88.0, s.sd * 0.92, "perp")
    elif qstyle == "chamfer":
        # Sci-fi stepped external tail (Voidframe)
        tail = G.union_all([
            G.diag_bar(s.mid_x + 40.0 * s.wx, 128.0, R - 18.0 * s.wx, -78.0, s.sd * 0.90, "perp"),
            G.bar(R - 46.0 * s.wx, R + 16.0 * s.wx, -78.0, s.sh * 0.90),
        ])
    else:
        # Sweeping external bottom-right tail
        cl = G.cubic_chain(
            (s.mid_x + 28.0 * s.wx, 118.0),
            [((s.mid_x + 92.0 * s.wx, -48.0), (R - 50.0 * s.wx, -96.0), (R + 12.0 * s.wx, -92.0))],
        )
        tail = G.stroke_aniso(cl, s.sd * 0.92, s.sh * 0.90, cap=_cap_style(s))
    return _finish(G.union_all([ring, tail]), s)


def build_R(s: StyleConfig) -> pathops.Path:
    L, R = s.left + 8.0 * s.wx, s.right - 2.0 * s.wx
    cap, sv, sh, sd, k = s.cap_height, s.sv, s.sh, s.sd, s.super_k
    octa = s.profile.is_octagonal
    bowl_bot = cap * 0.44
    rx = 156.0 * min(1.0, s.wx * 1.05)
    o = G.bowl_box(L, bowl_bot, R - 6.0 * s.wx, cap, rx=rx, ry=158.0, k=k, octagonal=octa, r_tl=(0, 0), r_bl=(0, 0))
    i = G.bowl_box(L + sv, bowl_bot + sh, R - 6.0 * s.wx - sv, cap - sh, rx=max(rx - sv * 0.94, 16.0), ry=max(158.0 - sh * 0.94, 16.0), k=k * 0.95, octagonal=octa, r_tl=(0, 0), r_bl=(0, 0))
    leg = G.diag_bar(s.mid_x + 12.0 * s.wx, bowl_bot + sh * 0.45, R - sd * 0.45, 0.0, sd * 1.02, "horizontal")
    parts = [_vstem(L, 0.0, cap, sv, s), G.diff(o, i), leg]
    if s.profile.has_slabs:
        ext = _slab_ext(s, 0.78)
        parts.extend([
            G.slab_foot(L, L + sv, 0.0, sh, ext, ext),
            G.slab_foot(L, L + sv, cap, sh, ext, 0.0, top=True),
            G.slab_foot(R - sd * 1.15, R, 0.0, sh, ext * 0.55, ext * 0.5),
        ])
    return _finish(G.intersect(G.union_all(parts), G.rect(L - 50.0, 0.0, R + 50.0, cap)), s)


def build_S(s: StyleConfig) -> pathops.Path:
    L, R = s.left + 8.0 * s.wx, s.right - 8.0 * s.wx
    mx, cap, ov = s.mid_x, s.cap_height, s.overshoot
    sv, sh = s.sv, s.sh
    if s.profile.is_octagonal:
        # Chamfered sci-fi HUD 'S' with crisp flat waist bar
        c = 82.0 * s.wx
        mid = cap * 0.52
        xl, xr = L + sv * 0.5, R - sv * 0.5
        pts = [
            (xr, cap - 158.0),
            (xr, cap - c),
            (xr - c * 0.72, cap - sh * 0.5),
            (xl + c * 0.72, cap - sh * 0.5),
            (xl, cap - c),
            (xl, mid + c * 0.65),
            (xl + c * 0.65, mid),
            (xr - c * 0.65, mid),
            (xr, mid - c * 0.65),
            (xr, c),
            (xr - c * 0.72, sh * 0.5),
            (xl + c * 0.72, sh * 0.5),
            (xl, c),
            (xl, 165.0),
        ]
        return _finish(G.stroke_aniso(G.polyline(pts), sv, sh, cap=pathops.LineCap.BUTT_CAP, join=pathops.LineJoin.MITER_JOIN, miter_limit=4.0), s)

    top_y, bot_y, mid_y = cap + ov - sh * 0.5, -ov + sh * 0.5, cap * 0.525
    xl, xr = L + sv * 0.5, R - sv * 0.5
    dx = 128.0 * s.wx
    cl = G.cubic_chain(
        (xr - 8.0 * s.wx, cap - 146.0),
        [
            ((xr - 8.0 * s.wx, top_y - 6.0), (mx + dx, top_y), (mx - 6.0 * s.wx, top_y)),
            ((mx - dx, top_y), (xl + 8.0 * s.wx, top_y - 10.0), (xl + 8.0 * s.wx, mid_y + 148.0)),
            ((xl + 8.0 * s.wx, mid_y + 28.0), (xl + 46.0 * s.wx, mid_y + 14.0), (mx + 4.0 * s.wx, mid_y)),
            ((xr - 46.0 * s.wx, mid_y - 16.0), (xr, mid_y - 34.0), (xr, bot_y + 154.0)),
            ((xr, bot_y + 10.0), (mx + dx * 1.04, bot_y), (mx + 4.0 * s.wx, bot_y)),
            ((mx - dx * 1.04, bot_y), (xl, bot_y + 10.0), (xl, 162.0)),
        ],
    )
    return _finish(G.stroke_aniso(cl, sv, sh, cap=_cap_style(s)), s)


def build_T(s: StyleConfig) -> pathops.Path:
    L, R = s.wide_bearing + 6.0 * s.wx, s.advance - (s.wide_bearing + 6.0 * s.wx)
    mx, cap, sv, sh = s.mid_x, s.cap_height, s.sv, s.sh
    parts = [_vstem(mx - sv * 0.5, 0.0, cap, sv, s), _hbar(L, R, cap - sh, cap, s)]
    if s.profile.has_slabs:
        ext = _slab_ext(s, 0.90)
        parts.extend([
            G.slab_foot(mx - sv * 0.5, mx + sv * 0.5, 0.0, sh, ext, ext),
            G.rect(L, cap - sh - 40.0, L + sh * 0.86, cap),
            G.rect(R - sh * 0.86, cap - sh - 40.0, R, cap),
        ])
    return _finish(G.union_all(parts), s)


def build_U(s: StyleConfig) -> pathops.Path:
    L, R = s.left + 4.0 * s.wx, s.right - 4.0 * s.wx
    cap, ov, sv, sh, k = s.cap_height, s.overshoot, s.sv, s.sh, s.super_k
    sb = _sh_bot(s, 0.92)
    octa = s.profile.is_octagonal
    rx, ry = 182.0 * s.wx, 188.0
    o = G.bowl_box(L, -ov, R, cap, rx=rx, ry=ry, k=k, octagonal=octa, r_tl=(0, 0), r_tr=(0, 0))
    i = G.bowl_box(L + sv, -ov + sb, R - sv, cap + 40.0, rx=max(rx - sv * 0.94, 18.0), ry=max(ry - sb * 0.94, 18.0), k=k * 0.95, octagonal=octa, r_tl=(0, 0), r_tr=(0, 0))
    parts = [G.diff(o, i)]
    if s.profile.has_slabs:
        ext = _slab_ext(s, 0.70)
        parts.append(G.slab_foot(L, L + sv, cap, sh, ext, ext, top=True))
        parts.append(G.slab_foot(R - sv, R, cap, sh, ext, ext, top=True))
    elif s.profile.rounded_caps:
        parts.append(G.circle(L + sv * 0.5, cap - sv * 0.42, sv * 0.44))
        parts.append(G.circle(R - sv * 0.5, cap - sv * 0.42, sv * 0.44))
    return _finish(G.union_all(parts), s)


def build_V(s: StyleConfig) -> pathops.Path:
    L = s.wide_bearing + 6.0 * s.wx
    R = s.advance - L
    mx, cap, sv, sh, sd = s.mid_x, s.cap_height, s.sv, s.sh, s.sd
    apex_half = sv * 0.50
    parts = [
        G.diag_bar(L + sd * 0.55, cap, mx - apex_half + sd * 0.28, 0.0, sd, "horizontal"),
        G.diag_bar(R - sd * 0.55, cap, mx + apex_half - sd * 0.28, 0.0, sd, "horizontal"),
        G.rect(mx - apex_half, 0.0, mx + apex_half, sh),
    ]
    if s.profile.has_slabs:
        ext = _slab_ext(s, 0.72)
        parts.append(G.slab_foot(L, L + sd * 1.15, cap, sh, ext * 0.6, ext * 0.75, top=True))
        parts.append(G.slab_foot(R - sd * 1.15, R, cap, sh, ext * 0.75, ext * 0.6, top=True))
    res = G.union_all(parts)
    if s.profile.has_inktraps:
        res = G.diff(res, G.inktrap_wedge(mx, sh * 1.35, sv * 0.42, sh * 0.95, pointing_up=False))
    return _finish(res, s)


def build_W(s: StyleConfig) -> pathops.Path:
    L = s.wide_bearing - 6.0 * s.wx
    R = s.advance - L
    mx, cap, sd = s.mid_x, s.cap_height, s.sd * 0.88
    mid_top = cap * 0.84
    lx = L + (mx - L) * 0.48
    rx = R - (R - mx) * 0.48
    res = G.intersect(G.union_all([
        G.diag_bar(L + sd * 0.52, cap, lx, 0.0, sd, "horizontal"),
        G.diag_bar(lx + sd * 0.14, 0.0, mx - sd * 0.14, mid_top, sd * 0.94, "horizontal"),
        G.diag_bar(mx + sd * 0.14, mid_top, rx - sd * 0.14, 0.0, sd * 0.94, "horizontal"),
        G.diag_bar(rx, 0.0, R - sd * 0.52, cap, sd, "horizontal"),
    ]), G.rect(L - 10.0, 0.0, R + 10.0, cap))
    if s.profile.has_inktraps:
        res = G.diff(res, G.inktrap_wedge(mx, mid_top - s.sh * 1.25, s.sv * 0.34, s.sh * 0.85, pointing_up=True))
    return _finish(res, s)


def build_X(s: StyleConfig) -> pathops.Path:
    L, R = s.left, s.right
    cap, sd, sh = s.cap_height, s.sd, s.sh
    parts = [
        G.diag_bar(L + sd * 0.55, 0.0, R - sd * 0.55, cap, sd, "horizontal"),
        G.diag_bar(L + sd * 0.55, cap, R - sd * 0.55, 0.0, sd, "horizontal"),
    ]
    if s.profile.has_slabs:
        ext = _slab_ext(s, 0.62)
        parts.extend([
            G.slab_foot(L, L + sd * 1.1, 0.0, sh, ext, ext),
            G.slab_foot(R - sd * 1.1, R, 0.0, sh, ext, ext),
            G.slab_foot(L, L + sd * 1.1, cap, sh, ext, ext, top=True),
            G.slab_foot(R - sd * 1.1, R, cap, sh, ext, ext, top=True),
        ])
    return _finish(G.union_all(parts), s)


def build_Y(s: StyleConfig) -> pathops.Path:
    L, R = s.wide_bearing + 6.0 * s.wx, s.advance - (s.wide_bearing + 6.0 * s.wx)
    mx, cap, sv, sh, sd = s.mid_x, s.cap_height, s.sv, s.sh, s.sd
    jy = cap * 0.45
    parts = [
        _vstem(mx - sv * 0.5, 0.0, jy + sh * 0.5, sv, s),
        G.diag_bar(L + sd * 0.55, cap, mx - sv * 0.14, jy, sd, "horizontal"),
        G.diag_bar(R - sd * 0.55, cap, mx + sv * 0.14, jy, sd, "horizontal"),
    ]
    if s.profile.has_slabs:
        ext = _slab_ext(s, 0.85)
        parts.extend([
            G.slab_foot(mx - sv * 0.5, mx + sv * 0.5, 0.0, sh, ext, ext),
            G.slab_foot(L, L + sd * 1.1, cap, sh, ext * 0.6, ext * 0.6, top=True),
            G.slab_foot(R - sd * 1.1, R, cap, sh, ext * 0.6, ext * 0.6, top=True),
        ])
    return _finish(G.intersect(G.union_all(parts), G.rect(L - 40.0, 0.0, R + 40.0, cap)), s)


def build_Z(s: StyleConfig) -> pathops.Path:
    L, R = s.left + 4.0 * s.wx, s.right - 4.0 * s.wx
    cap, sh, sd = s.cap_height, s.sh, s.sd
    sb = _sh_bot(s, 0.92)
    parts = [
        _hbar(L, R, cap - sh, cap, s),
        _hbar(L, R, 0.0, sb, s),
        G.diag_bar(R - sd * 0.58, cap - sh * 0.35, L + sd * 0.58, sb * 0.35, sd, "horizontal"),
    ]
    if s.profile.has_slabs:
        parts.extend([
            G.rect(L, cap - sh - 38.0, L + sh * 0.86, cap),
            G.rect(R - sh * 0.86, 0.0, R, sh + 38.0),
        ])
    return _finish(G.intersect(G.union_all(parts), G.rect(L, 0.0, R, cap)), s)


# ---------------------------------------------------------------------------
# LOWERCASE a - z
# ---------------------------------------------------------------------------

def build_a(s: StyleConfig) -> pathops.Path:
    L, R = s.left + 8.0 * s.wx, s.right - 8.0 * s.wx
    xh, ov = s.x_height, s.overshoot
    sv, sh, thin, k = s.sv, s.sh, s.thin, s.super_k
    sb = _sh_bot(s, 0.90)
    octa = s.profile.is_octagonal

    if s.is_italic or s.profile.single_story_a:
        # True single-story 'a' (italic OR dyslexia-friendly upright single-story 'a' in Veloflux)
        rx, ry = 172.0 * s.wx, 166.0
        o = G.bowl_box(L, -ov, R, xh + ov, rx=rx, ry=ry, k=k, octagonal=octa, r_tr=(0, 0), r_br=(0, 0))
        i = G.bowl_box(L + sv, sb - ov, R - sv, xh + ov - sh, rx=max(rx - sv * 0.94, 16.0), ry=max(ry - sb * 0.94, 16.0), k=k * 0.95, octagonal=octa, r_tr=(0, 0), r_br=(0, 0))
        parts = [_vstem(R - sv, 108.0 if s.is_italic else 64.0, xh, sv, s, anchor_base=False), G.diff(o, i)]
        if s.is_italic:
            parts.append(_italic_exit_foot(R - sv, s))
        else:
            # Distinct gentle rightward exit flick so single-story 'a' never resembles 'o' or 'd'
            cl = G.cubic_chain(
                (R - sv * 0.5, 118.0),
                [((R - sv * 0.5, 22.0), (R - sv * 0.3, sb * 0.45), (R + 30.0 * s.wx, sb * 0.48))],
            )
            parts.append(G.stroke_aniso(cl, sv, sb * 0.92, cap=_cap_style(s)))
        return _finish(G.union_all(parts), s)

    # Classic double-story 'a'
    rx_t, ry_t = 166.0 * s.wx, 150.0
    arch = G.arch_top_right(L + 10.0 * s.wx, R, 0.0, xh + ov, sv, sh, rx=rx_t, ry=ry_t, k=k, join_drop=32.0, octagonal=octa)
    arch = G.diff(arch, G.rect(L - 20.0, -40.0, L + sv + 20.0, xh - 146.0))
    bowl_top = xh * 0.585
    brx, bry = 148.0 * s.wx, 128.0
    bo = G.bowl_box(L, -ov, R, bowl_top, rx=brx, ry=bry, k=k, octagonal=octa, r_tr=(0, 0), r_br=(0, 0))
    bi = G.bowl_box(L + sv, sb - ov, R - sv, bowl_top - thin, rx=max(brx - sv * 0.94, 16.0), ry=max(bry - sb * 0.94, 16.0), k=k * 0.95, octagonal=octa, r_tr=(0, 0), r_br=(0, 0))
    parts = [arch, G.diff(bo, bi)]
    if s.profile.has_slabs or s.profile.anti_mirror:
        parts.append(G.slab_foot(R - sv, R, 0.0, sb, 0.0, _slab_ext(s, 0.65)))
    elif s.profile.rounded_caps:
        parts.append(G.circle(L + 10.0 * s.wx + sv * 0.5, xh - 146.0, sv * 0.42))
    return _finish(G.union_all(parts), s)


def build_b(s: StyleConfig) -> pathops.Path:
    L, R = s.left + 4.0 * s.wx, s.right - 2.0 * s.wx
    xh, asc, ov = s.x_height, s.ascender, s.overshoot
    sv, sh, k = s.sv, s.sh, s.super_k
    sb = _sh_bot(s, 0.94)
    octa = s.profile.is_octagonal
    rx, ry = 176.0 * s.wx, 170.0
    o = G.bowl_box(L, -ov, R, xh + ov, rx=rx, ry=ry, k=k, octagonal=octa, r_tl=(0, 0), r_bl=(0, 0))
    i = G.bowl_box(L + sv, sb - ov, R - sv, xh + ov - sh, rx=max(rx - sv * 0.94, 16.0), ry=max(ry - sb * 0.94, 16.0), k=k * 0.95, octagonal=octa, r_tl=(0, 0), r_bl=(0, 0))
    parts = [_vstem(L, 0.0, asc, sv, s, chisel_top=True), G.diff(o, i)]
    if s.profile.has_slabs:
        parts.append(G.slab_foot(L, L + sv, asc, sh, _slab_ext(s, 0.85), 0.0, top=True))
    if s.profile.anti_mirror:
        # Distinct flat bottom-left anchor spur on 'b' (breaks b/d mirror symmetry!)
        parts.append(G.slab_foot(L, L + sv, 0.0, sb * 0.90, _slab_ext(s, 0.78), 0.0))
    return _finish(G.union_all(parts), s)


def build_c(s: StyleConfig) -> pathops.Path:
    L, R = s.left + 4.0 * s.wx, s.right - 4.0 * s.wx
    xh, ov = s.x_height, s.overshoot
    sb = _sh_bot(s, 0.92)
    ring = G.oval_ring(L, -ov, R, xh + ov, s.sv, s.sh, rx=176.0 * s.wx, ry=170.0, k=s.super_k, octagonal=s.profile.is_octagonal, sh_bot=sb)
    ap_lo = 0.21 if s.profile.wide_aperture else 0.26
    ap_hi = 0.79 if s.profile.wide_aperture else 0.74
    if s.profile.terminal_style == "angled":
        cut = G.polygon([
            (s.mid_x + 16.0 * s.wx, xh * (ap_lo + 0.045)),
            (R + 40.0, xh * (ap_lo - 0.045)),
            (R + 40.0, xh * (ap_hi + 0.045)),
            (s.mid_x + 16.0 * s.wx, xh * (ap_hi - 0.045)),
        ])
    else:
        cut = G.rect(s.mid_x + 22.0 * s.wx, xh * ap_lo, R + 40.0, xh * ap_hi)
    res = G.diff(ring, cut)
    if s.profile.rounded_caps:
        res = G.union_all([res, G.circle(R - s.sv * 0.5, xh * ap_hi, s.sv * 0.44), G.circle(R - s.sv * 0.5, xh * ap_lo, s.sv * 0.44)])
    return _finish(res, s)


def build_d(s: StyleConfig) -> pathops.Path:
    L, R = s.left + 2.0 * s.wx, s.right - 4.0 * s.wx
    xh, asc, ov = s.x_height, s.ascender, s.overshoot
    sv, sh, k = s.sv, s.sh, s.super_k
    sb = _sh_bot(s, 0.94)
    octa = s.profile.is_octagonal
    rx, ry = 176.0 * s.wx, 170.0
    o = G.bowl_box(L, -ov, R, xh + ov, rx=rx, ry=ry, k=k, octagonal=octa, r_tr=(0, 0), r_br=(0, 0))
    i = G.bowl_box(L + sv, sb - ov, R - sv, xh + ov - sh, rx=max(rx - sv * 0.94, 16.0), ry=max(ry - sb * 0.94, 16.0), k=k * 0.95, octagonal=octa, r_tr=(0, 0), r_br=(0, 0))
    if s.is_italic:
        parts = [_vstem(R - sv, 108.0, asc, sv, s, chisel_top=True, anchor_base=False), G.diff(o, i), _italic_exit_foot(R - sv, s)]
    elif s.profile.anti_mirror:
        # Distinct anti-mirroring 'd': top-left ascender flag + smooth bottom-right curved exit tail!
        tail_cl = G.cubic_chain(
            (R - sv * 0.5, 118.0),
            [((R - sv * 0.5, 22.0), (R - sv * 0.25, sb * 0.45), (R + 34.0 * s.wx, sb * 0.50))],
        )
        parts = [
            _vstem(R - sv, 64.0, asc, sv, s, chisel_top=True, anchor_base=False),
            G.diff(o, i),
            G.slab_foot(R - sv, R, asc, sh * 0.92, _slab_ext(s, 0.88), 0.0, top=True),
            G.stroke_aniso(tail_cl, sv, sb * 0.92, cap=_cap_style(s)),
        ]
    else:
        parts = [_vstem(R - sv, 0.0, asc, sv, s, chisel_top=True), G.diff(o, i)]
        if s.profile.has_slabs:
            ext = _slab_ext(s, 0.80)
            parts.extend([G.slab_foot(R - sv, R, asc, sh, ext, 0.0, top=True), G.slab_foot(R - sv, R, 0.0, sh, 0.0, ext)])
    return _finish(G.union_all(parts), s)


def build_e(s: StyleConfig) -> pathops.Path:
    L, R = s.left + 2.0 * s.wx, s.right - 2.0 * s.wx
    xh, ov = s.x_height, s.overshoot
    sv, sh, thin = s.sv, s.sh, s.thin
    sb = _sh_bot(s, 0.92)
    octa = s.profile.is_octagonal
    rx, ry = 176.0 * s.wx, 170.0
    ring = G.oval_ring(L, -ov, R, xh + ov, sv, sh, rx=rx, ry=ry, k=s.super_k, octagonal=octa, sh_bot=sb)
    bar_y = xh * (0.545 if s.profile.wide_aperture else 0.515)
    ap_lo = 0.20 if s.profile.wide_aperture else 0.255
    if s.profile.terminal_style == "angled":
        cut = G.polygon([(s.mid_x + 18.0 * s.wx, xh * (ap_lo + 0.03)), (R + 40.0, xh * (ap_lo - 0.04)), (R + 40.0, bar_y), (s.mid_x + 18.0 * s.wx, bar_y)])
    else:
        cut = G.rect(s.mid_x + 22.0 * s.wx, xh * ap_lo, R + 40.0, bar_y)
    base = G.diff(ring, cut)
    cross = G.rect(L + sv * 0.5, bar_y - thin * 0.5, R, bar_y + thin * 0.5)
    outer_clip = G.bowl_box(L, -ov, R, xh + ov, rx=rx, ry=ry, k=s.super_k, octagonal=octa)
    res = G.intersect(G.union_all([base, cross]), outer_clip)
    if s.profile.rounded_caps:
        res = G.union_all([res, G.circle(R - sv * 0.5, xh * ap_lo, sv * 0.42)])
    return _finish(res, s)


def build_f(s: StyleConfig) -> pathops.Path:
    mx = s.mid_x
    xh, asc, ov = s.x_height, s.ascender, s.overshoot
    sv, sh, k = s.sv, s.sh, s.super_k
    octa = s.profile.is_octagonal
    stem_x = mx - sv * 0.65
    top_right = s.right - 12.0 * s.wx

    hr = 140.0 * min(1.0, s.wx * 1.05)
    o = G.bowl_box(stem_x, 0.0, top_right + 12.0 * s.wx, asc + ov, rx=hr, ry=hr, k=k, octagonal=octa, r_bl=(0, 0), r_br=(0, 0), r_tr=(0, 0))
    i = G.bowl_box(stem_x + sv, -40.0, top_right + 60.0, asc + ov - sh, rx=max(hr - sv * 0.94, 16.0), ry=max(hr - sh * 0.94, 16.0), k=k * 0.95, octagonal=octa, r_bl=(0, 0), r_br=(0, 0), r_tr=(0, 0))
    hook = G.diff(G.diff(o, i), G.rect(stem_x + sv + 1.0, -50.0, top_right + 80.0, asc + ov - sh - 2.0))
    cross = _hbar(s.left + 20.0 * s.wx, top_right - 14.0 * s.wx, xh - sh, xh, s)
    parts = [hook, cross]

    if s.is_italic:
        tl = s.left - 8.0 * s.wx
        tr = 128.0 * min(1.0, s.wx * 1.05)
        to = G.bowl_box(tl, -172.0, stem_x + sv, 120.0, rx=tr, ry=tr, k=k, octagonal=octa, r_tl=(0, 0), r_tr=(0, 0), r_bl=(0, 0))
        ti = G.bowl_box(tl - 40.0, -172.0 + sh, stem_x, 160.0, rx=max(tr - sv * 0.94, 16.0), ry=max(tr - sh * 0.94, 16.0), k=k * 0.95, octagonal=octa, r_tl=(0, 0), r_tr=(0, 0), r_bl=(0, 0))
        tail = G.diff(G.diff(to, ti), G.rect(tl - 60.0, -172.0 + sh + 2.0, stem_x - 1.0, 200.0))
        parts.append(tail)
    elif s.profile.has_slabs:
        ext = _slab_ext(s, 0.95)
        parts.append(G.slab_foot(stem_x, stem_x + sv, 0.0, sh, ext, ext))
    elif s.profile.rounded_caps:
        parts.append(G.circle(top_right + 10.0 * s.wx, asc + ov - sh * 0.5, sh * 0.46))

    return _finish(G.union_all(parts), s)


def build_g(s: StyleConfig) -> pathops.Path:
    L, R = s.left + 4.0 * s.wx, s.right - 4.0 * s.wx
    xh, desc, ov = s.x_height, s.descender, s.overshoot
    sv, sh, k = s.sv, s.sh, s.super_k
    octa = s.profile.is_octagonal

    # True double-story 'g' for Runewake & Emberfen (in upright; single-story in italic!)
    if s.profile.g_style == "double" and not s.is_italic:
        # Upper bowl cleanly proportioned (y: xh*0.40 .. xh+ov)
        ub_l, ub_r = L + 34.0 * s.wx, R - 42.0 * s.wx
        ub_bot = xh * 0.40
        ub_top = xh + ov
        u_ring = G.oval_ring(ub_l, ub_bot, ub_r, ub_top, sv * 0.86, sh * 0.84, rx=126.0 * s.wx, ry=118.0, k=k)
        # Characteristic top-right ear
        ear = _hbar(ub_r - 36.0 * s.wx, R + 8.0 * s.wx, xh - sh * 0.68, xh + 4.0, s)
        # Lower closed loop sitting right up to baseline waist (y: desc-ov .. 118)
        lb_top = 118.0
        l_ring = G.oval_ring(L - 2.0 * s.wx, desc - ov, R + 2.0 * s.wx, lb_top, sv * 0.86, sh * 0.84, rx=164.0 * s.wx, ry=134.0, k=k)
        # Smooth S-link connecting left underside of upper bowl into upper-left rim of lower loop
        neck_cl = G.cubic_chain(
            (ub_l + 76.0 * s.wx, ub_bot + sh * 0.36),
            [((L + 16.0 * s.wx, ub_bot - 14.0), (L + 14.0 * s.wx, lb_top + 12.0), (L + 106.0 * s.wx, lb_top - sh * 0.42))],
        )
        neck = G.stroke_aniso(neck_cl, sv * 0.82, sh * 0.80, cap=_cap_style(s))
        return _finish(G.union_all([u_ring, ear, neck, l_ring]), s)

    # Single-story 'g'
    rx, ry = 172.0 * s.wx, 164.0
    o = G.bowl_box(L, 2.0 - ov, R, xh + ov, rx=rx, ry=ry, k=k, octagonal=octa, r_tr=(0, 0), r_br=(0, 0))
    i = G.bowl_box(L + sv, 2.0 - ov + sh, R - sv, xh + ov - sh, rx=max(rx - sv * 0.94, 16.0), ry=max(ry - sh * 0.94, 16.0), k=k * 0.95, octagonal=octa, r_tr=(0, 0), r_br=(0, 0))
    bowl = G.diff(o, i)

    hrx, hry = 174.0 * s.wx, 152.0
    do = G.bowl_box(L + 8.0 * s.wx, desc - ov, R, xh, rx=hrx, ry=hry, k=k, octagonal=octa, r_tl=(0, 0), r_tr=(0, 0))
    di = G.bowl_box(L + 8.0 * s.wx + sv, desc - ov + sh, R - sv, xh + 40.0, rx=max(hrx - sv * 0.94, 16.0), ry=max(hry - sh * 0.94, 16.0), k=k * 0.95, octagonal=octa, r_tl=(0, 0), r_tr=(0, 0))
    hook = G.diff(G.diff(do, di), G.rect(L - 40.0, desc + 108.0, R - sv - 1.0, xh + 60.0))
    return _finish(G.union_all([bowl, hook]), s)


def build_h(s: StyleConfig) -> pathops.Path:
    L, R = s.left + 8.0 * s.wx, s.right - 8.0 * s.wx
    xh, asc, ov = s.x_height, s.ascender, s.overshoot
    sv, sh, k = s.sv, s.sh, s.super_k
    vstem = _vstem(L, 0.0, asc, sv, s, chisel_top=True)
    arch = G.arch_top_right(L, R, 108.0 if s.is_italic else 0.0, xh + ov, sv, sh, rx=164.0 * s.wx, ry=158.0, k=k, octagonal=s.profile.is_octagonal)
    parts = [vstem, arch]
    if s.is_italic:
        parts.append(_italic_exit_foot(R - sv, s))
    elif s.profile.has_slabs:
        ext = _slab_ext(s, 0.72)
        parts.extend([
            G.slab_foot(L, L + sv, asc, sh, ext, 0.0, top=True),
            G.slab_foot(L, L + sv, 0.0, sh, ext, ext),
            G.slab_foot(R - sv, R, 0.0, sh, ext, ext),
        ])
    return _finish(G.union_all(parts), s)


def build_i(s: StyleConfig) -> pathops.Path:
    mx, xh, ov = s.mid_x, s.x_height, s.overshoot
    sv, sh = s.sv, s.sh
    stem_l = mx - sv * 0.42
    top_flag = _hbar(stem_l - 122.0 * s.wx, stem_l + sv, xh - sh, xh, s)
    dot_y = min(xh + 148.0, s.ascender - 56.0)
    dot_p = G.dot_styled(stem_l + sv * 0.5, dot_y, sv * 1.40, s.profile.dot_style)
    if s.is_italic:
        return _finish(G.union_all([_vstem(stem_l, 108.0, xh, sv, s), top_flag, _italic_exit_foot(stem_l, s), dot_p]), s)
    bot_serif = _hbar(stem_l - 124.0 * s.wx, stem_l + sv + 124.0 * s.wx, 0.0, sh, s)
    return _finish(G.union_all([_vstem(stem_l, 0.0, xh, sv, s), top_flag, bot_serif, dot_p]), s)


def build_j(s: StyleConfig) -> pathops.Path:
    mx, xh, desc, ov = s.mid_x, s.x_height, s.descender, s.overshoot
    sv, sh, k = s.sv, s.sh, s.super_k
    octa = s.profile.is_octagonal
    stem_r = mx + 88.0 * s.wx
    stem_l = stem_r - sv
    top_flag = _hbar(stem_l - 134.0 * s.wx, stem_r, xh - sh, xh, s)
    dot_y = min(xh + 148.0, s.ascender - 56.0)
    dot_p = G.dot_styled(stem_l + sv * 0.5, dot_y, sv * 1.40, s.profile.dot_style)

    hl = s.left + 16.0 * s.wx
    hr = 146.0 * min(1.0, s.wx * 1.05)
    o = G.bowl_box(hl, desc - ov, stem_r, xh, rx=hr, ry=hr, k=k, octagonal=octa, r_tl=(0, 0), r_tr=(0, 0), r_bl=(0, 0))
    i = G.bowl_box(hl - 40.0, desc - ov + sh, stem_l, xh + 40.0, rx=max(hr - sv * 0.94, 16.0), ry=max(hr - sh * 0.94, 16.0), k=k * 0.95, octagonal=octa, r_tl=(0, 0), r_tr=(0, 0), r_bl=(0, 0))
    hook = G.diff(G.diff(o, i), G.rect(hl - 60.0, desc - ov + sh + 2.0, stem_l - 1.0, xh + 60.0))
    return _finish(G.union_all([hook, top_flag, dot_p]), s)


def build_k(s: StyleConfig) -> pathops.Path:
    L, R = s.left + 12.0 * s.wx, s.right - 2.0 * s.wx
    xh, asc, sv, sh, sd = s.x_height, s.ascender, s.sv, s.sh, s.sd * 0.96
    vstem = _vstem(L, 0.0, asc, sv, s, chisel_top=True)
    jx, jy = L + sv * 0.65, xh * 0.40
    up = G.diag_bar(jx, jy, R - sd * 0.45, xh, sd, "horizontal")
    t = 0.28
    bx = jx + (R - sd * 0.45 - jx) * t
    by = jy + (xh - jy) * t
    dn = G.diag_bar(bx, by, R - sd * 0.40, 0.0, sd * 1.02, "horizontal")
    parts = [vstem, up, dn]
    if s.profile.has_slabs:
        ext = _slab_ext(s, 0.72)
        parts.extend([
            G.slab_foot(L, L + sv, asc, sh, ext, 0.0, top=True),
            G.slab_foot(L, L + sv, 0.0, sh, ext, ext),
            G.slab_foot(R - sd * 1.15, R, 0.0, sh, ext * 0.6, ext * 0.4),
        ])
    res = G.intersect(G.union_all(parts), G.rect(L - 50.0, 0.0, R + 50.0, asc))
    if s.profile.has_inktraps:
        res = G.diff(res, G.inktrap_wedge(L + sv + 12.0 * s.wx, jy - 6.0, sv * 0.34, sh * 0.85, pointing_up=False))
    return _finish(res, s)


def build_l(s: StyleConfig) -> pathops.Path:
    mx, asc, ov = s.mid_x, s.ascender, s.overshoot
    sv, sh, k = s.sv, s.sh, s.super_k
    octa = s.profile.is_octagonal
    if s.profile.has_slabs:
        stem_l = mx - sv * 0.44
        return _finish(G.union_all([
            _vstem(stem_l, 0.0, asc, sv, s),
            _hbar(stem_l - 126.0 * s.wx, stem_l + sv, asc - sh, asc, s),
            _hbar(stem_l - 126.0 * s.wx, stem_l + sv + 132.0 * s.wx, 0.0, sh, s),
        ]), s)
    stem_l = mx - sv * 0.78
    top_flag = _hbar(stem_l - 118.0 * s.wx, stem_l + sv, asc - sh, asc, s)
    foot_r = s.right - 18.0 * s.wx
    fr = 134.0 * min(1.0, s.wx * 1.05)
    o = G.bowl_box(stem_l, -ov, foot_r, asc, rx=fr, ry=fr, k=k, octagonal=octa, r_tl=(0, 0), r_tr=(0, 0), r_br=(0, 0))
    i = G.bowl_box(stem_l + sv, sh - ov, foot_r + 50.0, asc + 40.0, rx=max(fr - sv * 0.94, 16.0), ry=max(fr - sh * 0.94, 16.0), k=k * 0.95, octagonal=octa, r_tl=(0, 0), r_tr=(0, 0), r_br=(0, 0))
    body = G.diff(G.diff(o, i), G.rect(stem_l + sv + 1.0, sh - ov + 2.0, foot_r + 60.0, asc + 60.0))
    parts = [body, top_flag]
    if s.profile.rounded_caps:
        parts.append(G.circle(foot_r - 2.0, sh * 0.5 - ov, sh * 0.46))
    return _finish(G.union_all(parts), s)


def build_m(s: StyleConfig) -> pathops.Path:
    L = s.wide_bearing - 4.0 * s.wx
    R = s.advance - L
    xh, ov = s.x_height, s.overshoot
    sv, sh, k = s.sv * 0.87, s.sh * 0.91, s.super_k
    octa = s.profile.is_octagonal
    mid_l = s.mid_x - sv * 0.5
    vstem = _vstem(L, 0.0, xh, sv, s, chisel_top=True)
    rx = 104.0 * s.wx
    a1 = G.arch_top_right(L, mid_l + sv, 0.0, xh + ov, sv, sh, rx=rx, ry=134.0, k=k, join_drop=40.0, octagonal=octa)
    a2 = G.arch_top_right(mid_l, R, 108.0 if s.is_italic else 0.0, xh + ov, sv, sh, rx=rx, ry=134.0, k=k, join_drop=40.0, octagonal=octa)
    parts = [vstem, a1, a2]
    if s.is_italic:
        parts.append(_italic_exit_foot(R - sv, s))
    elif s.profile.has_slabs:
        ext = _slab_ext(s, 0.46)
        parts.extend([
            G.slab_foot(L, L + sv, xh, sh, ext, 0.0, top=True),
            G.slab_foot(L, L + sv, 0.0, sh, ext, ext),
            G.slab_foot(mid_l, mid_l + sv, 0.0, sh, ext, ext),
            G.slab_foot(R - sv, R, 0.0, sh, ext, ext),
        ])
    return _finish(G.union_all(parts), s)


def build_n(s: StyleConfig) -> pathops.Path:
    L, R = s.left + 8.0 * s.wx, s.right - 8.0 * s.wx
    xh, ov = s.x_height, s.overshoot
    sv, sh, k = s.sv, s.sh, s.super_k
    vstem = _vstem(L, 0.0, xh, sv, s, chisel_top=True)
    arch = G.arch_top_right(L, R, 108.0 if s.is_italic else 0.0, xh + ov, sv, sh, rx=164.0 * s.wx, ry=158.0, k=k, octagonal=s.profile.is_octagonal)
    parts = [vstem, arch]
    if s.is_italic:
        parts.append(_italic_exit_foot(R - sv, s))
    elif s.profile.has_slabs:
        ext = _slab_ext(s, 0.72)
        parts.extend([
            G.slab_foot(L, L + sv, xh, sh, ext, 0.0, top=True),
            G.slab_foot(L, L + sv, 0.0, sh, ext, ext),
            G.slab_foot(R - sv, R, 0.0, sh, ext, ext),
        ])
    elif s.profile.anti_mirror:
        # Distinct top-left entry spur on 'n' (breaks n/u rotational symmetry!)
        parts.append(G.slab_foot(L, L + sv, xh, sh * 0.88, _slab_ext(s, 0.78), 0.0, top=True))
        if s.profile.bottom_weight >= 1.15:
            parts.append(_vstem(R - sv, 0.0, xh * 0.48, sv, s, anchor_base=True))
    return _finish(G.union_all(parts), s)


def build_o(s: StyleConfig) -> pathops.Path:
    L, R = s.left, s.right
    xh, ov = s.x_height, s.overshoot
    sb = _sh_bot(s, 0.94)
    return _finish(
        G.oval_ring(L, -ov, R, xh + ov, s.sv, s.sh, rx=180.0 * s.wx, ry=174.0, k=s.super_k, octagonal=s.profile.is_octagonal, sh_bot=sb),
        s,
    )


def build_p(s: StyleConfig) -> pathops.Path:
    L, R = s.left + 4.0 * s.wx, s.right - 2.0 * s.wx
    xh, desc, ov = s.x_height, s.descender, s.overshoot
    sv, sh, k = s.sv, s.sh, s.super_k
    sb = _sh_bot(s, 0.90)
    octa = s.profile.is_octagonal
    rx, ry = 176.0 * s.wx, 170.0
    o = G.bowl_box(L, -ov, R, xh + ov, rx=rx, ry=ry, k=k, octagonal=octa, r_tl=(0, 0), r_bl=(0, 0))
    i = G.bowl_box(L + sv, sb - ov, R - sv, xh + ov - sh, rx=max(rx - sv * 0.94, 16.0), ry=max(ry - sb * 0.94, 16.0), k=k * 0.95, octagonal=octa, r_tl=(0, 0), r_bl=(0, 0))
    parts = [_vstem(L, desc, xh, sv, s, chisel_top=True, anchor_base=False), G.diff(o, i)]
    if s.profile.has_slabs:
        ext = _slab_ext(s, 0.76)
        parts.extend([G.slab_foot(L, L + sv, xh, sh, ext, 0.0, top=True), G.slab_foot(L, L + sv, desc, sh, ext, ext)])
    elif s.profile.anti_mirror:
        # Distinct top-left stem flag & flat symmetric descender foot on 'p' (breaks p/q mirror symmetry!)
        ext = _slab_ext(s, 0.78)
        parts.extend([G.slab_foot(L, L + sv, xh, sh * 0.90, ext, 0.0, top=True), G.slab_foot(L, L + sv, desc, sb * 0.85, ext * 0.7, ext * 0.7)])
    return _finish(G.union_all(parts), s)


def build_q(s: StyleConfig) -> pathops.Path:
    L, R = s.left + 2.0 * s.wx, s.right - 4.0 * s.wx
    xh, desc, ov = s.x_height, s.descender, s.overshoot
    sv, sh, k = s.sv, s.sh, s.super_k
    sb = _sh_bot(s, 0.90)
    octa = s.profile.is_octagonal
    rx, ry = 176.0 * s.wx, 170.0
    o = G.bowl_box(L, -ov, R, xh + ov, rx=rx, ry=ry, k=k, octagonal=octa, r_tr=(0, 0), r_br=(0, 0))
    i = G.bowl_box(L + sv, sb - ov, R - sv, xh + ov - sh, rx=max(rx - sv * 0.94, 16.0), ry=max(ry - sb * 0.94, 16.0), k=k * 0.95, octagonal=octa, r_tr=(0, 0), r_br=(0, 0))
    parts = [_vstem(R - sv, desc, xh, sv, s, anchor_base=False), G.diff(o, i)]
    if s.profile.has_slabs:
        ext = _slab_ext(s, 0.76)
        parts.append(G.slab_foot(R - sv, R, desc, sh, ext, ext))
    elif s.profile.anti_mirror:
        # Signature dyslexia-friendly rightward upward-flicking descender tail on 'q' (never mirrors 'p' or '9'!)
        q_tail = G.cubic_chain(
            (R - sv * 0.45, desc + 36.0),
            [((R - sv * 0.10, desc + 6.0), (R + 28.0 * s.wx, desc + 24.0), (R + 48.0 * s.wx, desc + 96.0))],
        )
        parts.append(G.stroke_aniso(q_tail, sv * 0.92, sh * 0.92, cap=_cap_style(s)))
    return _finish(G.union_all(parts), s)


def build_r(s: StyleConfig) -> pathops.Path:
    L = s.left + 56.0 * s.wx
    R = s.right - 4.0 * s.wx
    xh, ov = s.x_height, s.overshoot
    sv, sh, k = s.sv, s.sh, s.super_k
    vstem = _vstem(L, 0.0, xh, sv, s, chisel_top=True)
    arch = G.arch_top_right(L, R + 34.0 * s.wx, 0.0, xh + ov, sv, sh, rx=160.0 * s.wx, ry=158.0, k=k, octagonal=s.profile.is_octagonal)
    arch = G.diff(arch, G.rect(L + sv + 36.0 * s.wx, -40.0, R + 80.0, xh - 108.0))
    arch = G.intersect(arch, G.rect(L, 0.0, R, xh + ov + 20.0))
    parts = [vstem, arch]
    if s.profile.has_slabs:
        ext = _slab_ext(s, 0.95)
        parts.extend([G.slab_foot(L, L + sv, 0.0, sh, ext, ext * 1.15), G.slab_foot(L, L + sv, xh, sh, ext * 0.9, 0.0, top=True)])
    elif s.profile.rounded_caps:
        parts.append(G.circle(R - 4.0, xh + ov - sh * 0.55, sh * 0.44))
    return _finish(G.union_all(parts), s)


def build_s(s: StyleConfig) -> pathops.Path:
    L, R = s.left + 10.0 * s.wx, s.right - 10.0 * s.wx
    mx, xh, ov = s.mid_x, s.x_height, s.overshoot
    sv, sh = s.sv, s.sh
    if s.profile.is_octagonal:
        c = 70.0 * s.wx
        mid = xh * 0.52
        xl, xr = L + sv * 0.5, R - sv * 0.5
        pts = [
            (xr, xh - 126.0),
            (xr, xh - c),
            (xr - c * 0.72, xh - sh * 0.5),
            (xl + c * 0.72, xh - sh * 0.5),
            (xl, xh - c),
            (xl, mid + c * 0.62),
            (xl + c * 0.62, mid),
            (xr - c * 0.62, mid),
            (xr, mid - c * 0.62),
            (xr, c),
            (xr - c * 0.72, sh * 0.5),
            (xl + c * 0.72, sh * 0.5),
            (xl, c),
            (xl, 132.0),
        ]
        return _finish(G.stroke_aniso(G.polyline(pts), sv * 0.97, sh * 0.97, cap=pathops.LineCap.BUTT_CAP, join=pathops.LineJoin.MITER_JOIN, miter_limit=4.0), s)

    top_y, bot_y, mid_y = xh + ov - sh * 0.5, -ov + sh * 0.5, xh * 0.52
    xl_t, xr_t = L + sv * 0.5 + 10.0 * s.wx, R - sv * 0.5 - 8.0 * s.wx
    xl_b, xr_b = L + sv * 0.5, R - sv * 0.5
    dx = 124.0 * s.wx
    cl = G.cubic_chain(
        (xr_t, xh - 116.0),
        [
            ((xr_t, top_y - 6.0), (mx + dx, top_y), (mx - 6.0 * s.wx, top_y)),
            ((mx - dx, top_y), (xl_t, top_y - 10.0), (xl_t, mid_y + 110.0)),
            ((xl_t, mid_y + 24.0), (xl_t + 40.0 * s.wx, mid_y + 12.0), (mx + 4.0 * s.wx, mid_y)),
            ((xr_b - 40.0 * s.wx, mid_y - 14.0), (xr_b, mid_y - 28.0), (xr_b, bot_y + 114.0)),
            ((xr_b, bot_y + 10.0), (mx + dx * 1.05, bot_y), (mx + 4.0 * s.wx, bot_y)),
            ((mx - dx * 1.05, bot_y), (xl_b, bot_y + 10.0), (xl_b, 128.0)),
        ],
    )
    return _finish(G.stroke_aniso(cl, sv * 0.97, sh * 0.97, cap=_cap_style(s)), s)


def build_t(s: StyleConfig) -> pathops.Path:
    mx, xh, ov = s.mid_x, s.x_height, s.overshoot
    top_y = min(s.cap_height - 36.0, xh + 158.0)
    sv, sh, k = s.sv, s.sh, s.super_k
    octa = s.profile.is_octagonal
    stem_l = mx - sv * 0.78
    foot_r = s.right - 18.0 * s.wx
    fr = 134.0 * min(1.0, s.wx * 1.05)
    o = G.bowl_box(stem_l, -ov, foot_r, top_y, rx=fr, ry=fr, k=k, octagonal=octa, r_tl=(0, 0), r_tr=(0, 0), r_br=(0, 0))
    i = G.bowl_box(stem_l + sv, sh - ov, foot_r + 50.0, top_y + 40.0, rx=max(fr - sv * 0.94, 16.0), ry=max(fr - sh * 0.94, 16.0), k=k * 0.95, octagonal=octa, r_tl=(0, 0), r_tr=(0, 0), r_br=(0, 0))
    body = G.diff(G.diff(o, i), G.rect(stem_l + sv + 1.0, sh - ov + 2.0, foot_r + 60.0, top_y + 60.0))
    cross = _hbar(s.left + 16.0 * s.wx, foot_r - 12.0 * s.wx, xh - sh, xh, s)
    parts = [body, cross]
    if s.profile.rounded_caps:
        parts.append(G.circle(stem_l + sv * 0.5, top_y - sv * 0.40, sv * 0.44))
        parts.append(G.circle(foot_r - 2.0, sh * 0.5 - ov, sh * 0.44))
    return _finish(G.union_all(parts), s)


def build_u(s: StyleConfig) -> pathops.Path:
    L, R = s.left + 8.0 * s.wx, s.right - 8.0 * s.wx
    xh, ov, sv, sh, k = s.x_height, s.overshoot, s.sv, s.sh, s.super_k
    sb = _sh_bot(s, 0.92)
    inv = G.arch_top_right(L, R, 0.0, xh + ov, sv, sb, rx=164.0 * s.wx, ry=158.0, k=k, octagonal=s.profile.is_octagonal)
    inv = G.mirror_y(inv, xh * 0.5)
    inv = G.mirror_x(inv, s.mid_x)
    parts = [inv]
    if s.is_italic:
        parts.extend([_vstem(R - sv, 108.0, xh, sv, s, anchor_base=False), _italic_exit_foot(R - sv, s)])
    elif s.profile.anti_mirror:
        # Distinct curved bottom-right exit foot on 'u' (never mirrors/rotates into 'n'!)
        u_tail = G.cubic_chain(
            (R - sv * 0.5, 118.0),
            [((R - sv * 0.5, 22.0), (R - sv * 0.25, sb * 0.45), (R + 30.0 * s.wx, sb * 0.48))],
        )
        parts.extend([_vstem(R - sv, 64.0, xh, sv, s, anchor_base=False), G.stroke_aniso(u_tail, sv, sb * 0.92, cap=_cap_style(s))])
    else:
        parts.append(_vstem(R - sv, 0.0, xh, sv, s, chisel_top=True))
        if s.profile.has_slabs:
            ext = _slab_ext(s, 0.72)
            parts.extend([
                G.slab_foot(L, L + sv, xh, sh, ext, 0.0, top=True),
                G.slab_foot(R - sv, R, xh, sh, ext, 0.0, top=True),
                G.slab_foot(R - sv, R, 0.0, sh, 0.0, ext),
            ])
    return _finish(G.union_all(parts), s)


def build_v(s: StyleConfig) -> pathops.Path:
    L, R = s.left - 6.0 * s.wx, s.right + 6.0 * s.wx
    mx, xh, sd, sv, sh = s.mid_x, s.x_height, s.sd * 0.97, s.sv, s.sh
    apex_half = sv * 0.46
    parts = [
        G.diag_bar(L + sd * 0.55, xh, mx - apex_half + sd * 0.28, 0.0, sd, "horizontal"),
        G.diag_bar(R - sd * 0.55, xh, mx + apex_half - sd * 0.28, 0.0, sd, "horizontal"),
        G.rect(mx - apex_half, 0.0, mx + apex_half, sh * 0.9),
    ]
    if s.profile.has_slabs:
        ext = _slab_ext(s, 0.65)
        parts.append(G.slab_foot(L, L + sd * 1.1, xh, sh, ext * 0.6, ext * 0.6, top=True))
        parts.append(G.slab_foot(R - sd * 1.1, R, xh, sh, ext * 0.6, ext * 0.6, top=True))
    res = G.union_all(parts)
    if s.profile.has_inktraps:
        res = G.diff(res, G.inktrap_wedge(mx, sh * 1.2, sv * 0.36, sh * 0.85, pointing_up=False))
    return _finish(res, s)


def build_w(s: StyleConfig) -> pathops.Path:
    L = s.wide_bearing - 8.0 * s.wx
    R = s.advance - L
    mx, xh, sd = s.mid_x, s.x_height, s.sd * 0.87
    mid_top = xh * 0.84
    lx = L + (mx - L) * 0.48
    rx = R - (R - mx) * 0.48
    res = G.intersect(G.union_all([
        G.diag_bar(L + sd * 0.52, xh, lx, 0.0, sd, "horizontal"),
        G.diag_bar(lx + sd * 0.14, 0.0, mx - sd * 0.14, mid_top, sd * 0.94, "horizontal"),
        G.diag_bar(mx + sd * 0.14, mid_top, rx - sd * 0.14, 0.0, sd * 0.94, "horizontal"),
        G.diag_bar(rx, 0.0, R - sd * 0.52, xh, sd, "horizontal"),
    ]), G.rect(L - 10.0, 0.0, R + 10.0, xh))
    if s.profile.has_inktraps:
        res = G.diff(res, G.inktrap_wedge(mx, mid_top - s.sh * 1.15, s.sv * 0.30, s.sh * 0.78, pointing_up=True))
    return _finish(res, s)


def build_x(s: StyleConfig) -> pathops.Path:
    L, R = s.left - 2.0 * s.wx, s.right + 2.0 * s.wx
    xh, sd, sh = s.x_height, s.sd * 0.96, s.sh
    parts = [
        G.diag_bar(L + sd * 0.55, 0.0, R - sd * 0.55, xh, sd, "horizontal"),
        G.diag_bar(L + sd * 0.55, xh, R - sd * 0.55, 0.0, sd, "horizontal"),
    ]
    if s.profile.has_slabs:
        ext = _slab_ext(s, 0.55)
        parts.extend([
            G.slab_foot(L, L + sd * 1.05, 0.0, sh, ext, ext),
            G.slab_foot(R - sd * 1.05, R, 0.0, sh, ext, ext),
            G.slab_foot(L, L + sd * 1.05, xh, sh, ext, ext, top=True),
            G.slab_foot(R - sd * 1.05, R, xh, sh, ext, ext, top=True),
        ])
    return _finish(G.union_all(parts), s)


def build_y(s: StyleConfig) -> pathops.Path:
    L, R = s.left - 6.0 * s.wx, s.right + 6.0 * s.wx
    mx, xh, desc, ov = s.mid_x, s.x_height, s.descender, s.overshoot
    sd, sh = s.sd * 0.96, s.sh
    d1 = G.diag_bar(L + sd * 0.52, xh, mx - sd * 0.12, 12.0, sd, "horizontal")
    cl = G.cubic_chain(
        (R - sd * 0.52, xh),
        [
            ((mx + 20.0 * s.wx, 62.0), (mx - 12.0 * s.wx, -52.0), (mx - 48.0 * s.wx, -148.0)),
            ((mx - 84.0 * s.wx, desc - ov + sh * 0.5), (mx - 134.0 * s.wx, desc - ov + sh * 0.5), (L + 22.0 * s.wx, desc - ov + sh * 0.5)),
        ],
    )
    sweep = G.stroke_aniso(cl, sd * 0.98, sh * 0.96, cap=_cap_style(s))
    return _finish(G.intersect(G.union_all([d1, sweep]), G.rect(L - 40.0, desc - ov - 20.0, R + 40.0, xh)), s)


def build_z(s: StyleConfig) -> pathops.Path:
    L, R = s.left + 6.0 * s.wx, s.right - 6.0 * s.wx
    xh, sh, sd = s.x_height, s.sh, s.sd * 0.96
    parts = [
        _hbar(L, R, xh - sh, xh, s),
        _hbar(L, R, 0.0, sh, s),
        G.diag_bar(R - sd * 0.58, xh - sh * 0.35, L + sd * 0.58, sh * 0.35, sd, "horizontal"),
    ]
    if s.profile.has_slabs:
        parts.extend([G.rect(L, xh - sh - 30.0, L + sh * 0.82, xh), G.rect(R - sh * 0.82, 0.0, R, sh + 30.0)])
    return _finish(G.intersect(G.union_all(parts), G.rect(L, 0.0, R, xh)), s)


# ---------------------------------------------------------------------------
# DIGITS 0 - 9
# ---------------------------------------------------------------------------

def build_zero(s: StyleConfig, variant: str) -> pathops.Path:
    L, R = s.left + 2.0 * s.wx, s.right - 2.0 * s.wx
    cap, ov = s.cap_height, s.overshoot
    sb = _sh_bot(s, 0.90)
    octa = s.profile.is_octagonal
    rx, ry = 186.0 * s.wx, 192.0
    ring = G.oval_ring(L, -ov, R, cap + ov, s.sv, s.sh, rx=rx, ry=ry, k=s.super_k, octagonal=octa, sh_bot=sb)
    if variant == "slashed":
        slash = G.diag_bar(L + s.sv * 0.72, 118.0, R - s.sv * 0.72, cap - 118.0, s.hair, "perp")
        outer_clip = G.bowl_box(L, -ov, R, cap + ov, rx=rx, ry=ry, k=s.super_k, octagonal=octa)
        return _finish(G.union_all([ring, G.intersect(slash, outer_clip)]), s)
    elif variant == "barred":
        # Arcane horizontal center bar (Runewake Mono default)
        inner_w = (R - L) - 2.0 * s.sv
        bw = inner_w * 0.66
        bar_p = _hbar(s.mid_x - bw * 0.5, s.mid_x + bw * 0.5, cap * 0.50 - s.hair * 0.52, cap * 0.50 + s.hair * 0.52, s)
        return _finish(G.union_all([ring, bar_p]), s)
    else:
        inner_w = (R - L) - 2.0 * s.sv
        dot_d = min(s.sv * 1.40, inner_w * 0.54)
        return _finish(G.union_all([ring, G.dot_styled(s.mid_x, cap * 0.50, dot_d, s.profile.dot_style)]), s)


def build_one(s: StyleConfig) -> pathops.Path:
    mx, cap, sv, sh = s.mid_x, s.cap_height, s.sv, s.sh
    stem_l = mx - sv * 0.34
    vstem = _vstem(stem_l, 0.0, cap, sv, s)
    base = _hbar(s.left + 38.0 * s.wx, s.right - 30.0 * s.wx, 0.0, sh, s)
    flag_x = s.left + 44.0 * s.wx
    flag = G.polygon([
        (stem_l, cap),
        (stem_l + sv * 0.2, cap),
        (stem_l + sv * 0.2, cap - sh * 1.15),
        (flag_x, cap - 165.0),
        (flag_x, cap - 165.0 + sh * 1.08),
    ])
    return _finish(G.union_all([vstem, base, flag]), s)


def build_two(s: StyleConfig) -> pathops.Path:
    L, R = s.left + 6.0 * s.wx, s.right - 6.0 * s.wx
    mx, cap, ov, sv, sh = s.mid_x, s.cap_height, s.overshoot, s.sv, s.sh
    if s.profile.is_octagonal:
        c = 84.0 * s.wx
        pts = [
            (L + sv * 0.5, cap - 175.0),
            (L + sv * 0.5, cap - c),
            (L + c, cap - sh * 0.5),
            (R - c, cap - sh * 0.5),
            (R - sv * 0.5, cap - c),
            (R - sv * 0.5, cap * 0.54),
            (L + sv * 0.5, sh * 0.65),
        ]
        body = G.stroke_aniso(G.polyline(pts), sv, sh, cap=pathops.LineCap.BUTT_CAP, join=pathops.LineJoin.MITER_JOIN, miter_limit=4.0)
        return _finish(G.intersect(G.union_all([body, G.rect(L, 0.0, R, sh)]), G.rect(L, 0.0, R + 10.0, cap + 10.0)), s)

    top_y = cap + ov - sh * 0.5
    xr, xl = R - sv * 0.5, L + sv * 0.5
    dx = 135.0 * s.wx
    cl = G.cubic_chain(
        (xl + 4.0 * s.wx, cap - 180.0),
        [
            ((xl + 4.0 * s.wx, top_y - 6.0), (mx - dx, top_y), (mx, top_y)),
            ((mx + dx * 1.02, top_y), (xr, top_y - 10.0), (xr, cap - 185.0)),
            ((xr, cap - 320.0), (mx + 22.0 * s.wx, 265.0), (L + sv * 0.48, sh * 0.52)),
        ],
    )
    return _finish(G.intersect(G.union_all([G.stroke_aniso(cl, sv, sh, cap=_cap_style(s)), _hbar(L, R, 0.0, sh, s)]), G.rect(L, 0.0, R + 20.0, cap + ov + 10.0)), s)


def build_three(s: StyleConfig) -> pathops.Path:
    L, R = s.left + 10.0 * s.wx, s.right - 4.0 * s.wx
    mx, cap, ov, sv, sh, thin = s.mid_x, s.cap_height, s.overshoot, s.sv, s.sh, s.thin
    mid_y = cap * 0.53
    if s.profile.is_octagonal:
        c = 72.0 * s.wx
        p1 = G.polyline([
            (L + 16.0 * s.wx, cap - sh * 0.5),
            (R - c, cap - sh * 0.5),
            (R - sv * 0.5 - 12.0 * s.wx, cap - c),
            (R - sv * 0.5 - 12.0 * s.wx, mid_y + c * 0.7),
            (R - c - 12.0 * s.wx, mid_y),
            (mx - 24.0 * s.wx, mid_y),
        ])
        p2 = G.polyline([
            (mx - 24.0 * s.wx, mid_y),
            (R - c, mid_y),
            (R - sv * 0.5, mid_y - c * 0.75),
            (R - sv * 0.5, c),
            (R - c, sh * 0.5),
            (L + c, sh * 0.5),
            (L + sv * 0.5, c),
            (L + sv * 0.5, 148.0),
        ])
        return _finish(G.union_all([
            G.stroke_aniso(p1, sv * 0.97, sh * 0.97, cap=pathops.LineCap.BUTT_CAP, join=pathops.LineJoin.MITER_JOIN),
            G.stroke_aniso(p2, sv * 0.98, sh * 0.98, cap=pathops.LineCap.BUTT_CAP, join=pathops.LineJoin.MITER_JOIN),
        ]), s)

    top_y, bot_y = cap + ov - sh * 0.5, -ov + sh * 0.5
    xr_t, xr_b = R - sv * 0.5 - 16.0 * s.wx, R - sv * 0.5
    xl = L + sv * 0.5
    dx = 128.0 * s.wx
    cl_t = G.cubic_chain(
        (xl + 14.0 * s.wx, cap - 144.0),
        [
            ((xl + 22.0 * s.wx, top_y - 6.0), (mx - dx, top_y), (mx - 6.0 * s.wx, top_y)),
            ((mx + dx, top_y), (xr_t, top_y - 10.0), (xr_t, mid_y + 162.0)),
            ((xr_t, mid_y + 14.0), (mx + dx * 0.95, mid_y), (mx - 26.0 * s.wx, mid_y)),
        ],
    )
    cl_b = G.cubic_chain(
        (mx - 26.0 * s.wx, mid_y),
        [
            ((mx + dx * 1.06, mid_y), (xr_b, mid_y - 16.0), (xr_b, bot_y + 172.0)),
            ((xr_b, bot_y + 10.0), (mx + dx * 1.06, bot_y), (mx - 4.0 * s.wx, bot_y)),
            ((mx - dx * 1.03, bot_y), (xl, bot_y + 10.0), (xl, 158.0)),
        ],
    )
    return _finish(G.union_all([
        G.stroke_aniso(cl_t, sv * 0.97, sh * 0.97, cap=_cap_style(s)),
        G.stroke_aniso(cl_b, sv * 0.98, sh * 0.98, cap=_cap_style(s)),
        G.bar(mx - 28.0 * s.wx, mx + 46.0 * s.wx, mid_y, thin),
    ]), s)


def build_four(s: StyleConfig) -> pathops.Path:
    L = s.wide_bearing + 6.0 * s.wx
    R = s.advance - (s.wide_bearing + 4.0 * s.wx)
    cap, sv, sh, sd = s.cap_height, s.sv, s.sh, s.sd
    stem_x = R - 106.0 * s.wx - sv * 0.5
    bar_y = 215.0
    return _finish(G.intersect(G.union_all([
        _vstem(stem_x, 0.0, cap, sv, s),
        _hbar(L, R, bar_y - sh * 0.5, bar_y + sh * 0.5, s),
        G.diag_bar(L + sd * 0.45, bar_y + sh * 0.15, stem_x + sv * 0.35, cap, sd * 0.96, "horizontal"),
    ]), G.rect(L, 0.0, R, cap)), s)


def build_five(s: StyleConfig) -> pathops.Path:
    L, R = s.left + 10.0 * s.wx, s.right - 4.0 * s.wx
    mx, cap, ov, sv, sh = s.mid_x, s.cap_height, s.overshoot, s.sv, s.sh
    top_bar = _hbar(L + 14.0 * s.wx, R - 16.0 * s.wx, cap - sh, cap, s)
    upper_stem = G.rect(L + 14.0 * s.wx, 368.0, L + 14.0 * s.wx + sv * 0.94, cap)
    if s.profile.is_octagonal:
        c = 76.0 * s.wx
        pts = [
            (L + 14.0 * s.wx + sv * 0.45, 420.0),
            (R - c, 446.0),
            (R - sv * 0.5, 446.0 - c),
            (R - sv * 0.5, c),
            (R - c, sh * 0.5),
            (L + c, sh * 0.5),
            (L + sv * 0.5, c),
            (L + sv * 0.5, 155.0),
        ]
        belly = G.stroke_aniso(G.polyline(pts), sv, sh, cap=pathops.LineCap.BUTT_CAP, join=pathops.LineJoin.MITER_JOIN)
        return _finish(G.union_all([top_bar, upper_stem, belly]), s)

    belly_top = 456.0
    bot_y = -ov + sh * 0.5
    xr, xl = R - sv * 0.5, L + sv * 0.5
    dx = 132.0 * s.wx
    cl = G.cubic_chain(
        (L + 14.0 * s.wx + sv * 0.45, 378.0),
        [
            ((L + 84.0 * s.wx, belly_top - sh * 0.5), (mx + dx, belly_top - sh * 0.5), (xr, belly_top - 136.0)),
            ((xr, bot_y + 12.0), (mx + dx * 1.04, bot_y), (mx, bot_y)),
            ((mx - dx, bot_y), (xl, bot_y + 12.0), (xl, 162.0)),
        ],
    )
    return _finish(G.union_all([top_bar, upper_stem, G.stroke_aniso(cl, sv, sh, cap=_cap_style(s))]), s)


def build_six(s: StyleConfig) -> pathops.Path:
    L, R = s.left + 4.0 * s.wx, s.right - 4.0 * s.wx
    mx, cap, ov, sv, sh, k = s.mid_x, s.cap_height, s.overshoot, s.sv, s.sh, s.super_k
    sb = _sh_bot(s, 0.92)
    octa = s.profile.is_octagonal
    bowl = G.oval_ring(L, -ov, R, 444.0, sv, sh, rx=180.0 * s.wx, ry=166.0, k=k, octagonal=octa, sh_bot=sb)
    xl = L + sv * 0.5
    if octa:
        pts = [(xl, 265.0), (xl, cap - 135.0), (mx - 20.0 * s.wx, cap - sh * 0.5), (mx + 122.0 * s.wx, cap - sh * 0.5)]
        neck = G.stroke_aniso(G.polyline(pts), sv, sh, cap=pathops.LineCap.BUTT_CAP, join=pathops.LineJoin.MITER_JOIN)
    else:
        cl = G.cubic_chain((xl + 2.0, 255.0), [((xl + 16.0 * s.wx, 485.0), (mx - 36.0 * s.wx, cap - sh * 0.50), (mx + 120.0 * s.wx, cap - sh * 0.50))])
        neck = G.stroke_aniso(cl, sv, sh, cap=_cap_style(s))
    return _finish(G.intersect(G.union_all([bowl, neck]), G.rect(L, -ov - 10.0, R, cap + ov)), s)


def build_seven(s: StyleConfig) -> pathops.Path:
    L, R = s.left + 6.0 * s.wx, s.right - 6.0 * s.wx
    cap, sv, sh, sd = s.cap_height, s.sv, s.sh, s.sd
    top = _hbar(L, R, cap - sh, cap, s)
    st = s.profile.seven_style
    parts = [top]
    if st == "hooked":
        parts.append(G.rect(L, cap - sh - 104.0, L + sv * 0.92, cap))
        parts.append(G.diag_bar(R - sd * 0.50, cap - sh * 0.35, L + (R - L) * 0.34, 0.0, sd * 1.02, "horizontal"))
    elif st == "crossed":
        # European crossed 7 (Pyrelith Mono)
        parts.append(G.diag_bar(R - sd * 0.50, cap - sh * 0.35, L + (R - L) * 0.34, 0.0, sd * 1.02, "horizontal"))
        parts.append(_hbar(L + 84.0 * s.wx, R - 54.0 * s.wx, cap * 0.48 - sh * 0.48, cap * 0.48 + sh * 0.48, s))
    elif st == "straight":
        parts.append(G.diag_bar(R - sd * 0.50, cap - sh * 0.35, L + (R - L) * 0.32, 0.0, sd * 1.02, "horizontal"))
    else:
        cl = G.cubic_chain(
            (R - sv * 0.46, cap - sh * 0.42),
            [((R - 86.0 * s.wx, cap * 0.58), (L + (R - L) * 0.33, cap * 0.32), (L + (R - L) * 0.29, 0.0))],
        )
        parts.append(G.stroke_aniso(cl, sv * 1.02, sh, cap=_cap_style(s)))
    return _finish(G.intersect(G.union_all(parts), G.rect(L, 0.0, R, cap)), s)


def build_eight(s: StyleConfig) -> pathops.Path:
    L, R = s.left + 4.0 * s.wx, s.right - 4.0 * s.wx
    cap, ov, sv, sh, thin, k = s.cap_height, s.overshoot, s.sv, s.sh, s.thin, s.super_k
    sb = _sh_bot(s, 0.90)
    octa = s.profile.is_octagonal
    mid_y = cap * 0.525
    inset = 20.0 * s.wx
    upper = G.oval_ring(L + inset, mid_y - thin * 0.52, R - inset, cap + ov, sv * 0.96, sh * 0.94, rx=156.0 * s.wx, ry=140.0, k=k, octagonal=octa)
    lower = G.oval_ring(L, -ov, R, mid_y + thin * 0.52, sv, sh * 0.96, rx=180.0 * s.wx, ry=154.0, k=k, octagonal=octa, sh_bot=sb)
    return _finish(G.union_all([upper, lower]), s)


def build_nine(s: StyleConfig) -> pathops.Path:
    L, R = s.left + 4.0 * s.wx, s.right - 4.0 * s.wx
    mx, cap, ov, sv, sh, k = s.mid_x, s.cap_height, s.overshoot, s.sv, s.sh, s.super_k
    sb = _sh_bot(s, 0.85)
    octa = s.profile.is_octagonal
    if s.profile.anti_mirror:
        # Distinct non-rotated '9' with crisp diagonal straight-leg descent (never flips into '6'!)
        bowl_bot = cap - 432.0
        bowl = G.oval_ring(L, bowl_bot, R, cap + ov, sv, sh, rx=180.0 * s.wx, ry=166.0, k=k, octagonal=octa)
        leg = G.diag_bar(R - sv * 0.55, bowl_bot + 165.0, L + (R - L) * 0.34, 0.0, s.sd * 1.02, "horizontal")
        parts = [bowl, leg]
        if s.profile.bottom_weight >= 1.15:
            lx = L + (R - L) * 0.34
            parts.append(G.slab_foot(lx - s.sd * 0.55, lx + s.sd * 0.55, 0.0, sb * 0.80, 14.0 * s.wx, 14.0 * s.wx))
        return _finish(G.intersect(G.union_all(parts), G.rect(L, 0.0, R, cap + ov)), s)

    bowl = G.oval_ring(L, -ov, R, 444.0, sv, sh, rx=180.0 * s.wx, ry=166.0, k=k, octagonal=octa)
    xl = L + sv * 0.5
    if octa:
        pts = [(xl, 265.0), (xl, cap - 135.0), (mx - 20.0 * s.wx, cap - sh * 0.5), (mx + 122.0 * s.wx, cap - sh * 0.5)]
        neck = G.stroke_aniso(G.polyline(pts), sv, sh, cap=pathops.LineCap.BUTT_CAP, join=pathops.LineJoin.MITER_JOIN)
    else:
        cl = G.cubic_chain((xl + 2.0, 255.0), [((xl + 16.0 * s.wx, 485.0), (mx - 36.0 * s.wx, cap - sh * 0.50), (mx + 120.0 * s.wx, cap - sh * 0.50))])
        neck = G.stroke_aniso(cl, sv, sh, cap=_cap_style(s))
    six_u = G.intersect(G.union_all([bowl, neck]), G.rect(L, -ov - 10.0, R, cap + ov))
    return _finish(G.rotate(six_u, 180.0, mx, cap * 0.5), s)


def build_all_latin(s: StyleConfig) -> dict[str, pathops.Path]:
    return {
        "A": build_A(s), "B": build_B(s), "C": build_C(s), "D": build_D(s),
        "E": build_E(s), "F": build_F(s), "G": build_G(s), "H": build_H(s),
        "I": build_I(s), "J": build_J(s), "K": build_K(s), "L": build_L(s),
        "M": build_M(s), "N": build_N(s), "O": build_O(s), "P": build_P(s),
        "Q": build_Q(s), "R": build_R(s), "S": build_S(s), "T": build_T(s),
        "U": build_U(s), "V": build_V(s), "W": build_W(s), "X": build_X(s),
        "Y": build_Y(s), "Z": build_Z(s),
        "a": build_a(s), "b": build_b(s), "c": build_c(s), "d": build_d(s),
        "e": build_e(s), "f": build_f(s), "g": build_g(s), "h": build_h(s),
        "i": build_i(s), "j": build_j(s), "k": build_k(s), "l": build_l(s),
        "m": build_m(s), "n": build_n(s), "o": build_o(s), "p": build_p(s),
        "q": build_q(s), "r": build_r(s), "s": build_s(s), "t": build_t(s),
        "u": build_u(s), "v": build_v(s), "w": build_w(s), "x": build_x(s),
        "y": build_y(s), "z": build_z(s),
        "zero": build_zero(s, s.profile.zero_default),
        "zero.alt": build_zero(s, s.profile.zero_alt),
        "one": build_one(s), "two": build_two(s), "three": build_three(s),
        "four": build_four(s), "five": build_five(s), "six": build_six(s),
        "seven": build_seven(s), "eight": build_eight(s), "nine": build_nine(s),
    }
