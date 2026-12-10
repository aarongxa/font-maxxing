"""37 programming ligatures (calt) scaled cleanly to any advance width (500u .. 640u)."""

from __future__ import annotations

import pathops
from .profiles import StyleConfig
from . import geom as G
from .glyphs_punct import OP_Y, build_asterisk, build_question, build_period, build_ampersand, build_exclam


def _cap(s: StyleConfig) -> pathops.LineCap:
    return pathops.LineCap.ROUND_CAP if s.profile.rounded_caps else pathops.LineCap.BUTT_CAP


def _join(s: StyleConfig) -> pathops.LineJoin:
    return pathops.LineJoin.ROUND_JOIN if s.profile.rounded_caps else pathops.LineJoin.MITER_JOIN


def _shift_for_slots(p: pathops.Path, n_slots: int, s: StyleConfig) -> pathops.Path:
    p = pathops.simplify(p, fix_winding=True)
    if s.is_italic:
        p = G.shear_italic(p, s.slant, pivot_y=OP_Y)
    return G.translate(p, -(n_slots - 1) * s.advance, 0.0)


def _arrow_head_right(tip_x: float, cy: float, size: float, thickness: float, s: StyleConfig) -> pathops.Path:
    return G.stroke_mono(G.polyline([(tip_x - size, cy + size), (tip_x, cy), (tip_x - size, cy - size)]), thickness, cap=_cap(s), join=_join(s), miter_limit=6.0)


def _arrow_head_left(tip_x: float, cy: float, size: float, thickness: float, s: StyleConfig) -> pathops.Path:
    return G.stroke_mono(G.polyline([(tip_x + size, cy + size), (tip_x, cy), (tip_x + size, cy - size)]), thickness, cap=_cap(s), join=_join(s), miter_limit=6.0)


def _single_arrow(n: int, direction: str, s: StyleConfig) -> pathops.Path:
    W = n * s.advance
    pad = s.advance * 0.12
    L, R = pad, W - pad
    t = s.sh * 1.00
    head = min(206.0, s.advance * 0.35)
    rd = s.profile.rounded_caps
    if direction == "right":
        parts = [G.bar(L, R - 26.0 * s.wx, OP_Y, t, rounded=rd), _arrow_head_right(R - 14.0 * s.wx, OP_Y, head, t, s)]
    elif direction == "left":
        parts = [G.bar(L + 26.0 * s.wx, R, OP_Y, t, rounded=rd), _arrow_head_left(L + 14.0 * s.wx, OP_Y, head, t, s)]
    else:
        parts = [
            G.bar(L + 26.0 * s.wx, R - 26.0 * s.wx, OP_Y, t, rounded=rd),
            _arrow_head_left(L + 14.0 * s.wx, OP_Y, head * 0.94, t, s),
            _arrow_head_right(R - 14.0 * s.wx, OP_Y, head * 0.94, t, s),
        ]
    return _shift_for_slots(G.union_all(parts), n, s)


def _fat_arrow(n: int, direction: str, s: StyleConfig) -> pathops.Path:
    W = n * s.advance
    pad = s.advance * 0.12
    L, R = pad, W - pad
    t = s.sh * 0.98
    gap = 94.0
    head = min(236.0, s.advance * 0.40)
    rd = s.profile.rounded_caps
    if direction == "right":
        tip_x = R - 14.0 * s.wx
        parts = [G.bar(L, tip_x - gap * 0.85, OP_Y + gap, t, rounded=rd), G.bar(L, tip_x - gap * 0.85, OP_Y - gap, t, rounded=rd), _arrow_head_right(tip_x, OP_Y, head, t, s)]
    elif direction == "left":
        tip_x = L + 14.0 * s.wx
        parts = [G.bar(tip_x + gap * 0.85, R, OP_Y + gap, t, rounded=rd), G.bar(tip_x + gap * 0.85, R, OP_Y - gap, t, rounded=rd), _arrow_head_left(tip_x, OP_Y, head, t, s)]
    else:
        tip_l, tip_r = L + 14.0 * s.wx, R - 14.0 * s.wx
        parts = [
            G.bar(tip_l + gap * 0.85, tip_r - gap * 0.85, OP_Y + gap, t, rounded=rd),
            G.bar(tip_l + gap * 0.85, tip_r - gap * 0.85, OP_Y - gap, t, rounded=rd),
            _arrow_head_left(tip_l, OP_Y, head * 0.94, t, s),
            _arrow_head_right(tip_r, OP_Y, head * 0.94, t, s),
        ]
    return _shift_for_slots(G.union_all(parts), n, s)


