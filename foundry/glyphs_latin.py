"""Core Latin glyphs (A-Z, a-z, 0-9 + zero alternates) across 11 genuinely distinct architectures.

Each font family expresses a fundamentally different typographic skeleton:
- Duskloom: chunky full-pill rounded circular mono, single-story 'a', cursive italic
- Runewake: classic typewriter slab-serif with big slabs + teardrop ball terminals + 2-story g
- Voidframe: low-slung 650u mechanical 45-deg octagonal HUD polygons across all curved glyphs
- Warpwell: tall soaring 795-cap / 470u ultra-condensed telemetry mono (+28% columns)
- Pyrelith: dramatic 0.48 high-contrast Didone / wedge-chisel editorial mono with inktraps
- Emberfen: airy 485 x-height circular-bowl classic humanist with 795 ascenders & splayed M/W
- Gravhelm: true 1.95x heavy-bottom / 0.76x light-top teardrop gravity dyslexia anchor
- Tachylux: bold Retina hyperlegible asymmetric coding mono with 45-deg sliced open apertures
- Exospan: dramatically wide 700u anti-crowding Retina mono (104u side bearings)
- Navdeck: iconic Eurostile/B612 flat-sided square-screen avionics HUD (k=0.78, 98u strokes)
- Veloflux: true friendly organic handwritten/casual dyslexia mono (curved stems, single-story 'a')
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


def _sh_bot(s: StyleConfig, mult: float = 1.0, max_h: float | None = None) -> float:
    raw = s.sh * (1.0 + (s.profile.bottom_weight - 1.0) * mult)
    if max_h is not None:
        return min(raw, max_h)
    # Keep lowercase/small counters open in SemiBold & Bold while preserving dramatic gravity in Regular/Medium
    return min(raw, s.x_height * 0.315)


def _sh_top(s: StyleConfig) -> float:
    return s.sh * s.profile.top_taper


def _bs(s: StyleConfig) -> str:
    return s.profile.bowl_style


def _slab_ext(s: StyleConfig, mult: float = 1.0) -> float:
    return 44.0 * s.wx * mult * s.profile.slab_scale


def _chisel_top(x0: float, x1: float, y_top: float, sv: float) -> pathops.Path:
    drop = sv * 0.36
    return G.polygon([(x0, y_top - drop), (x1, y_top), (x1, y_top + 10.0), (x0, y_top + 10.0)])


def _has_any_slabs(s: StyleConfig) -> bool:
    return s.profile.has_slabs or s.profile.soft_slabs


def _sf(x_l: float, x_r: float, y: float, sh: float, ext_l: float, ext_r: float, s: StyleConfig, top: bool = False) -> pathops.Path:
    return G.slab_foot(x_l, x_r, y, sh, ext_l, ext_r, top=top, soft=s.profile.soft_slabs)


def _tilt_casual(p: pathops.Path, s: StyleConfig, cx: float, cy: float, sign: float = 1.0) -> pathops.Path:
    if s.profile.casual_tilt == 0.0:
        return p
    return G.rotate(p, s.profile.casual_tilt * sign, cx, cy)


def _vstem(
    x0: float,
    y0: float,
    y1: float,
    sv: float,
    s: StyleConfig,
    chisel_top: bool = False,
    anchor_base: bool = True,
    bow: float = 12.0,
) -> pathops.Path:
    prof = s.profile
    if prof.organic_curve:
        return G.organic_stem(x0, y0, y1, sv, bow=bow * 2.1 * s.wx)

    if anchor_base and prof.top_taper < 0.90 and y0 <= 12.0 and y1 > 180.0:
        return G.gravity_stem(x0, y0, y1, sv, bot_mult=1.52, top_mult=prof.top_taper)

    p = G.rect_styled(x0, y0, x0 + sv, y1, rounded=prof.rounded_caps)

    if anchor_base and prof.bottom_weight >= 1.15 and prof.top_taper >= 0.90 and y0 <= 10.0 and y1 > 180.0:
        extra = sv * min(0.24, (prof.bottom_weight - 1.0) * 0.45)
        h_flare = min(180.0, (y1 - y0) * 0.34)
        flare = G.polygon([
            (x0 - extra * 0.5, y0), (x0 + sv + extra * 0.5, y0),
            (x0 + sv, y0 + h_flare), (x0, y0 + h_flare),
        ])
        p = G.union_all([p, flare])

    if chisel_top and prof.wedge_spurs:
        p = G.union_all([p, G.wedge_spur(x0, y1, sv, s.sh, ext=52.0 * s.wx)])
    elif chisel_top and prof.terminal_style == "chisel":
        p = G.diff(p, _chisel_top(x0 - 2.0, x0 + sv + 2.0, y1, sv))
    return p


def _hbar(x0: float, x1: float, y0: float, y1: float, s: StyleConfig, tilt: float = 8.0) -> pathops.Path:
    if s.profile.organic_curve:
        return G.organic_bar(x0, x1, (y0 + y1) * 0.5, abs(y1 - y0), tilt=tilt * 2.2)
    return G.rect_styled(x0, y0, x1, y1, rounded=s.profile.rounded_caps)


def _italic_exit_foot(x_stem_left: float, s: StyleConfig) -> pathops.Path:
    sv, sh, ov = s.sv, s.sh, s.overshoot
    ext = (62.0 if s.profile.cursive_italic else 44.0) * s.wx
    x0 = x_stem_left
    cx_end = x0 + sv + ext
    lift = 54.0 if s.profile.cursive_italic else 0.0
    cl = G.cubic_chain(
        (x0 + sv * 0.5, 148.0),
        [((x0 + sv * 0.5, 28.0), (x0 + sv * 0.5 + 18.0 * s.wx, sh * 0.45 - ov * 0.35), (cx_end, sh * 0.52 + lift))],
    )
    return G.stroke_aniso(cl, sv, sh * 0.92, cap=_cap_style(s))


def _ball(cx: float, cy: float, s: StyleConfig, mult: float = 0.72) -> pathops.Path:
    """Typewriter teardrop ball terminal (Runewake Mono)."""
    return G.circle(cx, cy, s.sv * mult)


# ---------------------------------------------------------------------------
# UPPERCASE A - Z
# ---------------------------------------------------------------------------

def build_A(s: StyleConfig) -> pathops.Path:
    L = s.wide_bearing + 6.0 * s.wx
    R = s.advance - L
    mx, cap = s.mid_x, s.cap_height
    sv, sh, sd = s.sv, s.sh, s.sd
    apex_half = sv * 0.48
    parts = [
        G.diag_bar(L + sd * 0.55, 0.0, mx - apex_half + sd * 0.28, cap, sd * (0.86 if s.profile.top_taper < 0.9 else 1.0), "horizontal"),
        G.diag_bar(R - sd * 0.55, 0.0, mx + apex_half - sd * 0.28, cap, sd, "horizontal"),
        G.rect(mx - apex_half, cap - _sh_top(s), mx + apex_half, cap),
        _hbar(L + 78.0 * s.wx, R - 78.0 * s.wx, cap * 0.305 - sh * 0.48, cap * 0.305 + sh * 0.48, s, tilt=10.0),
    ]
    if _has_any_slabs(s):
        ext = _slab_ext(s, 0.85)
        parts.append(_sf(L, L + sd * 1.15, 0.0, sh, ext * 0.55, ext * 0.85, s))
        parts.append(_sf(R - sd * 1.15, R, 0.0, sh, ext * 0.85, ext * 0.55, s))
    elif s.profile.top_taper < 0.90:
        sb = _sh_bot(s, 0.72)
        parts.append(G.slab_foot(L, L + sd * 1.15, 0.0, sb * 0.65, 16.0 * s.wx, 20.0 * s.wx))
        parts.append(G.slab_foot(R - sd * 1.15, R, 0.0, sb * 0.65, 20.0 * s.wx, 16.0 * s.wx))
    res = G.union_all(parts)
    if s.profile.has_inktraps:
        res = G.diff(res, G.inktrap_wedge(mx, cap - sh * 1.5, sv * 0.46, sh * 1.35, pointing_up=True))
    return _finish(res, s)


def build_B(s: StyleConfig) -> pathops.Path:
    L = s.left + 8.0 * s.wx
    R_bot = s.right - 2.0 * s.wx
    R_top = R_bot - 22.0 * s.wx
    cap = s.cap_height
    mid = cap * 0.53
    sv, sh, thin, k = s.sv, s.sh, s.thin, s.super_k
    st, sb = _sh_top(s), _sh_bot(s, 0.88)
    bs = _bs(s)

    vstem = _vstem(L, 0.0, cap, sv, s, bow=-10.0)
    tr = 136.0 * min(1.0, s.wx * 1.05)
    top_o = G.bowl_box(L, mid - thin * 0.5, R_top, cap, rx=tr, ry=tr, k=k, bowl_style=bs, r_tl=(0, 0), r_bl=(0, 0))
    ir_t = max(tr - sv * 0.90, 14.0)
    top_i = G.bowl_box(L + sv, mid + thin * 0.5, R_top - sv, cap - st, rx=ir_t, ry=max(tr - st * 0.90, 14.0), k=k * 0.95, bowl_style=bs, r_tl=(0, 0), r_bl=(0, 0))
    br = 150.0 * min(1.0, s.wx * 1.05)
    bot_o = G.bowl_box(L, 0.0, R_bot, mid + thin * 0.5, rx=br, ry=br, k=k, bowl_style=bs, r_tl=(0, 0), r_bl=(0, 0))
    ir_b = max(br - sv * 0.90, 14.0)
    bot_i = G.bowl_box(L + sv, sb, R_bot - sv, mid - thin * 0.5, rx=ir_b, ry=max(br - sb * 0.90, 14.0), k=k * 0.95, bowl_style=bs, r_tl=(0, 0), r_bl=(0, 0))
    parts = [vstem, G.diff(top_o, top_i), G.diff(bot_o, bot_i)]
    if _has_any_slabs(s):
        ext = _slab_ext(s, 0.80)
        parts.append(_sf(L, L + sv, 0.0, sh, ext, 0.0, s))
        parts.append(_sf(L, L + sv, cap, sh, ext, 0.0, s, top=True))
    return _finish(G.union_all(parts), s)


def build_C(s: StyleConfig) -> pathops.Path:
    L, R = s.left, s.right
    cap, ov = s.cap_height, s.overshoot
    rx, ry = 185.0 * s.wx, 190.0
    st, sb = _sh_top(s), _sh_bot(s, 0.94)
    ring = G.oval_ring(L, -ov, R, cap + ov, s.sv, s.sh, rx=rx, ry=ry, k=s.super_k, bowl_style=_bs(s), sh_bot=sb, sh_top=st)
    ap_lo = 0.20 if s.profile.wide_aperture else 0.255
    ap_hi = 0.80 if s.profile.wide_aperture else 0.745
    if s.profile.terminal_style == "angled":
        cut = G.polygon([
            (s.mid_x + 12.0 * s.wx, cap * (ap_lo + 0.055)),
            (R + 40.0, cap * (ap_lo - 0.055)),
            (R + 40.0, cap * (ap_hi + 0.055)),
            (s.mid_x + 12.0 * s.wx, cap * (ap_hi - 0.055)),
        ])
    else:
        cut = G.rect(s.mid_x + 20.0 * s.wx, cap * ap_lo, R + 40.0, cap * ap_hi)
    res = G.diff(ring, cut)
    if s.profile.rounded_caps:
        r_cap = s.sv * 0.46
        res = G.union_all([res, G.circle(R - s.sv * 0.5, cap * ap_hi, r_cap), G.circle(R - s.sv * 0.5, cap * ap_lo, r_cap)])
    elif s.profile.ball_terminals:
        res = G.union_all([res, _ball(R - s.sv * 0.55, cap * ap_hi, s, 0.68), G.rect(R - s.sv, cap * ap_hi - 20.0, R, cap * ap_hi + 32.0)])
    return _finish(res, s)


def build_D(s: StyleConfig) -> pathops.Path:
    L, R = s.left + 4.0 * s.wx, s.right + 2.0 * s.wx
    cap = s.cap_height
    sv, sh, k = s.sv, s.sh, s.super_k
    st, sb = _sh_top(s), _sh_bot(s, 0.92)
    bs = _bs(s)
    rx, ry = 198.0 * s.wx, 215.0
    o = G.bowl_box(L, 0.0, R, cap, rx=rx, ry=ry, k=k, bowl_style=bs, r_tl=(0, 0), r_bl=(0, 0))
    i = G.bowl_box(L + sv, sb, R - sv, cap - st, rx=max(rx - sv * 0.92, 18.0), ry=max(ry - sb * 0.92, 18.0), k=k * 0.95, bowl_style=bs, r_tl=(0, 0), r_bl=(0, 0))
    parts = [G.diff(o, i)]
    if s.profile.top_taper < 0.90:
        parts.append(_vstem(L, 0.0, cap, sv, s))
    if _has_any_slabs(s):
        ext = _slab_ext(s, 0.80)
        parts.append(_sf(L, L + sv, 0.0, sh, ext, 0.0, s))
        parts.append(_sf(L, L + sv, cap, sh, ext, 0.0, s, top=True))
    return _finish(G.union_all(parts), s)


def build_E(s: StyleConfig) -> pathops.Path:
    L = s.narrow_bearing - 6.0 * s.wx
    R = s.advance - (s.narrow_bearing - 14.0 * s.wx)
    cap = s.cap_height
    sv, sh = s.sv, s.sh
    st, sb = _sh_top(s), _sh_bot(s, 0.95)
    parts = [
        _vstem(L, 0.0, cap, sv, s, bow=-10.0),
        _hbar(L, R, cap - st, cap, s, tilt=7.0),
        _hbar(L, R - 32.0 * s.wx, cap * 0.52 - sh * 0.48, cap * 0.52 + sh * 0.48, s, tilt=9.0),
        _hbar(L, R, 0.0, sb, s, tilt=-5.0),
    ]
    if _has_any_slabs(s):
        ext = _slab_ext(s, 0.78)
        parts.extend([
            _sf(L, L + sv, 0.0, sh, ext, 0.0, s),
            _sf(L, L + sv, cap, sh, ext, 0.0, s, top=True),
        ])
        if s.profile.has_slabs:
            parts.extend([
                G.rect(R - sh * 0.90, cap - sh - 54.0, R, cap),
                G.rect(R - sh * 0.90, 0.0, R, sh + 54.0),
            ])
    return _finish(G.union_all(parts), s)


def build_F(s: StyleConfig) -> pathops.Path:
    L = s.narrow_bearing - 4.0 * s.wx
    R = s.advance - (s.narrow_bearing - 16.0 * s.wx)
    cap = s.cap_height
    sv, sh = s.sv, s.sh
    st = _sh_top(s)
    parts = [
        _vstem(L, 0.0, cap, sv, s, bow=-10.0),
        _hbar(L, R, cap - st, cap, s, tilt=7.0),
        _hbar(L, R - 36.0 * s.wx, cap * 0.51 - sh * 0.48, cap * 0.51 + sh * 0.48, s, tilt=9.0),
    ]
    if _has_any_slabs(s):
        ext = _slab_ext(s, 0.84)
        parts.extend([
            _sf(L, L + sv, 0.0, sh, ext, ext, s),
            _sf(L, L + sv, cap, sh, ext, 0.0, s, top=True),
        ])
        if s.profile.has_slabs:
            parts.append(G.rect(R - sh * 0.90, cap - sh - 54.0, R, cap))
    return _finish(G.union_all(parts), s)


def build_G(s: StyleConfig) -> pathops.Path:
    L, R = s.left, s.right
    cap, ov = s.cap_height, s.overshoot
    sv, sh = s.sv, s.sh
    st, sb = _sh_top(s), _sh_bot(s, 0.94)
    rx, ry = 185.0 * s.wx, 190.0
    ring = G.oval_ring(L, -ov, R, cap + ov, sv, sh, rx=rx, ry=ry, k=s.super_k, bowl_style=_bs(s), sh_bot=sb, sh_top=st)
    ap_hi = 0.80 if s.profile.wide_aperture else 0.745
    base = G.diff(ring, G.rect(s.mid_x + 20.0 * s.wx, cap * 0.44, R + 40.0, cap * ap_hi))
    bar_y = cap * 0.455
    spur = _hbar(s.mid_x + 4.0 * s.wx, R, bar_y - sh, bar_y, s, tilt=4.0)
    drop = G.rect(R - sv, 0.0, R, bar_y)
    parts = [base, spur, drop]
    if s.profile.rounded_caps:
        parts.append(G.circle(R - sv * 0.5, cap * ap_hi, sv * 0.46))
    elif s.profile.ball_terminals:
        parts.append(_ball(R - sv * 0.55, cap * ap_hi, s, 0.64))
    return _finish(G.union_all(parts), s)


def build_H(s: StyleConfig) -> pathops.Path:
    L, R = s.left + 8.0 * s.wx, s.right - 8.0 * s.wx
    cap, sv, sh = s.cap_height, s.sv, s.sh
    parts = [
        _vstem(L, 0.0, cap, sv, s, bow=-11.0),
        _vstem(R - sv, 0.0, cap, sv, s, bow=11.0),
        _hbar(L, R, cap * 0.52 - sh * 0.48, cap * 0.52 + sh * 0.48, s, tilt=10.0),
    ]
    if _has_any_slabs(s):
        ext = _slab_ext(s, 0.68)
        for sx in (L, R - sv):
            parts.append(_sf(sx, sx + sv, 0.0, sh, ext, ext, s))
            parts.append(_sf(sx, sx + sv, cap, sh, ext, ext, s, top=True))
    return _finish(G.union_all(parts), s)


def build_I(s: StyleConfig) -> pathops.Path:
    mx, cap, sv, sh = s.mid_x, s.cap_height, s.sv, s.sh
    st, sb = _sh_top(s), _sh_bot(s, 0.94)
    w_bar = 160.0 * s.wx if (s.profile.has_slabs or s.profile.anti_mirror) else 132.0 * s.wx
    return _finish(G.union_all([
        _vstem(mx - sv * 0.5, 0.0, cap, sv, s, bow=9.0),
        _hbar(mx - w_bar, mx + w_bar, cap - st, cap, s, tilt=5.0),
        _hbar(mx - w_bar, mx + w_bar, 0.0, sb, s, tilt=-5.0),
    ]), s)


def build_J(s: StyleConfig) -> pathops.Path:
    L, R = s.left + 10.0 * s.wx, s.right - 16.0 * s.wx
    cap, ov = s.cap_height, s.overshoot
    sv, sh, k = s.sv, s.sh, s.super_k
    sb = _sh_bot(s, 0.94)
    bs = _bs(s)
    rx, ry = 178.0 * s.wx, 185.0
    o = G.bowl_box(L, -ov, R, cap, rx=rx, ry=ry, k=k, bowl_style=bs, r_tl=(0, 0), r_tr=(0, 0))
    i = G.bowl_box(L + sv, -ov + sb, R - sv, cap + 40.0, rx=max(rx - sv * 0.92, 16.0), ry=max(ry - sb * 0.92, 16.0), k=k * 0.95, bowl_style=bs, r_tl=(0, 0), r_tr=(0, 0))
    hook = G.diff(G.diff(o, i), G.rect(L - 40.0, cap * 0.34, R - sv - 1.0, cap + 60.0))
    parts = [hook]
    if s.profile.has_slabs or s.profile.anti_mirror:
        ext = _slab_ext(s, 0.78 if s.profile.has_slabs else 0.72)
        parts.append(G.slab_foot(R - sv, R, cap, _sh_top(s), ext, ext * 0.55, top=True))
    if s.profile.rounded_caps:
        parts.append(G.circle(L + sv * 0.5, cap * 0.34, sv * 0.46))
        parts.append(G.circle(R - sv * 0.5, cap - sv * 0.42, sv * 0.46))
    elif s.profile.ball_terminals:
        parts.append(_ball(L + sv * 0.55, cap * 0.34, s, 0.66))
    return _finish(G.union_all(parts), s)


def build_K(s: StyleConfig) -> pathops.Path:
    L, R = s.left + 10.0 * s.wx, s.right - 2.0 * s.wx
    cap, sv, sh, sd = s.cap_height, s.sv, s.sh, s.sd
    vstem = _vstem(L, 0.0, cap, sv, s, bow=-10.0)
    jx, jy = L + sv * 0.65, cap * 0.41
    if s.profile.organic_curve:
        # Playful curved organic arms (Veloflux)
        cl_u = G.cubic_chain((jx, jy), [((jx + 75.0 * s.wx, jy + 110.0), (R - 95.0 * s.wx, cap - 115.0), (R - sd * 0.45, cap - sv * 0.42))])
        cl_d = G.cubic_chain((jx + 52.0 * s.wx, jy + 78.0), [((R - 95.0 * s.wx, jy - 85.0), (R - 55.0 * s.wx, 95.0), (R - sd * 0.42, sv * 0.42))])
        parts = [vstem, G.stroke_mono(cl_u, sd * 0.96, cap=pathops.LineCap.ROUND_CAP), G.stroke_mono(cl_d, sd, cap=pathops.LineCap.ROUND_CAP)]
        return _finish(G.union_all(parts), s)
    up = G.diag_bar(jx, jy, R - sd * 0.48, cap, sd * (0.78 if s.profile.sh_ratio < 0.6 else 1.0), "horizontal")
    t = 0.29
    bx = jx + (R - sd * 0.48 - jx) * t
    by = jy + (cap - jy) * t
    dn = G.diag_bar(bx, by, R - sd * 0.42, 0.0, sd * 1.02, "horizontal")
    parts = [vstem, up, dn]
    if s.profile.has_slabs:
        ext = _slab_ext(s, 0.68)
        parts.extend([
            G.slab_foot(L, L + sv, 0.0, sh, ext, ext),
            G.slab_foot(L, L + sv, cap, sh, ext, ext, top=True),
            G.slab_foot(R - sd * 1.15, R, 0.0, sh, ext * 0.65, ext * 0.40),
        ])
    res = G.intersect(G.union_all(parts), G.rect(L - 70.0, 0.0, R + 70.0, cap))
    if s.profile.has_inktraps:
        res = G.diff(res, G.inktrap_wedge(L + sv + 14.0 * s.wx, jy - 8.0, sv * 0.42, sh * 1.2, pointing_up=False))
    return _finish(res, s)


def build_L(s: StyleConfig) -> pathops.Path:
    L = s.narrow_bearing - 4.0 * s.wx
    R = s.advance - (s.narrow_bearing - 16.0 * s.wx)
    cap, sv, sh = s.cap_height, s.sv, s.sh
    sb = _sh_bot(s, 0.96)
    parts = [_vstem(L, 0.0, cap, sv, s, bow=-10.0), _hbar(L, R, 0.0, sb, s, tilt=-6.0)]
    if _has_any_slabs(s):
        ext = _slab_ext(s, 0.78)
        parts.extend([
            _sf(L, L + sv, cap, sh, ext, ext, s, top=True),
            _sf(L, L + sv, 0.0, sh, ext, 0.0, s),
        ])
        if s.profile.has_slabs:
            parts.append(G.rect(R - sh * 0.90, 0.0, R, sh + 58.0))
    return _finish(G.union_all(parts), s)


def build_M(s: StyleConfig) -> pathops.Path:
    L = s.wide_bearing + 2.0 * s.wx
    R = s.advance - L
    mx, cap = s.mid_x, s.cap_height
    sv, sh, sd = s.sv * 0.94, s.sh, s.sd * 0.92
    apex_y = cap * s.profile.m_apex_ratio
    if s.profile.splayed_mw:
        # Classic Renaissance splayed M (Emberfen Mono)
        parts = [
            G.diag_bar(L + sd * 0.48, 0.0, L + 54.0 * s.wx, cap, sv * 0.94, "horizontal"),
            G.diag_bar(R - sd * 0.48, 0.0, R - 54.0 * s.wx, cap, sv * 0.94, "horizontal"),
            G.diag_bar(L + 54.0 * s.wx, cap, mx - sd * 0.16, apex_y, sd * 0.90, "horizontal"),
            G.diag_bar(R - 54.0 * s.wx, cap, mx + sd * 0.16, apex_y, sd * 0.90, "horizontal"),
            G.rect(mx - sd * 0.40, apex_y, mx + sd * 0.40, apex_y + sh * 0.92),
        ]
        return _finish(G.intersect(G.union_all(parts), G.rect(L - 30.0, 0.0, R + 30.0, cap)), s)

    parts = [
        _vstem(L, 0.0, cap, sv, s, bow=-9.0),
        _vstem(R - sv, 0.0, cap, sv, s, bow=9.0),
        G.diag_bar(L + sv * 0.55, cap, mx - sd * 0.20, apex_y, sd, "horizontal"),
        G.diag_bar(R - sv * 0.55, cap, mx + sd * 0.20, apex_y, sd * (0.76 if s.profile.sh_ratio < 0.6 else 1.0), "horizontal"),
        G.rect(mx - sd * 0.42, apex_y, mx + sd * 0.42, apex_y + sh * 0.92),
    ]
    if _has_any_slabs(s):
        ext = _slab_ext(s, 0.52)
        parts.extend([
            _sf(L, L + sv, 0.0, sh, ext, ext, s),
            _sf(R - sv, R, 0.0, sh, ext, ext, s),
            _sf(L, L + sv, cap, sh, ext, 0.0, s, top=True),
            _sf(R - sv, R, cap, sh, 0.0, ext, s, top=True),
        ])
    res = G.intersect(G.union_all(parts), G.rect(L - 60.0, 0.0, R + 60.0, cap))
    if s.profile.has_inktraps:
        res = G.diff(res, G.inktrap_wedge(mx, apex_y + sh * 1.25, sv * 0.40, sh * 1.25, pointing_up=False))
    return _finish(res, s)


def build_N(s: StyleConfig) -> pathops.Path:
    L, R = s.left + 6.0 * s.wx, s.right - 6.0 * s.wx
    cap, sv, sh, sd = s.cap_height, s.sv * 0.96, s.sh, s.sd * 0.96
    parts = [
        _vstem(L, 0.0, cap, sv, s, bow=-9.0),
        _vstem(R - sv, 0.0, cap, sv, s, bow=9.0),
        G.diag_bar(L + sv * 0.55, cap, R - sv * 0.55, 0.0, sd, "horizontal"),
    ]
    if _has_any_slabs(s):
        ext = _slab_ext(s, 0.64)
        parts.extend([
            _sf(L, L + sv, 0.0, sh, ext, ext, s),
            _sf(L, L + sv, cap, sh, ext, 0.0, s, top=True),
            _sf(R - sv, R, cap, sh, ext, ext, s, top=True),
        ])
    res = G.intersect(G.union_all(parts), G.rect(L - 60.0, 0.0, R + 60.0, cap))
    if s.profile.has_inktraps:
        res = G.diff(res, G.inktrap_wedge(R - sv - 12.0 * s.wx, sh * 1.8, sv * 0.36, sh * 1.25, pointing_up=False))
    return _finish(res, s)


def build_O(s: StyleConfig) -> pathops.Path:
    L, R = s.left, s.right
    cap, ov = s.cap_height, s.overshoot
    ring = G.oval_ring(L, -ov, R, cap + ov, s.sv, s.sh, rx=186.0 * s.wx, ry=192.0, k=s.super_k, bowl_style=_bs(s), sh_bot=_sh_bot(s, 0.96), sh_top=_sh_top(s))
    return _finish(_tilt_casual(ring, s, s.mid_x, cap * 0.5, sign=-1.0), s)


def build_P(s: StyleConfig) -> pathops.Path:
    L, R = s.left + 8.0 * s.wx, s.right - 2.0 * s.wx
    cap, sv, sh, k = s.cap_height, s.sv, s.sh, s.super_k
    st = _sh_top(s)
    bs = _bs(s)
    bowl_bot = cap * 0.42
    rx = 160.0 * min(1.0, s.wx * 1.05)
    o = G.bowl_box(L, bowl_bot, R, cap, rx=rx, ry=162.0, k=k, bowl_style=bs, r_tl=(0, 0), r_bl=(0, 0))
    i = G.bowl_box(L + sv, bowl_bot + sh, R - sv, cap - st, rx=max(rx - sv * 0.92, 14.0), ry=max(162.0 - sh * 0.92, 14.0), k=k * 0.95, bowl_style=bs, r_tl=(0, 0), r_bl=(0, 0))
    parts = [_vstem(L, 0.0, cap, sv, s, bow=-10.0), G.diff(o, i)]
    if _has_any_slabs(s):
        ext = _slab_ext(s, 0.78)
        parts.extend([_sf(L, L + sv, 0.0, sh, ext, ext, s), _sf(L, L + sv, cap, sh, ext, 0.0, s, top=True)])
    return _finish(G.union_all(parts), s)


def build_Q(s: StyleConfig) -> pathops.Path:
    L, R = s.left, s.right
    cap, ov = s.cap_height, s.overshoot
    ring = G.oval_ring(L, -ov, R, cap + ov, s.sv, s.sh, rx=186.0 * s.wx, ry=192.0, k=s.super_k, bowl_style=_bs(s), sh_bot=_sh_bot(s, 0.92), sh_top=_sh_top(s))
    qstyle = s.profile.q_tail_style
    if qstyle == "slash":
        tail = G.diag_bar(s.mid_x + 12.0 * s.wx, 185.0, R - 4.0 * s.wx, -88.0, s.sd * 0.92, "perp")
    elif qstyle == "chamfer":
        tail = G.union_all([
            G.diag_bar(s.mid_x + 40.0 * s.wx, 128.0, R - 18.0 * s.wx, -78.0, s.sd * 0.90, "perp"),
            G.bar(R - 46.0 * s.wx, R + 16.0 * s.wx, -78.0, s.sh * 0.90),
        ])
    else:
        cl = G.cubic_chain(
            (s.mid_x + 28.0 * s.wx, 118.0),
            [((s.mid_x + 92.0 * s.wx, -48.0), (R - 50.0 * s.wx, -96.0), (R + 14.0 * s.wx, -92.0))],
        )
        tail = G.stroke_aniso(cl, s.sd * 0.92, s.sh * 0.90, cap=_cap_style(s))
    return _finish(G.union_all([ring, tail]), s)


def build_R(s: StyleConfig) -> pathops.Path:
    L, R = s.left + 8.0 * s.wx, s.right - 2.0 * s.wx
    cap, sv, sh, sd, k = s.cap_height, s.sv, s.sh, s.sd, s.super_k
    st = _sh_top(s)
    bs = _bs(s)
    bowl_bot = cap * 0.44
    rx = 156.0 * min(1.0, s.wx * 1.05)
    o = G.bowl_box(L, bowl_bot, R - 6.0 * s.wx, cap, rx=rx, ry=158.0, k=k, bowl_style=bs, r_tl=(0, 0), r_bl=(0, 0))
    i = G.bowl_box(L + sv, bowl_bot + sh, R - 6.0 * s.wx - sv, cap - st, rx=max(rx - sv * 0.92, 14.0), ry=max(158.0 - sh * 0.92, 14.0), k=k * 0.95, bowl_style=bs, r_tl=(0, 0), r_bl=(0, 0))
    if s.profile.organic_curve:
        cl = G.cubic_chain((s.mid_x + 12.0 * s.wx, bowl_bot + sh * 0.4), [((R - 90.0 * s.wx, bowl_bot * 0.55), (R - 50.0 * s.wx, 85.0), (R - sd * 0.45, sv * 0.42))])
        leg = G.stroke_mono(cl, sd, cap=pathops.LineCap.ROUND_CAP)
    else:
        leg = G.diag_bar(s.mid_x + 12.0 * s.wx, bowl_bot + sh * 0.45, R - sd * 0.45, 0.0, sd * 1.02, "horizontal")
    parts = [_vstem(L, 0.0, cap, sv, s, bow=-10.0), G.diff(o, i), leg]
    if _has_any_slabs(s):
        ext = _slab_ext(s, 0.72)
        parts.extend([
            _sf(L, L + sv, 0.0, sh, ext, ext, s),
            _sf(L, L + sv, cap, sh, ext, 0.0, s, top=True),
            _sf(R - sd * 1.15, R, 0.0, sh, ext * 0.50, ext * 0.50, s),
        ])
    return _finish(G.intersect(G.union_all(parts), G.rect(L - 60.0, 0.0, R + 60.0, cap)), s)


def build_S(s: StyleConfig) -> pathops.Path:
    L, R = s.left + 8.0 * s.wx, s.right - 8.0 * s.wx
    mx, cap, ov = s.mid_x, s.cap_height, s.overshoot
    sv, sh = s.sv, s.sh
    if s.profile.is_octagonal:
        c = 82.0 * s.wx
        mid = cap * 0.52
        xl, xr = L + sv * 0.5, R - sv * 0.5
        pts = [
            (xr, cap - 152.0), (xr, cap - c), (xr - c * 0.72, cap - sh * 0.5),
            (xl + c * 0.72, cap - sh * 0.5), (xl, cap - c), (xl, mid + c * 0.65),
            (xl + c * 0.65, mid), (xr - c * 0.65, mid), (xr, mid - c * 0.65),
            (xr, c), (xr - c * 0.72, sh * 0.5), (xl + c * 0.72, sh * 0.5),
            (xl, c), (xl, 158.0),
        ]
        return _finish(G.stroke_aniso(G.polyline(pts), sv, sh, cap=pathops.LineCap.BUTT_CAP, join=pathops.LineJoin.MITER_JOIN, miter_limit=4.0), s)

    if s.profile.is_eurostile:
        mid = cap * 0.52
        rx, ry = 84.0 * s.wx, 82.0
        top_box = G.diff(
            G.squircle(L, mid - sh * 0.48, R, cap, rx=rx, ry=ry, k=0.80),
            G.squircle(L + sv, mid + sh * 0.48, R - sv, cap - sh, rx=max(rx - sv * 0.72, 10.0), ry=max(ry - sh * 0.72, 10.0), k=0.76),
        )
        top_box = G.diff(top_box, G.rect(s.mid_x, mid + sh * 0.48, R + 20.0, cap - 155.0))
        bot_box = G.diff(
            G.squircle(L, 0.0, R, mid + sh * 0.48, rx=rx, ry=ry, k=0.80),
            G.squircle(L + sv, _sh_bot(s, 0.85), R - sv, mid - sh * 0.48, rx=max(rx - sv * 0.72, 10.0), ry=max(ry - sh * 0.72, 10.0), k=0.76),
        )
        bot_box = G.diff(bot_box, G.rect(L - 20.0, 155.0, s.mid_x, mid - sh * 0.48))
        return _finish(G.union_all([top_box, bot_box]), s)

    sb = _sh_bot(s, 0.85)
    st = _sh_top(s)
    top_y, bot_y, mid_y = cap + ov - st * 0.5, -ov + sb * 0.5, cap * 0.525
    xl, xr = L + sv * 0.5, R - sv * 0.5
    dx = 128.0 * s.wx
    cl_top = G.cubic_chain(
        (xr - 8.0 * s.wx, cap - 146.0),
        [
            ((xr - 8.0 * s.wx, top_y - 6.0), (mx + dx, top_y), (mx - 6.0 * s.wx, top_y)),
            ((mx - dx, top_y), (xl + 8.0 * s.wx, top_y - 10.0), (xl + 8.0 * s.wx, mid_y + 148.0)),
            ((xl + 8.0 * s.wx, mid_y + 28.0), (xl + 46.0 * s.wx, mid_y + 14.0), (mx + 4.0 * s.wx, mid_y)),
        ],
    )
    cl_bot = G.cubic_chain(
        (mx + 4.0 * s.wx, mid_y),
        [
            ((xr - 46.0 * s.wx, mid_y - 16.0), (xr, mid_y - 34.0), (xr, bot_y + 154.0)),
            ((xr, bot_y + 10.0), (mx + dx * 1.04, bot_y), (mx + 4.0 * s.wx, bot_y)),
            ((mx - dx * 1.04, bot_y), (xl, bot_y + 10.0), (xl, 162.0)),
        ],
    )
    parts = [
        G.stroke_aniso(cl_top, sv * (s.profile.top_taper if s.profile.top_taper < 0.9 else 1.0), st, cap=_cap_style(s)),
        G.stroke_aniso(cl_bot, sv * (1.18 if s.profile.top_taper < 0.9 else 1.0), sb, cap=_cap_style(s)),
    ]
    if s.profile.ball_terminals:
        parts.extend([_ball(xr - 8.0 * s.wx, cap - 146.0, s, 0.64), _ball(xl, 162.0, s, 0.64)])
    return _finish(G.union_all(parts), s)


def build_T(s: StyleConfig) -> pathops.Path:
    L, R = s.wide_bearing + 6.0 * s.wx, s.advance - (s.wide_bearing + 6.0 * s.wx)
    mx, cap, sv, sh = s.mid_x, s.cap_height, s.sv, s.sh
    st = _sh_top(s)
    parts = [_vstem(mx - sv * 0.5, 0.0, cap, sv, s, bow=10.0), _hbar(L, R, cap - st, cap, s, tilt=7.0)]
    if _has_any_slabs(s):
        ext = _slab_ext(s, 0.85)
        parts.append(_sf(mx - sv * 0.5, mx + sv * 0.5, 0.0, sh, ext, ext, s))
        if s.profile.has_slabs:
            parts.extend([
                G.rect(L, cap - sh - 54.0, L + sh * 0.90, cap),
                G.rect(R - sh * 0.90, cap - sh - 54.0, R, cap),
            ])
    return _finish(G.union_all(parts), s)


def build_U(s: StyleConfig) -> pathops.Path:
    L, R = s.left + 4.0 * s.wx, s.right - 4.0 * s.wx
    cap, ov, sv, sh, k = s.cap_height, s.overshoot, s.sv, s.sh, s.super_k
    sb = _sh_bot(s, 0.96)
    bs = _bs(s)
    rx, ry = 182.0 * s.wx, 188.0
    o = G.bowl_box(L, -ov, R, cap, rx=rx, ry=ry, k=k, bowl_style=bs, r_tl=(0, 0), r_tr=(0, 0))
    i = G.bowl_box(L + sv, -ov + sb, R - sv, cap + 40.0, rx=max(rx - sv * 0.92, 16.0), ry=max(ry - sb * 0.92, 16.0), k=k * 0.95, bowl_style=bs, r_tl=(0, 0), r_tr=(0, 0))
    parts = [G.diff(o, i)]
    if s.profile.has_slabs:
        ext = _slab_ext(s, 0.68)
        parts.append(G.slab_foot(L, L + sv, cap, sh, ext, ext, top=True))
        parts.append(G.slab_foot(R - sv, R, cap, sh, ext, ext, top=True))
    elif s.profile.rounded_caps:
        parts.append(G.circle(L + sv * 0.5, cap - sv * 0.42, sv * 0.46))
        parts.append(G.circle(R - sv * 0.5, cap - sv * 0.42, sv * 0.46))
    return _finish(G.union_all(parts), s)


def build_V(s: StyleConfig) -> pathops.Path:
    L = s.wide_bearing + 6.0 * s.wx
    R = s.advance - L
    mx, cap, sv, sh, sd = s.mid_x, s.cap_height, s.sv, s.sh, s.sd
    if s.profile.organic_curve:
        cl = G.cubic_chain(
            (L + sd * 0.55, cap - sv * 0.4),
            [
                ((L + sd * 0.95, cap * 0.42), (mx - 42.0 * s.wx, 92.0), (mx, sv * 0.48)),
                ((mx + 42.0 * s.wx, 92.0), (R - sd * 0.95, cap * 0.42), (R - sd * 0.55, cap - sv * 0.4)),
            ],
        )
        return _finish(G.stroke_mono(cl, sd, cap=pathops.LineCap.ROUND_CAP, join=pathops.LineJoin.ROUND_JOIN), s)
    apex_half = sv * 0.50
    parts = [
        G.diag_bar(L + sd * 0.55, cap, mx - apex_half + sd * 0.28, 0.0, sd, "horizontal"),
        G.diag_bar(R - sd * 0.55, cap, mx + apex_half - sd * 0.28, 0.0, sd * (0.76 if s.profile.sh_ratio < 0.6 else 1.0), "horizontal"),
        G.rect(mx - apex_half, 0.0, mx + apex_half, _sh_bot(s, 0.80)),
    ]
    if s.profile.has_slabs:
        ext = _slab_ext(s, 0.68)
        parts.append(G.slab_foot(L, L + sd * 1.15, cap, sh, ext * 0.55, ext * 0.72, top=True))
        parts.append(G.slab_foot(R - sd * 1.15, R, cap, sh, ext * 0.72, ext * 0.55, top=True))
    res = G.union_all(parts)
    if s.profile.has_inktraps:
        res = G.diff(res, G.inktrap_wedge(mx, sh * 1.5, sv * 0.46, sh * 1.3, pointing_up=False))
    return _finish(res, s)


def build_W(s: StyleConfig) -> pathops.Path:
    L = s.wide_bearing - 6.0 * s.wx
    R = s.advance - L
    mx, cap, sd = s.mid_x, s.cap_height, s.sd * 0.88
    mid_top = cap * (0.76 if s.profile.splayed_mw else 0.84)
    lx = L + (mx - L) * 0.48
    rx = R - (R - mx) * 0.48
    thin_d = sd * (0.76 if s.profile.sh_ratio < 0.6 else 0.94)
    res = G.intersect(G.union_all([
        G.diag_bar(L + sd * 0.52, cap, lx, 0.0, sd, "horizontal"),
        G.diag_bar(lx + sd * 0.14, 0.0, mx - sd * 0.14, mid_top, thin_d, "horizontal"),
        G.diag_bar(mx + sd * 0.14, mid_top, rx - sd * 0.14, 0.0, sd * 0.94, "horizontal"),
        G.diag_bar(rx, 0.0, R - sd * 0.52, cap, thin_d, "horizontal"),
    ]), G.rect(L - 10.0, 0.0, R + 10.0, cap))
    if s.profile.has_inktraps:
        res = G.diff(res, G.inktrap_wedge(mx, mid_top - s.sh * 1.4, s.sv * 0.36, s.sh * 1.2, pointing_up=True))
    return _finish(res, s)


def build_X(s: StyleConfig) -> pathops.Path:
    L, R = s.left, s.right
    cap, sd, sh = s.cap_height, s.sd, s.sh
    parts = [
        G.diag_bar(L + sd * 0.55, 0.0, R - sd * 0.55, cap, sd * (0.72 if s.profile.sh_ratio < 0.6 else 1.0), "horizontal"),
        G.diag_bar(L + sd * 0.55, cap, R - sd * 0.55, 0.0, sd, "horizontal"),
    ]
    if s.profile.has_slabs:
        ext = _slab_ext(s, 0.58)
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
        _vstem(mx - sv * 0.5, 0.0, jy + sh * 0.5, sv, s, bow=8.0),
        G.diag_bar(L + sd * 0.55, cap, mx - sv * 0.14, jy, sd, "horizontal"),
        G.diag_bar(R - sd * 0.55, cap, mx + sv * 0.14, jy, sd * (0.74 if s.profile.sh_ratio < 0.6 else 1.0), "horizontal"),
    ]
    if s.profile.has_slabs:
        ext = _slab_ext(s, 0.80)
        parts.extend([
            G.slab_foot(mx - sv * 0.5, mx + sv * 0.5, 0.0, sh, ext, ext),
            G.slab_foot(L, L + sd * 1.1, cap, sh, ext * 0.55, ext * 0.55, top=True),
            G.slab_foot(R - sd * 1.1, R, cap, sh, ext * 0.55, ext * 0.55, top=True),
        ])
    return _finish(G.intersect(G.union_all(parts), G.rect(L - 50.0, 0.0, R + 50.0, cap)), s)


def build_Z(s: StyleConfig) -> pathops.Path:
    L, R = s.left + 4.0 * s.wx, s.right - 4.0 * s.wx
    cap, sh, sd = s.cap_height, s.sh, s.sd
    st, sb = _sh_top(s), _sh_bot(s, 0.96)
    parts = [
        _hbar(L, R, cap - st, cap, s, tilt=6.0),
        _hbar(L, R, 0.0, sb, s, tilt=-5.0),
        G.diag_bar(R - sd * 0.58, cap - st * 0.35, L + sd * 0.58, sb * 0.35, sd, "horizontal"),
    ]
    if s.profile.has_slabs:
        parts.extend([
            G.rect(L, cap - sh - 52.0, L + sh * 0.90, cap),
            G.rect(R - sh * 0.90, 0.0, R, sh + 52.0),
        ])
    return _finish(G.intersect(G.union_all(parts), G.rect(L, 0.0, R, cap)), s)


# ---------------------------------------------------------------------------
# LOWERCASE a - z
# ---------------------------------------------------------------------------

def build_a(s: StyleConfig) -> pathops.Path:
    L, R = s.left + 8.0 * s.wx, s.right - 8.0 * s.wx
    xh, ov = s.x_height, s.overshoot
    sv, sh, thin, k = s.sv, s.sh, s.thin, s.super_k
    st, sb = _sh_top(s), _sh_bot(s, 0.95)
    bs = _bs(s)

    if s.is_italic or s.profile.single_story_a:
        rx, ry = 172.0 * s.wx, 166.0
        o = G.bowl_box(L, -ov, R, xh + ov, rx=rx, ry=ry, k=k, bowl_style=bs, r_tr=(0, 0), r_br=(0, 0))
        i = G.bowl_box(L + sv, sb - ov, R - sv, xh + ov - st, rx=max(rx - sv * 0.92, 14.0), ry=max(ry - sb * 0.92, 14.0), k=k * 0.95, bowl_style=bs, r_tr=(0, 0), r_br=(0, 0))
        parts = [_vstem(R - sv, 108.0 if s.is_italic else 64.0, xh, sv, s, anchor_base=False, bow=9.0), G.diff(o, i)]
        if s.is_italic:
            parts.append(_italic_exit_foot(R - sv, s))
        else:
            cl = G.cubic_chain((R - sv * 0.5, 118.0), [((R - sv * 0.5, 22.0), (R - sv * 0.3, sb * 0.45), (R + 34.0 * s.wx, sb * 0.50))])
            parts.append(G.stroke_aniso(cl, sv, sb * 0.92, cap=_cap_style(s)))
        return _finish(G.union_all(parts), s)

    rx_t, ry_t = 166.0 * s.wx, 150.0
    arch = G.arch_top_right(L + 10.0 * s.wx, R, 0.0, xh + ov, sv, st, rx=rx_t, ry=ry_t, k=k, join_drop=32.0, bowl_style=bs)
    arch = G.diff(arch, G.rect(L - 20.0, -40.0, L + sv + 20.0, xh - 146.0))
    bowl_top = xh * 0.585
    brx, bry = 148.0 * s.wx, 128.0
    bo = G.bowl_box(L, -ov, R, bowl_top, rx=brx, ry=bry, k=k, bowl_style=bs, r_tr=(0, 0), r_br=(0, 0))
    bi = G.bowl_box(L + sv, sb - ov, R - sv, bowl_top - thin, rx=max(brx - sv * 0.92, 14.0), ry=max(bry - sb * 0.92, 14.0), k=k * 0.95, bowl_style=bs, r_tr=(0, 0), r_br=(0, 0))
    parts = [arch, G.diff(bo, bi)]
    if s.profile.has_slabs or s.profile.anti_mirror:
        parts.append(G.slab_foot(R - sv, R, 0.0, sb * 0.85, 0.0, _slab_ext(s, 0.62)))
    if s.profile.ball_terminals:
        parts.append(_ball(L + 10.0 * s.wx + sv * 0.5, xh - 134.0, s, 0.62))
    elif s.profile.rounded_caps:
        parts.append(G.circle(L + 10.0 * s.wx + sv * 0.5, xh - 146.0, sv * 0.44))
    return _finish(G.union_all(parts), s)


def build_b(s: StyleConfig) -> pathops.Path:
    L, R = s.left + 4.0 * s.wx, s.right - 2.0 * s.wx
    xh, asc, ov = s.x_height, s.ascender, s.overshoot
    sv, sh, k = s.sv, s.sh, s.super_k
    st, sb = _sh_top(s), _sh_bot(s, 0.96)
    bs = _bs(s)
    rx, ry = 176.0 * s.wx, 170.0
    o = G.bowl_box(L, -ov, R, xh + ov, rx=rx, ry=ry, k=k, bowl_style=bs, r_tl=(0, 0), r_bl=(0, 0))
    i = G.bowl_box(L + sv, sb - ov, R - sv, xh + ov - st, rx=max(rx - sv * 0.92, 14.0), ry=max(ry - sb * 0.92, 14.0), k=k * 0.95, bowl_style=bs, r_tl=(0, 0), r_bl=(0, 0))
    parts = [_vstem(L, 0.0, asc, sv, s, chisel_top=True, bow=-11.0), G.diff(o, i)]
    if _has_any_slabs(s):
        parts.append(_sf(L, L + sv, asc, sh, _slab_ext(s, 0.80), 0.0, s, top=True))
    if s.profile.anti_mirror:
        parts.append(_sf(L, L + sv, 0.0, sb * 0.88, _slab_ext(s, 0.88), 0.0, s))
    return _finish(G.union_all(parts), s)


def build_c(s: StyleConfig) -> pathops.Path:
    L, R = s.left + 4.0 * s.wx, s.right - 4.0 * s.wx
    xh, ov = s.x_height, s.overshoot
    st, sb = _sh_top(s), _sh_bot(s, 0.95)
    ring = G.oval_ring(L, -ov, R, xh + ov, s.sv, s.sh, rx=176.0 * s.wx, ry=170.0, k=s.super_k, bowl_style=_bs(s), sh_bot=sb, sh_top=st)
    ap_lo = 0.19 if s.profile.wide_aperture else 0.26
    ap_hi = 0.81 if s.profile.wide_aperture else 0.74
    if s.profile.terminal_style == "angled":
        cut = G.polygon([
            (s.mid_x + 12.0 * s.wx, xh * (ap_lo + 0.055)),
            (R + 40.0, xh * (ap_lo - 0.055)),
            (R + 40.0, xh * (ap_hi + 0.055)),
            (s.mid_x + 12.0 * s.wx, xh * (ap_hi - 0.055)),
        ])
    else:
        cut = G.rect(s.mid_x + 20.0 * s.wx, xh * ap_lo, R + 40.0, xh * ap_hi)
    res = G.diff(ring, cut)
    if s.profile.rounded_caps:
        res = G.union_all([res, G.circle(R - s.sv * 0.5, xh * ap_hi, s.sv * 0.46), G.circle(R - s.sv * 0.5, xh * ap_lo, s.sv * 0.46)])
    elif s.profile.ball_terminals:
        res = G.union_all([res, _ball(R - s.sv * 0.55, xh * ap_hi, s, 0.66)])
    return _finish(res, s)


def build_d(s: StyleConfig) -> pathops.Path:
    L, R = s.left + 2.0 * s.wx, s.right - 4.0 * s.wx
    xh, asc, ov = s.x_height, s.ascender, s.overshoot
    sv, sh, k = s.sv, s.sh, s.super_k
    st, sb = _sh_top(s), _sh_bot(s, 0.96)
    bs = _bs(s)
    rx, ry = 176.0 * s.wx, 170.0
    o = G.bowl_box(L, -ov, R, xh + ov, rx=rx, ry=ry, k=k, bowl_style=bs, r_tr=(0, 0), r_br=(0, 0))
    i = G.bowl_box(L + sv, sb - ov, R - sv, xh + ov - st, rx=max(rx - sv * 0.92, 14.0), ry=max(ry - sb * 0.92, 14.0), k=k * 0.95, bowl_style=bs, r_tr=(0, 0), r_br=(0, 0))
    if s.is_italic:
        parts = [_vstem(R - sv, 108.0, asc, sv, s, chisel_top=True, anchor_base=False, bow=10.0), G.diff(o, i), _italic_exit_foot(R - sv, s)]
    elif s.profile.anti_mirror:
        tail_cl = G.cubic_chain(
            (R - sv * 0.5, 118.0),
            [((R - sv * 0.5, 22.0), (R - sv * 0.20, sb * 0.44), (R + 40.0 * s.wx, sb * 0.52))],
        )
        parts = [
            _vstem(R - sv, 64.0, asc, sv, s, chisel_top=True, anchor_base=False, bow=10.0),
            G.diff(o, i),
            G.slab_foot(R - sv, R, asc, st * 0.95, _slab_ext(s, 0.95), 0.0, top=True),
            G.stroke_aniso(tail_cl, sv, sb * 0.92, cap=_cap_style(s)),
        ]
    else:
        parts = [_vstem(R - sv, 0.0, asc, sv, s, chisel_top=True, bow=10.0), G.diff(o, i)]
        if s.profile.has_slabs:
            ext = _slab_ext(s, 0.78)
            parts.extend([G.slab_foot(R - sv, R, asc, sh, ext, 0.0, top=True), G.slab_foot(R - sv, R, 0.0, sh, 0.0, ext)])
    return _finish(G.union_all(parts), s)


def build_e(s: StyleConfig) -> pathops.Path:
    L, R = s.left + 2.0 * s.wx, s.right - 2.0 * s.wx
    xh, ov = s.x_height, s.overshoot
    sv, sh, thin = s.sv, s.sh, s.thin
    st, sb = _sh_top(s), _sh_bot(s, 0.95)
    bs = _bs(s)
    rx, ry = 176.0 * s.wx, 170.0
    ring = G.oval_ring(L, -ov, R, xh + ov, sv, sh, rx=rx, ry=ry, k=s.super_k, bowl_style=bs, sh_bot=sb, sh_top=st)
    bar_y = xh * (0.55 if s.profile.wide_aperture else 0.515)
    ap_lo = 0.18 if s.profile.wide_aperture else 0.255
    if s.profile.terminal_style == "angled":
        cut = G.polygon([(s.mid_x + 14.0 * s.wx, xh * (ap_lo + 0.04)), (R + 40.0, xh * (ap_lo - 0.04)), (R + 40.0, bar_y), (s.mid_x + 14.0 * s.wx, bar_y)])
    else:
        cut = G.rect(s.mid_x + 20.0 * s.wx, xh * ap_lo, R + 40.0, bar_y)
    base = G.diff(ring, cut)
    if s.profile.organic_curve:
        cross = G.diag_bar(L + sv * 0.4, bar_y - 46.0, R - sv * 0.3, bar_y + 42.0, thin * 0.96, "perp")
    else:
        cross = _hbar(L + sv * 0.5, R, bar_y - thin * 0.5, bar_y + thin * 0.5, s, tilt=12.0)
    outer_clip = G.bowl_box(L, -ov, R, xh + ov, rx=rx, ry=ry, k=s.super_k, bowl_style=bs)
    res = G.intersect(G.union_all([base, cross]), outer_clip)
    if s.profile.rounded_caps:
        res = G.union_all([res, G.circle(R - sv * 0.5, xh * ap_lo, sv * 0.44)])
    return _finish(_tilt_casual(res, s, s.mid_x, xh * 0.5, sign=-1.0), s)


def build_f(s: StyleConfig) -> pathops.Path:
    mx = s.mid_x
    xh, asc, ov = s.x_height, s.ascender, s.overshoot
    sv, sh, k = s.sv, s.sh, s.super_k
    st = _sh_top(s)
    bs = _bs(s)
    stem_x = mx - sv * 0.65
    top_right = s.right - 12.0 * s.wx

    hr = 140.0 * min(1.0, s.wx * 1.05)
    o = G.bowl_box(stem_x, 0.0, top_right + 12.0 * s.wx, asc + ov, rx=hr, ry=hr, k=k, bowl_style=bs, r_bl=(0, 0), r_br=(0, 0), r_tr=(0, 0))
    i = G.bowl_box(stem_x + sv, -40.0, top_right + 60.0, asc + ov - st, rx=max(hr - sv * 0.92, 14.0), ry=max(hr - st * 0.92, 14.0), k=k * 0.95, bowl_style=bs, r_bl=(0, 0), r_br=(0, 0), r_tr=(0, 0))
    hook = G.diff(G.diff(o, i), G.rect(stem_x + sv + 1.0, -50.0, top_right + 80.0, asc + ov - st - 2.0))
    cross = _hbar(s.left + 20.0 * s.wx, top_right - 14.0 * s.wx, xh - sh, xh, s, tilt=10.0)
    parts = [hook, cross]
    if s.profile.top_taper < 0.90 and not s.is_italic:
        parts.append(_vstem(stem_x, 0.0, xh * 0.72, sv, s))

    if s.is_italic:
        tl = s.left - (14.0 if s.profile.cursive_italic else 8.0) * s.wx
        tr = 128.0 * min(1.0, s.wx * 1.05)
        to = G.bowl_box(tl, -182.0, stem_x + sv, 120.0, rx=tr, ry=tr, k=k, bowl_style=bs, r_tl=(0, 0), r_tr=(0, 0), r_bl=(0, 0))
        ti = G.bowl_box(tl - 40.0, -182.0 + sh, stem_x, 160.0, rx=max(tr - sv * 0.92, 14.0), ry=max(tr - sh * 0.92, 14.0), k=k * 0.95, bowl_style=bs, r_tl=(0, 0), r_tr=(0, 0), r_bl=(0, 0))
        tail = G.diff(G.diff(to, ti), G.rect(tl - 60.0, -182.0 + sh + 2.0, stem_x - 1.0, 200.0))
        parts.append(tail)
    elif s.profile.has_slabs:
        ext = _slab_ext(s, 0.88)
        parts.append(G.slab_foot(stem_x, stem_x + sv, 0.0, sh, ext, ext))
    if s.profile.ball_terminals:
        parts.append(_ball(top_right + 8.0 * s.wx, asc + ov - st * 0.75, s, 0.68))
    elif s.profile.rounded_caps:
        parts.append(G.circle(top_right + 10.0 * s.wx, asc + ov - st * 0.5, st * 0.48))

    return _finish(G.union_all(parts), s)


def build_g(s: StyleConfig) -> pathops.Path:
    L, R = s.left + 4.0 * s.wx, s.right - 4.0 * s.wx
    xh, desc, ov = s.x_height, s.descender, s.overshoot
    sv, sh, k = s.sv, s.sh, s.super_k
    st, sb = _sh_top(s), _sh_bot(s, 0.94)
    bs = _bs(s)

    if s.profile.g_style == "double" and not s.is_italic:
        ub_l, ub_r = L + 34.0 * s.wx, R - 42.0 * s.wx
        ub_bot = xh * 0.40
        ub_top = xh + ov
        u_ring = G.oval_ring(ub_l, ub_bot, ub_r, ub_top, sv * 0.86, sh * 0.84, rx=126.0 * s.wx, ry=118.0, k=k, bowl_style=bs)
        ear = _hbar(ub_r - 36.0 * s.wx, R + 8.0 * s.wx, xh - sh * 0.68, xh + 4.0, s, tilt=6.0)
        lb_top = 118.0
        l_ring = G.oval_ring(L - 2.0 * s.wx, desc - ov, R + 2.0 * s.wx, lb_top, sv * 0.86, sh * 0.84, rx=164.0 * s.wx, ry=134.0, k=k, bowl_style=bs, sh_bot=sb * 0.88)
        neck_cl = G.cubic_chain(
            (ub_l + 76.0 * s.wx, ub_bot + sh * 0.36),
            [((L + 16.0 * s.wx, ub_bot - 14.0), (L + 14.0 * s.wx, lb_top + 12.0), (L + 106.0 * s.wx, lb_top - sh * 0.42))],
        )
        neck = G.stroke_aniso(neck_cl, sv * 0.82, sh * 0.80, cap=_cap_style(s))
        parts = [u_ring, ear, neck, l_ring]
        if s.profile.ball_terminals:
            parts.append(_ball(R + 4.0 * s.wx, xh - sh * 0.35, s, 0.58))
        return _finish(G.union_all(parts), s)

    rx, ry = 172.0 * s.wx, 164.0
    o = G.bowl_box(L, 2.0 - ov, R, xh + ov, rx=rx, ry=ry, k=k, bowl_style=bs, r_tr=(0, 0), r_br=(0, 0))
    i = G.bowl_box(L + sv, 2.0 - ov + sb, R - sv, xh + ov - st, rx=max(rx - sv * 0.92, 14.0), ry=max(ry - sb * 0.92, 14.0), k=k * 0.95, bowl_style=bs, r_tr=(0, 0), r_br=(0, 0))
    bowl = G.diff(o, i)

    hrx, hry = 174.0 * s.wx, 152.0
    do = G.bowl_box(L + 8.0 * s.wx, desc - ov, R, xh, rx=hrx, ry=hry, k=k, bowl_style=bs, r_tl=(0, 0), r_tr=(0, 0))
    di = G.bowl_box(L + 8.0 * s.wx + sv, desc - ov + sh, R - sv, xh + 40.0, rx=max(hrx - sv * 0.92, 14.0), ry=max(hry - sh * 0.92, 14.0), k=k * 0.95, bowl_style=bs, r_tl=(0, 0), r_tr=(0, 0))
    hook = G.diff(G.diff(do, di), G.rect(L - 40.0, desc + 108.0, R - sv - 1.0, xh + 60.0))
    parts = [bowl, hook]
    if s.profile.rounded_caps:
        parts.append(G.circle(L + 8.0 * s.wx + sv * 0.5, desc + 108.0, sv * 0.44))
    return _finish(G.union_all(parts), s)


def build_h(s: StyleConfig) -> pathops.Path:
    L, R = s.left + 8.0 * s.wx, s.right - 8.0 * s.wx
    xh, asc, ov = s.x_height, s.ascender, s.overshoot
    sv, sh, k = s.sv, s.sh, s.super_k
    vstem = _vstem(L, 0.0, asc, sv, s, chisel_top=True, bow=-10.0)
    arch = G.arch_top_right(L, R, 108.0 if s.is_italic else 0.0, xh + ov, sv, _sh_top(s), rx=164.0 * s.wx, ry=158.0, k=k, bowl_style=_bs(s))
    parts = [vstem, arch]
    if s.is_italic:
        parts.append(_italic_exit_foot(R - sv, s))
    elif _has_any_slabs(s):
        ext = _slab_ext(s, 0.68)
        parts.extend([
            _sf(L, L + sv, asc, sh, ext, 0.0, s, top=True),
            _sf(L, L + sv, 0.0, sh, ext, ext, s),
            _sf(R - sv, R, 0.0, sh, ext, ext, s),
        ])
    elif s.profile.top_taper < 0.90:
        parts.append(_vstem(R - sv, 0.0, xh * 0.55, sv, s))
    return _finish(G.union_all(parts), s)


def build_i(s: StyleConfig) -> pathops.Path:
    mx, xh, ov = s.mid_x, s.x_height, s.overshoot
    sv, sh = s.sv, s.sh
    stem_l = mx - sv * 0.42
    top_flag = _hbar(stem_l - 122.0 * s.wx, stem_l + sv, xh - _sh_top(s), xh, s, tilt=6.0)
    dot_y = min(xh + 154.0, s.ascender - 52.0)
    dot_p = G.dot_styled(stem_l + sv * 0.5, dot_y, sv * 1.42 * min(1.14, s.profile.punct_scale), s.profile.dot_style)
    if s.is_italic:
        return _finish(G.union_all([_vstem(stem_l, 108.0, xh, sv, s, anchor_base=False, bow=8.0), top_flag, _italic_exit_foot(stem_l, s), dot_p]), s)
    bot_serif = _hbar(stem_l - 128.0 * s.wx, stem_l + sv + 128.0 * s.wx, 0.0, _sh_bot(s, 0.90), s, tilt=-5.0)
    return _finish(G.union_all([_vstem(stem_l, 0.0, xh, sv, s, bow=8.0), top_flag, bot_serif, dot_p]), s)


def build_j(s: StyleConfig) -> pathops.Path:
    mx, xh, desc, ov = s.mid_x, s.x_height, s.descender, s.overshoot
    sv, sh, k = s.sv, s.sh, s.super_k
    bs = _bs(s)
    stem_r = mx + 88.0 * s.wx
    stem_l = stem_r - sv
    top_flag = _hbar(stem_l - 134.0 * s.wx, stem_r, xh - _sh_top(s), xh, s, tilt=6.0)
    dot_y = min(xh + 154.0, s.ascender - 52.0)
    dot_p = G.dot_styled(stem_l + sv * 0.5, dot_y, sv * 1.42 * min(1.14, s.profile.punct_scale), s.profile.dot_style)

    hl = s.left + 16.0 * s.wx
    hr = 146.0 * min(1.0, s.wx * 1.05)
    o = G.bowl_box(hl, desc - ov, stem_r, xh, rx=hr, ry=hr, k=k, bowl_style=bs, r_tl=(0, 0), r_tr=(0, 0), r_bl=(0, 0))
    i = G.bowl_box(hl - 40.0, desc - ov + sh, stem_l, xh + 40.0, rx=max(hr - sv * 0.92, 14.0), ry=max(hr - sh * 0.92, 14.0), k=k * 0.95, bowl_style=bs, r_tl=(0, 0), r_tr=(0, 0), r_bl=(0, 0))
    hook = G.diff(G.diff(o, i), G.rect(hl - 60.0, desc - ov + sh + 2.0, stem_l - 1.0, xh + 60.0))
    parts = [hook, top_flag, dot_p]
    if s.profile.ball_terminals:
        parts.append(_ball(hl + 14.0 * s.wx, desc - ov + sh * 0.65, s, 0.64))
    elif s.profile.rounded_caps:
        parts.append(G.circle(hl + 4.0, desc - ov + sh * 0.5, sh * 0.46))
    return _finish(G.union_all(parts), s)


def build_k(s: StyleConfig) -> pathops.Path:
    L, R = s.left + 12.0 * s.wx, s.right - 2.0 * s.wx
    xh, asc, sv, sh, sd = s.x_height, s.ascender, s.sv, s.sh, s.sd * 0.96
    vstem = _vstem(L, 0.0, asc, sv, s, chisel_top=True, bow=-10.0)
    jx, jy = L + sv * 0.65, xh * 0.40
    if s.profile.organic_curve or (s.is_italic and s.profile.cursive_italic):
        cl_u = G.cubic_chain((jx, jy), [((jx + 60.0 * s.wx, jy + 82.0), (R - 80.0 * s.wx, xh - 75.0), (R - sd * 0.42, xh - sv * 0.35))])
        cl_d = G.cubic_chain((jx + 44.0 * s.wx, jy + 55.0), [((R - 75.0 * s.wx, jy - 62.0), (R - 45.0 * s.wx, 68.0), (R - sd * 0.35, sv * 0.42))])
        return _finish(G.union_all([vstem, G.stroke_mono(cl_u, sd * 0.94, cap=pathops.LineCap.ROUND_CAP), G.stroke_mono(cl_d, sd * 0.98, cap=pathops.LineCap.ROUND_CAP)]), s)
    up = G.diag_bar(jx, jy, R - sd * 0.45, xh, sd * (0.76 if s.profile.sh_ratio < 0.6 else 1.0), "horizontal")
    t = 0.28
    bx = jx + (R - sd * 0.45 - jx) * t
    by = jy + (xh - jy) * t
    dn = G.diag_bar(bx, by, R - sd * 0.40, 0.0, sd * 1.02, "horizontal")
    parts = [vstem, up, dn]
    if s.profile.has_slabs:
        ext = _slab_ext(s, 0.68)
        parts.extend([
            G.slab_foot(L, L + sv, asc, sh, ext, 0.0, top=True),
            G.slab_foot(L, L + sv, 0.0, sh, ext, ext),
            G.slab_foot(R - sd * 1.15, R, 0.0, sh, ext * 0.55, ext * 0.35),
        ])
    res = G.intersect(G.union_all(parts), G.rect(L - 60.0, 0.0, R + 60.0, asc))
    if s.profile.has_inktraps:
        res = G.diff(res, G.inktrap_wedge(L + sv + 12.0 * s.wx, jy - 6.0, sv * 0.38, sh * 1.2, pointing_up=False))
    return _finish(res, s)


def build_l(s: StyleConfig) -> pathops.Path:
    mx, asc, ov = s.mid_x, s.ascender, s.overshoot
    sv, sh, k = s.sv, s.sh, s.super_k
    bs = _bs(s)
    if s.profile.has_slabs:
        stem_l = mx - sv * 0.44
        ext = _slab_ext(s, 0.85)
        return _finish(G.union_all([
            _vstem(stem_l, 0.0, asc, sv, s),
            _hbar(stem_l - 138.0 * s.wx, stem_l + sv, asc - sh, asc, s),
            _hbar(stem_l - 138.0 * s.wx, stem_l + sv + 144.0 * s.wx, 0.0, sh, s),
        ]), s)
    stem_l = mx - sv * 0.78
    top_flag = _hbar(stem_l - 122.0 * s.wx, stem_l + sv, asc - _sh_top(s), asc, s, tilt=6.0)
    foot_r = s.right - 18.0 * s.wx
    fr = 134.0 * min(1.0, s.wx * 1.05)
    sb = _sh_bot(s, 0.90)
    o = G.bowl_box(stem_l, -ov, foot_r, asc, rx=fr, ry=fr, k=k, bowl_style=bs, r_tl=(0, 0), r_tr=(0, 0), r_br=(0, 0))
    i = G.bowl_box(stem_l + sv, sb - ov, foot_r + 50.0, asc + 40.0, rx=max(fr - sv * 0.92, 14.0), ry=max(fr - sb * 0.92, 14.0), k=k * 0.95, bowl_style=bs, r_tl=(0, 0), r_tr=(0, 0), r_br=(0, 0))
    body = G.diff(G.diff(o, i), G.rect(stem_l + sv + 1.0, sb - ov + 2.0, foot_r + 60.0, asc + 60.0))
    parts = [body, top_flag]
    if s.profile.rounded_caps:
        parts.append(G.circle(foot_r - 2.0, sb * 0.5 - ov, sb * 0.48))
    return _finish(G.union_all(parts), s)


def build_m(s: StyleConfig) -> pathops.Path:
    L = s.wide_bearing - 4.0 * s.wx
    R = s.advance - L
    xh, ov = s.x_height, s.overshoot
    sv, sh, k = s.sv * 0.87, s.sh * 0.91, s.super_k
    bs = _bs(s)
    mid_l = s.mid_x - sv * 0.5
    vstem = _vstem(L, 0.0, xh, sv, s, chisel_top=True, bow=-8.0)
    rx = 104.0 * s.wx
    a1 = G.arch_top_right(L, mid_l + sv, 0.0, xh + ov, sv, _sh_top(s) * 0.92, rx=rx, ry=134.0, k=k, join_drop=40.0, bowl_style=bs)
    a2 = G.arch_top_right(mid_l, R, 108.0 if s.is_italic else 0.0, xh + ov, sv, _sh_top(s) * 0.92, rx=rx, ry=134.0, k=k, join_drop=40.0, bowl_style=bs)
    parts = [vstem, a1, a2]
    if s.is_italic:
        parts.append(_italic_exit_foot(R - sv, s))
    elif _has_any_slabs(s):
        ext = _slab_ext(s, 0.40)
        parts.extend([
            _sf(L, L + sv, xh, sh, ext, 0.0, s, top=True),
            _sf(L, L + sv, 0.0, sh, ext, ext, s),
            _sf(mid_l, mid_l + sv, 0.0, sh, ext, ext, s),
            _sf(R - sv, R, 0.0, sh, ext, ext, s),
        ])
    elif s.profile.top_taper < 0.90:
        parts.extend([_vstem(mid_l, 0.0, xh * 0.50, sv, s), _vstem(R - sv, 0.0, xh * 0.50, sv, s)])
    return _finish(G.union_all(parts), s)


def build_n(s: StyleConfig) -> pathops.Path:
    L, R = s.left + 8.0 * s.wx, s.right - 8.0 * s.wx
    xh, ov = s.x_height, s.overshoot
    sv, sh, k = s.sv, s.sh, s.super_k
    vstem = _vstem(L, 0.0, xh, sv, s, chisel_top=True, bow=-10.0)
    arch = G.arch_top_right(L, R, 108.0 if s.is_italic else 0.0, xh + ov, sv, _sh_top(s), rx=164.0 * s.wx, ry=158.0, k=k, bowl_style=_bs(s))
    parts = [vstem, arch]
    if s.is_italic:
        parts.append(_italic_exit_foot(R - sv, s))
    elif _has_any_slabs(s):
        ext = _slab_ext(s, 0.68)
        parts.extend([
            _sf(L, L + sv, xh, sh, ext, 0.0, s, top=True),
            _sf(L, L + sv, 0.0, sh, ext, ext, s),
            _sf(R - sv, R, 0.0, sh, ext, ext, s),
        ])
    elif s.profile.anti_mirror:
        parts.append(G.slab_foot(L, L + sv, xh, _sh_top(s) * 0.92, _slab_ext(s, 0.85), 0.0, top=True))
        if s.profile.bottom_weight >= 1.15:
            parts.append(_vstem(R - sv, 0.0, xh * 0.52, sv, s, anchor_base=True))
    return _finish(G.union_all(parts), s)


def build_o(s: StyleConfig) -> pathops.Path:
    L, R = s.left, s.right
    xh, ov = s.x_height, s.overshoot
    ring = G.oval_ring(L, -ov, R, xh + ov, s.sv, s.sh, rx=180.0 * s.wx, ry=174.0, k=s.super_k, bowl_style=_bs(s), sh_bot=_sh_bot(s, 0.96), sh_top=_sh_top(s))
    return _finish(_tilt_casual(ring, s, s.mid_x, xh * 0.5, sign=-1.0), s)


def build_p(s: StyleConfig) -> pathops.Path:
    L, R = s.left + 4.0 * s.wx, s.right - 2.0 * s.wx
    xh, desc, ov = s.x_height, s.descender, s.overshoot
    sv, sh, k = s.sv, s.sh, s.super_k
    st, sb = _sh_top(s), _sh_bot(s, 0.92)
    bs = _bs(s)
    rx, ry = 176.0 * s.wx, 170.0
    o = G.bowl_box(L, -ov, R, xh + ov, rx=rx, ry=ry, k=k, bowl_style=bs, r_tl=(0, 0), r_bl=(0, 0))
    i = G.bowl_box(L + sv, sb - ov, R - sv, xh + ov - st, rx=max(rx - sv * 0.92, 14.0), ry=max(ry - sb * 0.92, 14.0), k=k * 0.95, bowl_style=bs, r_tl=(0, 0), r_bl=(0, 0))
    parts = [_vstem(L, desc, xh, sv, s, chisel_top=True, anchor_base=False, bow=-10.0), G.diff(o, i)]
    if s.profile.has_slabs:
        ext = _slab_ext(s, 0.72)
        parts.extend([G.slab_foot(L, L + sv, xh, sh, ext, 0.0, top=True), G.slab_foot(L, L + sv, desc, sh, ext, ext)])
    elif s.profile.anti_mirror:
        ext = _slab_ext(s, 0.85)
        parts.extend([G.slab_foot(L, L + sv, xh, st * 0.92, ext, 0.0, top=True), G.slab_foot(L, L + sv, desc, sb * 0.80, ext * 0.75, ext * 0.75)])
    return _finish(G.union_all(parts), s)


def build_q(s: StyleConfig) -> pathops.Path:
    L, R = s.left + 2.0 * s.wx, s.right - 4.0 * s.wx
    xh, desc, ov = s.x_height, s.descender, s.overshoot
    sv, sh, k = s.sv, s.sh, s.super_k
    st, sb = _sh_top(s), _sh_bot(s, 0.92)
    bs = _bs(s)
    rx, ry = 176.0 * s.wx, 170.0
    o = G.bowl_box(L, -ov, R, xh + ov, rx=rx, ry=ry, k=k, bowl_style=bs, r_tr=(0, 0), r_br=(0, 0))
    i = G.bowl_box(L + sv, sb - ov, R - sv, xh + ov - st, rx=max(rx - sv * 0.92, 14.0), ry=max(ry - sb * 0.92, 14.0), k=k * 0.95, bowl_style=bs, r_tr=(0, 0), r_br=(0, 0))
    parts = [_vstem(R - sv, desc, xh, sv, s, anchor_base=False, bow=10.0), G.diff(o, i)]
    if s.profile.has_slabs:
        ext = _slab_ext(s, 0.72)
        parts.append(G.slab_foot(R - sv, R, desc, sh, ext, ext))
    elif s.profile.anti_mirror:
        q_tail = G.cubic_chain(
            (R - sv * 0.45, desc + 36.0),
            [((R - sv * 0.05, desc + 4.0), (R + 34.0 * s.wx, desc + 24.0), (R + 54.0 * s.wx, desc + 106.0))],
        )
        parts.append(G.stroke_aniso(q_tail, sv * 0.92, sh * 0.92, cap=_cap_style(s)))
    return _finish(G.union_all(parts), s)


def build_r(s: StyleConfig) -> pathops.Path:
    L = s.left + 56.0 * s.wx
    R = s.right - 4.0 * s.wx
    xh, ov = s.x_height, s.overshoot
    sv, sh, k = s.sv, s.sh, s.super_k
    vstem = _vstem(L, 0.0, xh, sv, s, chisel_top=True, bow=-9.0)
    arch = G.arch_top_right(L, R + 34.0 * s.wx, 0.0, xh + ov, sv, _sh_top(s), rx=160.0 * s.wx, ry=158.0, k=k, bowl_style=_bs(s))
    arch = G.diff(arch, G.rect(L + sv + 36.0 * s.wx, -40.0, R + 80.0, xh - 108.0))
    arch = G.intersect(arch, G.rect(L, 0.0, R, xh + ov + 20.0))
    parts = [vstem, arch]
    if _has_any_slabs(s):
        ext = _slab_ext(s, 0.85)
        parts.extend([_sf(L, L + sv, 0.0, sh, ext, ext * 1.15, s), _sf(L, L + sv, xh, sh, ext * 0.85, 0.0, s, top=True)])
    if s.profile.ball_terminals:
        parts.append(_ball(R - 14.0 * s.wx, xh + ov - sh * 0.72, s, 0.68))
    elif s.profile.rounded_caps:
        parts.append(G.circle(R - 4.0, xh + ov - _sh_top(s) * 0.55, _sh_top(s) * 0.46))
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
            (xr, xh - 122.0), (xr, xh - c), (xr - c * 0.72, xh - sh * 0.5),
            (xl + c * 0.72, xh - sh * 0.5), (xl, xh - c), (xl, mid + c * 0.62),
            (xl + c * 0.62, mid), (xr - c * 0.62, mid), (xr, mid - c * 0.62),
            (xr, c), (xr - c * 0.72, sh * 0.5), (xl + c * 0.72, sh * 0.5),
            (xl, c), (xl, 128.0),
        ]
        return _finish(G.stroke_aniso(G.polyline(pts), sv * 0.97, sh * 0.97, cap=pathops.LineCap.BUTT_CAP, join=pathops.LineJoin.MITER_JOIN, miter_limit=4.0), s)

    if s.profile.is_eurostile:
        mid = xh * 0.52
        rx, ry = 76.0 * s.wx, 72.0
        top_box = G.diff(
            G.squircle(L, mid - sh * 0.46, R, xh, rx=rx, ry=ry, k=0.80),
            G.squircle(L + sv, mid + sh * 0.46, R - sv, xh - sh, rx=max(rx - sv * 0.72, 10.0), ry=max(ry - sh * 0.72, 10.0), k=0.76),
        )
        top_box = G.diff(top_box, G.rect(s.mid_x, mid + sh * 0.46, R + 20.0, xh - 125.0))
        bot_box = G.diff(
            G.squircle(L, 0.0, R, mid + sh * 0.46, rx=rx, ry=ry, k=0.80),
            G.squircle(L + sv, _sh_bot(s, 0.85), R - sv, mid - sh * 0.46, rx=max(rx - sv * 0.72, 10.0), ry=max(ry - sh * 0.72, 10.0), k=0.76),
        )
        bot_box = G.diff(bot_box, G.rect(L - 20.0, 125.0, s.mid_x, mid - sh * 0.46))
        return _finish(G.union_all([top_box, bot_box]), s)

    sb = _sh_bot(s, 0.85)
    st = _sh_top(s)
    top_y, bot_y, mid_y = xh + ov - st * 0.5, -ov + sb * 0.5, xh * 0.52
    xl_t, xr_t = L + sv * 0.5 + 10.0 * s.wx, R - sv * 0.5 - 8.0 * s.wx
    xl_b, xr_b = L + sv * 0.5, R - sv * 0.5
    dx = 124.0 * s.wx
    cl_top = G.cubic_chain(
        (xr_t, xh - 116.0),
        [
            ((xr_t, top_y - 6.0), (mx + dx, top_y), (mx - 6.0 * s.wx, top_y)),
            ((mx - dx, top_y), (xl_t, top_y - 10.0), (xl_t, mid_y + 110.0)),
            ((xl_t, mid_y + 24.0), (xl_t + 40.0 * s.wx, mid_y + 12.0), (mx + 4.0 * s.wx, mid_y)),
        ],
    )
    cl_bot = G.cubic_chain(
        (mx + 4.0 * s.wx, mid_y),
        [
            ((xr_b - 40.0 * s.wx, mid_y - 14.0), (xr_b, mid_y - 28.0), (xr_b, bot_y + 114.0)),
            ((xr_b, bot_y + 10.0), (mx + dx * 1.05, bot_y), (mx + 4.0 * s.wx, bot_y)),
            ((mx - dx * 1.05, bot_y), (xl_b, bot_y + 10.0), (xl_b, 128.0)),
        ],
    )
    parts = [
        G.stroke_aniso(cl_top, sv * (s.profile.top_taper if s.profile.top_taper < 0.9 else 0.97), st, cap=_cap_style(s)),
        G.stroke_aniso(cl_bot, sv * (1.16 if s.profile.top_taper < 0.9 else 0.97), sb, cap=_cap_style(s)),
    ]
    if s.profile.ball_terminals:
        parts.extend([_ball(xr_t, xh - 116.0, s, 0.58), _ball(xl_b, 128.0, s, 0.58)])
    return _finish(G.union_all(parts), s)


def build_t(s: StyleConfig) -> pathops.Path:
    mx, xh, ov = s.mid_x, s.x_height, s.overshoot
    top_y = min(s.cap_height - 28.0, xh + 178.0)
    sv, sh, k = s.sv, s.sh, s.super_k
    sb = _sh_bot(s, 0.90)
    bs = _bs(s)
    stem_l = mx - sv * 0.78
    foot_r = s.right - 18.0 * s.wx
    fr = 134.0 * min(1.0, s.wx * 1.05)
    o = G.bowl_box(stem_l, -ov, foot_r, top_y, rx=fr, ry=fr, k=k, bowl_style=bs, r_tl=(0, 0), r_tr=(0, 0), r_br=(0, 0))
    i = G.bowl_box(stem_l + sv, sb - ov, foot_r + 50.0, top_y + 40.0, rx=max(fr - sv * 0.92, 14.0), ry=max(fr - sb * 0.92, 14.0), k=k * 0.95, bowl_style=bs, r_tl=(0, 0), r_tr=(0, 0), r_br=(0, 0))
    body = G.diff(G.diff(o, i), G.rect(stem_l + sv + 1.0, sb - ov + 2.0, foot_r + 60.0, top_y + 60.0))
    cross = _hbar(s.left + 16.0 * s.wx, foot_r - 12.0 * s.wx, xh - sh, xh, s, tilt=11.0)
    parts = [body, cross]
    if s.profile.rounded_caps:
        parts.append(G.circle(stem_l + sv * 0.5, top_y - sv * 0.40, sv * 0.46))
        parts.append(G.circle(foot_r - 2.0, sb * 0.5 - ov, sb * 0.46))
    return _finish(G.union_all(parts), s)


def build_u(s: StyleConfig) -> pathops.Path:
    L, R = s.left + 8.0 * s.wx, s.right - 8.0 * s.wx
    xh, ov, sv, sh, k = s.x_height, s.overshoot, s.sv, s.sh, s.super_k
    sb = _sh_bot(s, 0.95)
    inv = G.arch_top_right(L, R, 0.0, xh + ov, sv, sb, rx=164.0 * s.wx, ry=158.0, k=k, bowl_style=_bs(s))
    inv = G.mirror_y(inv, xh * 0.5)
    inv = G.mirror_x(inv, s.mid_x)
    parts = [inv]
    if s.is_italic:
        parts.extend([_vstem(R - sv, 108.0, xh, sv, s, anchor_base=False, bow=9.0), _italic_exit_foot(R - sv, s)])
    elif s.profile.anti_mirror:
        u_tail = G.cubic_chain(
            (R - sv * 0.5, 118.0),
            [((R - sv * 0.5, 22.0), (R - sv * 0.20, sb * 0.44), (R + 36.0 * s.wx, sb * 0.50))],
        )
        parts.extend([_vstem(R - sv, 64.0, xh, sv, s, anchor_base=False, bow=9.0), G.stroke_aniso(u_tail, sv, sb * 0.92, cap=_cap_style(s))])
    else:
        parts.append(_vstem(R - sv, 0.0, xh, sv, s, chisel_top=True, bow=9.0))
        if s.profile.has_slabs:
            ext = _slab_ext(s, 0.68)
            parts.extend([
                G.slab_foot(L, L + sv, xh, sh, ext, 0.0, top=True),
                G.slab_foot(R - sv, R, xh, sh, ext, 0.0, top=True),
                G.slab_foot(R - sv, R, 0.0, sh, 0.0, ext),
            ])
    return _finish(G.union_all(parts), s)


def build_v(s: StyleConfig) -> pathops.Path:
    L, R = s.left - 6.0 * s.wx, s.right + 6.0 * s.wx
    mx, xh, sd, sv, sh = s.mid_x, s.x_height, s.sd * 0.97, s.sv, s.sh
    if s.profile.organic_curve:
        cl = G.cubic_chain(
            (L + sd * 0.52, xh - sv * 0.36),
            [
                ((L + sd * 0.90, xh * 0.40), (mx - 36.0 * s.wx, 74.0), (mx, sv * 0.45)),
                ((mx + 36.0 * s.wx, 74.0), (R - sd * 0.90, xh * 0.40), (R - sd * 0.52, xh - sv * 0.36)),
            ],
        )
        return _finish(G.stroke_mono(cl, sd * 0.98, cap=pathops.LineCap.ROUND_CAP, join=pathops.LineJoin.ROUND_JOIN), s)
    apex_half = sv * 0.46
    parts = [
        G.diag_bar(L + sd * 0.55, xh, mx - apex_half + sd * 0.28, 0.0, sd, "horizontal"),
        G.diag_bar(R - sd * 0.55, xh, mx + apex_half - sd * 0.28, 0.0, sd * (0.76 if s.profile.sh_ratio < 0.6 else 1.0), "horizontal"),
        G.rect(mx - apex_half, 0.0, mx + apex_half, _sh_bot(s, 0.80) * 0.90),
    ]
    if s.profile.has_slabs:
        ext = _slab_ext(s, 0.60)
        parts.append(G.slab_foot(L, L + sd * 1.1, xh, sh, ext * 0.55, ext * 0.55, top=True))
        parts.append(G.slab_foot(R - sd * 1.1, R, xh, sh, ext * 0.55, ext * 0.55, top=True))
    res = G.union_all(parts)
    if s.profile.has_inktraps:
        res = G.diff(res, G.inktrap_wedge(mx, sh * 1.4, sv * 0.40, sh * 1.2, pointing_up=False))
    return _finish(res, s)


def build_w(s: StyleConfig) -> pathops.Path:
    L = s.wide_bearing - 8.0 * s.wx
    R = s.advance - L
    mx, xh, sd = s.mid_x, s.x_height, s.sd * 0.87
    mid_top = xh * (0.76 if s.profile.splayed_mw else 0.84)
    lx = L + (mx - L) * 0.48
    rx = R - (R - mx) * 0.48
    thin_d = sd * (0.76 if s.profile.sh_ratio < 0.6 else 0.94)
    res = G.intersect(G.union_all([
        G.diag_bar(L + sd * 0.52, xh, lx, 0.0, sd, "horizontal"),
        G.diag_bar(lx + sd * 0.14, 0.0, mx - sd * 0.14, mid_top, thin_d, "horizontal"),
        G.diag_bar(mx + sd * 0.14, mid_top, rx - sd * 0.14, 0.0, sd * 0.94, "horizontal"),
        G.diag_bar(rx, 0.0, R - sd * 0.52, xh, thin_d, "horizontal"),
    ]), G.rect(L - 10.0, 0.0, R + 10.0, xh))
    if s.profile.has_inktraps:
        res = G.diff(res, G.inktrap_wedge(mx, mid_top - s.sh * 1.4, s.sv * 0.34, s.sh * 1.15, pointing_up=True))
    return _finish(res, s)


def build_x(s: StyleConfig) -> pathops.Path:
    L, R = s.left - 2.0 * s.wx, s.right + 2.0 * s.wx
    xh, sd, sh = s.x_height, s.sd * 0.96, s.sh
    parts = [
        G.diag_bar(L + sd * 0.55, 0.0, R - sd * 0.55, xh, sd * (0.74 if s.profile.sh_ratio < 0.6 else 1.0), "horizontal"),
        G.diag_bar(L + sd * 0.55, xh, R - sd * 0.55, 0.0, sd, "horizontal"),
    ]
    if s.profile.has_slabs:
        ext = _slab_ext(s, 0.52)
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
    parts = [d1, sweep]
    if s.profile.ball_terminals:
        parts.append(_ball(L + 26.0 * s.wx, desc - ov + sh * 0.55, s, 0.62))
    return _finish(G.intersect(G.union_all(parts), G.rect(L - 40.0, desc - ov - 20.0, R + 40.0, xh)), s)


def build_z(s: StyleConfig) -> pathops.Path:
    L, R = s.left + 6.0 * s.wx, s.right - 6.0 * s.wx
    xh, sh, sd = s.x_height, s.sh, s.sd * 0.96
    st, sb = _sh_top(s), _sh_bot(s, 0.95)
    parts = [
        _hbar(L, R, xh - st, xh, s, tilt=6.0),
        _hbar(L, R, 0.0, sb, s, tilt=-5.0),
        G.diag_bar(R - sd * 0.58, xh - st * 0.35, L + sd * 0.58, sb * 0.35, sd, "horizontal"),
    ]
    if s.profile.has_slabs:
        parts.extend([G.rect(L, xh - sh - 42.0, L + sh * 0.86, xh), G.rect(R - sh * 0.86, 0.0, R, sh + 42.0)])
    return _finish(G.intersect(G.union_all(parts), G.rect(L, 0.0, R, xh)), s)


# ---------------------------------------------------------------------------
# DIGITS 0 - 9
# ---------------------------------------------------------------------------

def build_zero(s: StyleConfig, variant: str) -> pathops.Path:
    L, R = s.left + 2.0 * s.wx, s.right - 2.0 * s.wx
    cap, ov = s.cap_height, s.overshoot
    st, sb = _sh_top(s), _sh_bot(s, 0.92)
    bs = _bs(s)
    rx, ry = 186.0 * s.wx, 192.0
    ring = G.oval_ring(L, -ov, R, cap + ov, s.sv, s.sh, rx=rx, ry=ry, k=s.super_k, bowl_style=bs, sh_bot=sb, sh_top=st)
    if variant == "slashed":
        slash = G.diag_bar(L + s.sv * 0.72, 118.0, R - s.sv * 0.72, cap - 118.0, max(s.hair, 42.0), "perp")
        outer_clip = G.bowl_box(L, -ov, R, cap + ov, rx=rx, ry=ry, k=s.super_k, bowl_style=bs)
        return _finish(G.union_all([ring, G.intersect(slash, outer_clip)]), s)
    elif variant == "barred":
        inner_w = (R - L) - 2.0 * s.sv
        bw = inner_w * 0.68
        bar_p = _hbar(s.mid_x - bw * 0.5, s.mid_x + bw * 0.5, cap * 0.50 - s.hair * 0.56, cap * 0.50 + s.hair * 0.56, s)
        return _finish(G.union_all([ring, bar_p]), s)
    else:
        inner_w = (R - L) - 2.0 * s.sv
        dot_d = min(s.sv * 1.42, inner_w * 0.54)
        return _finish(G.union_all([ring, G.dot_styled(s.mid_x, cap * 0.50, dot_d, s.profile.dot_style)]), s)


def build_one(s: StyleConfig) -> pathops.Path:
    mx, cap, sv, sh = s.mid_x, s.cap_height, s.sv, s.sh
    stem_l = mx - sv * 0.34
    vstem = _vstem(stem_l, 0.0, cap, sv, s, bow=8.0)
    base = _hbar(s.left + 36.0 * s.wx, s.right - 28.0 * s.wx, 0.0, _sh_bot(s, 0.94), s, tilt=-5.0)
    flag_x = s.left + 44.0 * s.wx
    flag = G.polygon([
        (stem_l, cap), (stem_l + sv * 0.2, cap),
        (stem_l + sv * 0.2, cap - sh * 1.15),
        (flag_x, cap - 165.0), (flag_x, cap - 165.0 + sh * 1.08),
    ])
    return _finish(G.union_all([vstem, base, flag]), s)


def build_two(s: StyleConfig) -> pathops.Path:
    L, R = s.left + 6.0 * s.wx, s.right - 6.0 * s.wx
    mx, cap, ov, sv, sh = s.mid_x, s.cap_height, s.overshoot, s.sv, s.sh
    st, sb = _sh_top(s), _sh_bot(s, 0.96)
    if s.profile.is_octagonal:
        c = 84.0 * s.wx
        pts = [
            (L + sv * 0.5, cap - 170.0), (L + sv * 0.5, cap - c),
            (L + c, cap - sh * 0.5), (R - c, cap - sh * 0.5),
            (R - sv * 0.5, cap - c), (R - sv * 0.5, cap * 0.54),
            (L + sv * 0.5, sh * 0.65),
        ]
        body = G.stroke_aniso(G.polyline(pts), sv, sh, cap=pathops.LineCap.BUTT_CAP, join=pathops.LineJoin.MITER_JOIN, miter_limit=4.0)
        return _finish(G.intersect(G.union_all([body, G.rect(L, 0.0, R, sh)]), G.rect(L, 0.0, R + 10.0, cap + 10.0)), s)

    if s.profile.is_eurostile:
        rx, ry = 88.0 * s.wx, 88.0
        arch = G.diff(
            G.squircle(L, cap * 0.44, R, cap, rx=rx, ry=ry, k=0.80, r_bl=(0, 0), r_br=(0, 0)),
            G.squircle(L + sv, cap * 0.44 - 20.0, R - sv, cap - sh, rx=max(rx - sv * 0.72, 10.0), ry=max(ry - sh * 0.72, 10.0), k=0.76, r_bl=(0, 0), r_br=(0, 0)),
        )
        arch = G.diff(arch, G.rect(L - 20.0, cap * 0.42, L + sv + 10.0, cap - 175.0))
        diag = G.diag_bar(R - sv * 0.46, cap * 0.48, L + sv * 0.52, sh * 0.65, s.sd * 1.02, "horizontal")
        return _finish(G.intersect(G.union_all([arch, diag, G.rect(L, 0.0, R, sb)]), G.rect(L, 0.0, R, cap)), s)

    top_y = cap + ov - st * 0.5
    xr, xl = R - sv * 0.5, L + sv * 0.5
    dx = 135.0 * s.wx
    cl = G.cubic_chain(
        (xl + 4.0 * s.wx, cap - 180.0),
        [
            ((xl + 4.0 * s.wx, top_y - 6.0), (mx - dx, top_y), (mx, top_y)),
            ((mx + dx * 1.02, top_y), (xr, top_y - 10.0), (xr, cap - 185.0)),
            ((xr, cap - 320.0), (mx + 22.0 * s.wx, 265.0), (L + sv * 0.48, sb * 0.52)),
        ],
    )
    parts = [G.stroke_aniso(cl, sv, st, cap=_cap_style(s)), _hbar(L, R, 0.0, sb, s, tilt=-5.0)]
    if s.profile.ball_terminals:
        parts.append(_ball(xl + 8.0 * s.wx, cap - 176.0, s, 0.62))
    return _finish(G.intersect(G.union_all(parts), G.rect(L, 0.0, R + 20.0, cap + ov + 10.0)), s)


def build_three(s: StyleConfig) -> pathops.Path:
    L, R = s.left + 10.0 * s.wx, s.right - 4.0 * s.wx
    mx, cap, ov, sv, sh, thin = s.mid_x, s.cap_height, s.overshoot, s.sv, s.sh, s.thin
    st, sb = _sh_top(s), _sh_bot(s, 0.92)
    mid_y = cap * 0.53
    if s.profile.is_octagonal:
        c = 72.0 * s.wx
        p1 = G.polyline([
            (L + 16.0 * s.wx, cap - sh * 0.5), (R - c, cap - sh * 0.5),
            (R - sv * 0.5 - 12.0 * s.wx, cap - c), (R - sv * 0.5 - 12.0 * s.wx, mid_y + c * 0.7),
            (R - c - 12.0 * s.wx, mid_y), (mx - 24.0 * s.wx, mid_y),
        ])
        p2 = G.polyline([
            (mx - 24.0 * s.wx, mid_y), (R - c, mid_y),
            (R - sv * 0.5, mid_y - c * 0.75), (R - sv * 0.5, c),
            (R - c, sh * 0.5), (L + c, sh * 0.5), (L + sv * 0.5, c), (L + sv * 0.5, 148.0),
        ])
        return _finish(G.union_all([
            G.stroke_aniso(p1, sv * 0.97, sh * 0.97, cap=pathops.LineCap.BUTT_CAP, join=pathops.LineJoin.MITER_JOIN),
            G.stroke_aniso(p2, sv * 0.98, sh * 0.98, cap=pathops.LineCap.BUTT_CAP, join=pathops.LineJoin.MITER_JOIN),
        ]), s)

    if s.profile.is_eurostile:
        rx, ry = 82.0 * s.wx, 80.0
        t_box = G.diff(
            G.squircle(L, mid_y - thin * 0.5, R - 12.0 * s.wx, cap, rx=rx, ry=ry, k=0.80),
            G.squircle(L + sv, mid_y + thin * 0.5, R - 12.0 * s.wx - sv, cap - sh, rx=max(rx - sv * 0.72, 10.0), ry=max(ry - sh * 0.72, 10.0), k=0.76),
        )
        t_box = G.diff(t_box, G.rect(L - 20.0, mid_y + thin * 0.5, mx - 24.0 * s.wx, cap - 140.0))
        b_box = G.diff(
            G.squircle(L, 0.0, R, mid_y + thin * 0.5, rx=rx, ry=ry, k=0.80),
            G.squircle(L + sv, sb, R - sv, mid_y - thin * 0.5, rx=max(rx - sv * 0.72, 10.0), ry=max(ry - sb * 0.72, 10.0), k=0.76),
        )
        b_box = G.diff(b_box, G.rect(L - 20.0, 145.0, mx - 24.0 * s.wx, mid_y - thin * 0.5))
        return _finish(G.union_all([t_box, b_box]), s)

    top_y, bot_y = cap + ov - st * 0.5, -ov + sb * 0.5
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
    parts = [
        G.stroke_aniso(cl_t, sv * (s.profile.top_taper if s.profile.top_taper < 0.9 else 0.97), st, cap=_cap_style(s)),
        G.stroke_aniso(cl_b, sv * (1.16 if s.profile.top_taper < 0.9 else 0.98), sb, cap=_cap_style(s)),
        G.bar(mx - 28.0 * s.wx, mx + 46.0 * s.wx, mid_y, thin),
    ]
    if s.profile.ball_terminals:
        parts.extend([_ball(xl + 14.0 * s.wx, cap - 144.0, s, 0.60), _ball(xl, 158.0, s, 0.62)])
    return _finish(G.union_all(parts), s)


def build_four(s: StyleConfig) -> pathops.Path:
    L = s.wide_bearing + 6.0 * s.wx
    R = s.advance - (s.wide_bearing + 4.0 * s.wx)
    cap, sv, sh, sd = s.cap_height, s.sv, s.sh, s.sd
    stem_x = R - 106.0 * s.wx - sv * 0.5
    bar_y = 215.0
    return _finish(G.intersect(G.union_all([
        _vstem(stem_x, 0.0, cap, sv, s, bow=8.0),
        _hbar(L, R, bar_y - sh * 0.5, bar_y + sh * 0.5, s, tilt=6.0),
        G.diag_bar(L + sd * 0.45, bar_y + sh * 0.15, stem_x + sv * 0.35, cap, sd * 0.96, "horizontal"),
    ]), G.rect(L, 0.0, R, cap)), s)


def build_five(s: StyleConfig) -> pathops.Path:
    L, R = s.left + 10.0 * s.wx, s.right - 4.0 * s.wx
    mx, cap, ov, sv, sh = s.mid_x, s.cap_height, s.overshoot, s.sv, s.sh
    st, sb = _sh_top(s), _sh_bot(s, 0.94)
    top_bar = _hbar(L + 14.0 * s.wx, R - 16.0 * s.wx, cap - st, cap, s, tilt=6.0)
    upper_stem = G.rect(L + 14.0 * s.wx, 368.0, L + 14.0 * s.wx + sv * 0.94, cap)
    if s.profile.is_octagonal:
        c = 76.0 * s.wx
        pts = [
            (L + 14.0 * s.wx + sv * 0.45, 420.0), (R - c, 446.0),
            (R - sv * 0.5, 446.0 - c), (R - sv * 0.5, c),
            (R - c, sh * 0.5), (L + c, sh * 0.5), (L + sv * 0.5, c), (L + sv * 0.5, 155.0),
        ]
        belly = G.stroke_aniso(G.polyline(pts), sv, sh, cap=pathops.LineCap.BUTT_CAP, join=pathops.LineJoin.MITER_JOIN)
        return _finish(G.union_all([top_bar, upper_stem, belly]), s)

    if s.profile.is_eurostile:
        rx, ry = 84.0 * s.wx, 84.0
        b_box = G.diff(
            G.squircle(L, 0.0, R, 456.0, rx=rx, ry=ry, k=0.80),
            G.squircle(L + sv, sb, R - sv, 456.0 - sh, rx=max(rx - sv * 0.72, 10.0), ry=max(ry - sb * 0.72, 10.0), k=0.76),
        )
        b_box = G.diff(b_box, G.rect(L - 20.0, 150.0, L + sv + 20.0, 368.0))
        return _finish(G.union_all([top_bar, upper_stem, b_box]), s)

    belly_top = 456.0
    bot_y = -ov + sb * 0.5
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
    parts = [top_bar, upper_stem, G.stroke_aniso(cl, sv, sb, cap=_cap_style(s))]
    if s.profile.ball_terminals:
        parts.append(_ball(xl, 162.0, s, 0.62))
    return _finish(G.union_all(parts), s)


def build_six(s: StyleConfig) -> pathops.Path:
    L, R = s.left + 4.0 * s.wx, s.right - 4.0 * s.wx
    mx, cap, ov, sv, sh, k = s.mid_x, s.cap_height, s.overshoot, s.sv, s.sh, s.super_k
    st, sb = _sh_top(s), _sh_bot(s, 0.96)
    bs = _bs(s)
    bowl = G.oval_ring(L, -ov, R, 444.0, sv, sh, rx=180.0 * s.wx, ry=166.0, k=k, bowl_style=bs, sh_bot=sb, sh_top=st)
    xl = L + sv * 0.5
    if s.profile.is_octagonal:
        pts = [(xl, 265.0), (xl, cap - 135.0), (mx - 20.0 * s.wx, cap - sh * 0.5), (mx + 122.0 * s.wx, cap - sh * 0.5)]
        neck = G.stroke_aniso(G.polyline(pts), sv, sh, cap=pathops.LineCap.BUTT_CAP, join=pathops.LineJoin.MITER_JOIN)
    else:
        cl = G.cubic_chain((xl + 2.0, 255.0), [((xl + 16.0 * s.wx, 485.0), (mx - 36.0 * s.wx, cap - st * 0.50), (mx + 120.0 * s.wx, cap - st * 0.50))])
        neck = G.stroke_aniso(cl, sv * (s.profile.top_taper if s.profile.top_taper < 0.9 else 1.0), st, cap=_cap_style(s))
    parts = [bowl, neck]
    if s.profile.ball_terminals:
        parts.append(_ball(mx + 114.0 * s.wx, cap - st * 0.55, s, 0.60))
    return _finish(G.intersect(G.union_all(parts), G.rect(L, -ov - 10.0, R, cap + ov)), s)


def build_seven(s: StyleConfig) -> pathops.Path:
    L, R = s.left + 6.0 * s.wx, s.right - 6.0 * s.wx
    cap, sv, sh, sd = s.cap_height, s.sv, s.sh, s.sd
    st = _sh_top(s)
    top = _hbar(L, R, cap - st, cap, s, tilt=6.0)
    sev = s.profile.seven_style
    parts = [top]
    if sev == "hooked":
        parts.append(G.rect(L, cap - st - 104.0, L + sv * 0.92, cap))
        parts.append(G.diag_bar(R - sd * 0.50, cap - st * 0.35, L + (R - L) * 0.34, 0.0, sd * 1.02, "horizontal"))
    elif sev == "crossed":
        parts.append(G.diag_bar(R - sd * 0.50, cap - st * 0.35, L + (R - L) * 0.34, 0.0, sd * 1.02, "horizontal"))
        parts.append(_hbar(L + 84.0 * s.wx, R - 54.0 * s.wx, cap * 0.48 - sh * 0.48, cap * 0.48 + sh * 0.48, s, tilt=5.0))
    elif sev == "straight":
        parts.append(G.diag_bar(R - sd * 0.50, cap - st * 0.35, L + (R - L) * 0.32, 0.0, sd * 1.02, "horizontal"))
    else:
        cl = G.cubic_chain(
            (R - sv * 0.46, cap - st * 0.42),
            [((R - 86.0 * s.wx, cap * 0.58), (L + (R - L) * 0.33, cap * 0.32), (L + (R - L) * 0.29, 0.0))],
        )
        parts.append(G.stroke_aniso(cl, sv * 1.02, sh, cap=_cap_style(s)))
    return _finish(G.intersect(G.union_all(parts), G.rect(L, 0.0, R, cap)), s)


def build_eight(s: StyleConfig) -> pathops.Path:
    L, R = s.left + 4.0 * s.wx, s.right - 4.0 * s.wx
    cap, ov, sv, sh, thin, k = s.cap_height, s.overshoot, s.sv, s.sh, s.thin, s.super_k
    st, sb = _sh_top(s), _sh_bot(s, 0.94)
    bs = _bs(s)
    mid_y = cap * 0.525
    inset = 20.0 * s.wx
    upper = G.oval_ring(L + inset, mid_y - thin * 0.52, R - inset, cap + ov, sv * (s.profile.top_taper if s.profile.top_taper < 0.9 else 0.96), st * 0.94, rx=156.0 * s.wx, ry=140.0, k=k, bowl_style=bs)
    lower = G.oval_ring(L, -ov, R, mid_y + thin * 0.52, sv, sh * 0.96, rx=180.0 * s.wx, ry=154.0, k=k, bowl_style=bs, sh_bot=sb)
    return _finish(G.union_all([upper, lower]), s)


def build_nine(s: StyleConfig) -> pathops.Path:
    L, R = s.left + 4.0 * s.wx, s.right - 4.0 * s.wx
    mx, cap, ov, sv, sh, k = s.mid_x, s.cap_height, s.overshoot, s.sv, s.sh, s.super_k
    st, sb = _sh_top(s), _sh_bot(s, 0.86)
    bs = _bs(s)
    if s.profile.anti_mirror:
        bowl_bot = cap - 432.0
        bowl = G.oval_ring(L, bowl_bot, R, cap + ov, sv, sh, rx=180.0 * s.wx, ry=166.0, k=k, bowl_style=bs, sh_top=st)
        leg = G.diag_bar(R - sv * 0.55, bowl_bot + 165.0, L + (R - L) * 0.34, 0.0, s.sd * 1.02, "horizontal")
        parts = [bowl, leg]
        if s.profile.bottom_weight >= 1.15:
            lx = L + (R - L) * 0.34
            parts.append(G.slab_foot(lx - s.sd * 0.55, lx + s.sd * 0.55, 0.0, sb * 0.72, 18.0 * s.wx, 18.0 * s.wx))
        return _finish(G.intersect(G.union_all(parts), G.rect(L, 0.0, R, cap + ov)), s)

    bowl = G.oval_ring(L, -ov, R, 444.0, sv, sh, rx=180.0 * s.wx, ry=166.0, k=k, bowl_style=bs)
    xl = L + sv * 0.5
    if s.profile.is_octagonal:
        pts = [(xl, 265.0), (xl, cap - 135.0), (mx - 20.0 * s.wx, cap - sh * 0.5), (mx + 122.0 * s.wx, cap - sh * 0.5)]
        neck = G.stroke_aniso(G.polyline(pts), sv, sh, cap=pathops.LineCap.BUTT_CAP, join=pathops.LineJoin.MITER_JOIN)
    else:
        cl = G.cubic_chain((xl + 2.0, 255.0), [((xl + 16.0 * s.wx, 485.0), (mx - 36.0 * s.wx, cap - sh * 0.50), (mx + 120.0 * s.wx, cap - sh * 0.50))])
        neck = G.stroke_aniso(cl, sv, sh, cap=_cap_style(s))
    parts = [bowl, neck]
    if s.profile.ball_terminals:
        parts.append(_ball(mx + 114.0 * s.wx, cap - sh * 0.55, s, 0.60))
    six_u = G.intersect(G.union_all(parts), G.rect(L, -ov - 10.0, R, cap + ov))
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