def _unslant_if_italic(p: pathops.Path, s: StyleConfig) -> pathops.Path:
    return G.shear_italic(p, -s.slant, pivot_y=s.x_height * 0.5) if s.is_italic else p


def build_all_ligatures(s: StyleConfig) -> dict[str, pathops.Path]:
    A = float(s.advance)
    sx = A / 600.0
    W2, W3, W4 = 2.0 * A, 3.0 * A, 4.0 * A
    t, sv = s.sh * 1.00, s.sv
    rd = s.profile.rounded_caps
    ds = s.profile.dot_style
    ligs: dict[str, pathops.Path] = {"LIG": G.new_path()}

    # Arrows
    ligs["hyphen_greater.liga"] = _single_arrow(2, "right", s)
    ligs["less_hyphen.liga"] = _single_arrow(2, "left", s)
    ligs["hyphen_hyphen_greater.liga"] = _single_arrow(3, "right", s)
    ligs["less_hyphen_hyphen.liga"] = _single_arrow(3, "left", s)
    ligs["less_hyphen_greater.liga"] = _single_arrow(3, "both", s)
    ligs["equal_greater.liga"] = _fat_arrow(2, "right", s)
    ligs["equal_equal_greater.liga"] = _fat_arrow(3, "right", s)
    ligs["less_equal_equal.liga"] = _fat_arrow(3, "left", s)
    ligs["less_equal_greater.liga"] = _fat_arrow(3, "both", s)

    # Equality & Comparisons
    gap2, gap3, t3 = 94.0, 148.0, s.sh * 0.92
    pad = 78.0 * sx
    ligs["equal_equal.liga"] = _shift_for_slots(G.union_all([G.bar(pad, W2 - pad, OP_Y + gap2, t, rounded=rd), G.bar(pad, W2 - pad, OP_Y - gap2, t, rounded=rd)]), 2, s)
    ligs["equal_equal_equal.liga"] = _shift_for_slots(G.union_all([G.bar(pad, W3 - pad, OP_Y + gap3, t3, rounded=rd), G.bar(pad, W3 - pad, OP_Y, t3, rounded=rd), G.bar(pad, W3 - pad, OP_Y - gap3, t3, rounded=rd)]), 3, s)
    ligs["exclam_equal.liga"] = _shift_for_slots(G.union_all([G.bar(pad, W2 - pad, OP_Y + gap2, t, rounded=rd), G.bar(pad, W2 - pad, OP_Y - gap2, t, rounded=rd), G.diag_bar(W2 * 0.5 - 150.0 * sx, OP_Y - 246.0, W2 * 0.5 + 150.0 * sx, OP_Y + 246.0, t * 0.96, "perp")]), 2, s)
    ligs["exclam_equal_equal.liga"] = _shift_for_slots(G.union_all([G.bar(pad, W3 - pad, OP_Y + gap3, t3, rounded=rd), G.bar(pad, W3 - pad, OP_Y, t3, rounded=rd), G.bar(pad, W3 - pad, OP_Y - gap3, t3, rounded=rd), G.diag_bar(W3 * 0.5 - 170.0 * sx, OP_Y - 274.0, W3 * 0.5 + 170.0 * sx, OP_Y + 274.0, t * 0.96, "perp")]), 3, s)

    # <= and >= (slanted or horizontal bar per profile)
    le_l, le_r = 210.0 * sx, W2 - 210.0 * sx
    le_chev = G.stroke_mono(G.polyline([(le_r, OP_Y + 232.0), (le_l + 22.0 * sx, OP_Y + 72.0), (le_r, OP_Y - 88.0)]), t, cap=_cap(s), join=_join(s), miter_limit=6.0)
    ge_chev = G.stroke_mono(G.polyline([(le_l, OP_Y + 232.0), (le_r - 22.0 * sx, OP_Y + 72.0), (le_l, OP_Y - 88.0)]), t, cap=_cap(s), join=_join(s), miter_limit=6.0)
    if s.profile.slanted_leq:
        le_bar = G.diag_bar(le_l + 18.0 * sx, OP_Y - 82.0, le_r, OP_Y - 242.0, t, "perp")
        ge_bar = G.diag_bar(le_r - 18.0 * sx, OP_Y - 82.0, le_l, OP_Y - 242.0, t, "perp")
    else:
        le_bar = G.bar(le_l + 10.0 * sx, le_r, OP_Y - 196.0, t, rounded=rd)
        ge_bar = G.bar(le_l, le_r - 10.0 * sx, OP_Y - 196.0, t, rounded=rd)
    ligs["less_equal.liga"] = _shift_for_slots(G.union_all([le_chev, le_bar]), 2, s)
    ligs["greater_equal.liga"] = _shift_for_slots(G.union_all([ge_chev, ge_bar]), 2, s)

    # ~=
    tx0, tx1, tmx, ty = 152.0 * sx, W2 - 152.0 * sx, W2 * 0.5, OP_Y + 86.0
    t_cl = G.cubic_chain((tx0, ty - 34.0), [((tx0 + 135.0 * sx, ty + 110.0), (tmx - 125.0 * sx, ty + 110.0), (tmx, ty)), ((tmx + 125.0 * sx, ty - 110.0), (tx1 - 135.0 * sx, ty - 110.0), (tx1, ty + 34.0))])
    ligs["asciitilde_equal.liga"] = _shift_for_slots(G.union_all([G.stroke_aniso(t_cl, sv * 0.90, t * 0.96, cap=_cap(s)), G.bar(tx0, tx1, OP_Y - 104.0, t, rounded=rd)]), 2, s)

    # Pipelines |> <|
    pl_l, pl_r, pl_h = 185.0 * sx, W2 - 175.0 * sx, 224.0
    ligs["bar_greater.liga"] = _shift_for_slots(G.stroke_mono(G.polyline([(pl_l, OP_Y + pl_h), (pl_r, OP_Y), (pl_l, OP_Y - pl_h)], close=True), t * 0.96, join=_join(s), miter_limit=6.0), 2, s)
    ligs["less_bar.liga"] = _shift_for_slots(G.stroke_mono(G.polyline([(pl_r, OP_Y + pl_h), (pl_l, OP_Y), (pl_r, OP_Y - pl_h)], close=True), t * 0.96, join=_join(s), miter_limit=6.0), 2, s)

    # Colons :: := ::=
    dot_d, dy = sv * 1.46, 148.0
    c1x, c2x = W2 * 0.5 - 165.0 * sx, W2 * 0.5 + 165.0 * sx
    ligs["colon_colon.liga"] = _shift_for_slots(G.union_all([G.dot_styled(c1x, OP_Y + dy, dot_d, ds), G.dot_styled(c1x, OP_Y - dy, dot_d, ds), G.dot_styled(c2x, OP_Y + dy, dot_d, ds), G.dot_styled(c2x, OP_Y - dy, dot_d, ds)]), 2, s)
    ligs["colon_equal.liga"] = _shift_for_slots(G.union_all([G.dot_styled(280.0 * sx, OP_Y + dy, dot_d, ds), G.dot_styled(280.0 * sx, OP_Y - dy, dot_d, ds), G.bar(492.0 * sx, W2 - 86.0 * sx, OP_Y + gap2, t, rounded=rd), G.bar(492.0 * sx, W2 - 86.0 * sx, OP_Y - gap2, t, rounded=rd)]), 2, s)
    ligs["colon_colon_equal.liga"] = _shift_for_slots(G.union_all([G.dot_styled(230.0 * sx, OP_Y + dy, dot_d, ds), G.dot_styled(230.0 * sx, OP_Y - dy, dot_d, ds), G.dot_styled(555.0 * sx, OP_Y + dy, dot_d, ds), G.dot_styled(555.0 * sx, OP_Y - dy, dot_d, ds), G.bar(806.0 * sx, W3 - 86.0 * sx, OP_Y + gap2, t, rounded=rd), G.bar(806.0 * sx, W3 - 86.0 * sx, OP_Y - gap2, t, rounded=rd)]), 3, s)

    # Bitwise << >>
    ch_h, ch_w = 198.0, 336.0 * sx
    ll1 = G.stroke_mono(G.polyline([(152.0 * sx + ch_w, OP_Y + ch_h), (152.0 * sx, OP_Y), (152.0 * sx + ch_w, OP_Y - ch_h)]), t, cap=_cap(s), join=_join(s), miter_limit=6.0)
    ligs["less_less.liga"] = _shift_for_slots(G.union_all([ll1, G.translate(ll1, 476.0 * sx, 0.0)]), 2, s)
    gg1 = G.stroke_mono(G.polyline([(W2 - 152.0 * sx - ch_w, OP_Y + ch_h), (W2 - 152.0 * sx, OP_Y), (W2 - 152.0 * sx - ch_w, OP_Y - ch_h)]), t, cap=_cap(s), join=_join(s), miter_limit=6.0)
    ligs["greater_greater.liga"] = _shift_for_slots(G.union_all([gg1, G.translate(gg1, -476.0 * sx, 0.0)]), 2, s)

    # ++ -- ---
    p1x, p2x = W2 * 0.5 - 235.0 * sx, W2 * 0.5 + 235.0 * sx
    ligs["plus_plus.liga"] = _shift_for_slots(G.union_all([G.bar(106.0 * sx, W2 - 106.0 * sx, OP_Y, t, rounded=rd), G.stem(p1x, OP_Y - 208.0, OP_Y + 208.0, t, rounded=rd), G.stem(p2x, OP_Y - 208.0, OP_Y + 208.0, t, rounded=rd)]), 2, s)
    ligs["hyphen_hyphen.liga"] = _shift_for_slots(G.bar(84.0 * sx, W2 - 84.0 * sx, OP_Y, t, rounded=rd), 2, s)
    ligs["hyphen_hyphen_hyphen.liga"] = _shift_for_slots(G.bar(76.0 * sx, W3 - 76.0 * sx, OP_Y, t, rounded=rd), 3, s)

    # Comments // /* */ <!--
    sl_base = G.diag_bar(0.0, -135.0, 390.0 * sx, 765.0, s.sd * 0.94, "horizontal")
    ligs["slash_slash.liga"] = _shift_for_slots(G.union_all([G.translate(sl_base, 175.0 * sx, 0.0), G.translate(sl_base, 610.0 * sx, 0.0)]), 2, s)

    ast_mid = _unslant_if_italic(build_asterisk(s, cy=OP_Y, radius=186.0), s)
    sl_single = G.diag_bar(100.0 * sx, -135.0, 500.0 * sx, 765.0, s.sd * 0.94, "horizontal")
    ligs["slash_asterisk.liga"] = _shift_for_slots(G.union_all([G.translate(sl_single, 38.0 * sx, 0.0), G.translate(ast_mid, 565.0 * sx, 0.0)]), 2, s)
    ligs["asterisk_slash.liga"] = _shift_for_slots(G.union_all([G.translate(ast_mid, 35.0 * sx, 0.0), G.translate(sl_single, 562.0 * sx, 0.0)]), 2, s)

    ex_x = 760.0 * sx
    ex_stem = G.polygon([(ex_x - sv * 0.50, s.cap_height - 25.0), (ex_x + sv * 0.50, s.cap_height - 25.0), (ex_x + sv * 0.40, 210.0), (ex_x - sv * 0.40, 210.0)])
    ex_dot = G.dot_styled(ex_x, sv * 0.72, sv * 1.42, ds)
    ligs["less_exclam_hyphen_hyphen.liga"] = _shift_for_slots(G.union_all([_arrow_head_left(135.0 * sx, OP_Y, min(198.0, A * 0.34), t, s), ex_stem, ex_dot, G.bar(1015.0 * sx, W4 - 82.0 * sx, OP_Y, t, rounded=rd)]), 4, s)

    # || ... ?? ?. ** && !!
    ligs["bar_bar.liga"] = _shift_for_slots(G.union_all([G.stem(W2 * 0.5 - 175.0 * sx, -170.0, 775.0, sv * 0.92, rounded=rd), G.stem(W2 * 0.5 + 175.0 * sx, -170.0, 775.0, sv * 0.92, rounded=rd)]), 2, s)

    ed = sv * 1.52
    ligs["period_period_period.liga"] = _shift_for_slots(G.union_all([G.dot_styled(360.0 * sx, ed * 0.5 - 6.0, ed, ds), G.dot_styled(900.0 * sx, ed * 0.5 - 6.0, ed, ds), G.dot_styled(1440.0 * sx, ed * 0.5 - 6.0, ed, ds)]), 3, s)

    q_raw = _unslant_if_italic(build_question(s), s)
    p_raw = _unslant_if_italic(build_period(s), s)
    ligs["question_question.liga"] = _shift_for_slots(G.union_all([G.translate(q_raw, 42.0 * sx, 0.0), G.translate(q_raw, 558.0 * sx, 0.0)]), 2, s)
    ligs["question_period.liga"] = _shift_for_slots(G.union_all([G.translate(q_raw, 55.0 * sx, 0.0), G.translate(p_raw, 515.0 * sx, 0.0)]), 2, s)

    ligs["asterisk_asterisk.liga"] = _shift_for_slots(G.union_all([G.translate(ast_mid, 65.0 * sx, 0.0), G.translate(ast_mid, 535.0 * sx, 0.0)]), 2, s)

    amp_raw = _unslant_if_italic(build_ampersand(s), s)
    ligs["ampersand_ampersand.liga"] = _shift_for_slots(G.union_all([G.translate(amp_raw, 20.0 * sx, 0.0), G.translate(amp_raw, 580.0 * sx, 0.0)]), 2, s)

    ex_raw = _unslant_if_italic(build_exclam(s), s)
    ligs["exclam_exclam.liga"] = _shift_for_slots(G.union_all([G.translate(ex_raw, 96.0 * sx, 0.0), G.translate(ex_raw, 504.0 * sx, 0.0)]), 2, s)

    return ligs
