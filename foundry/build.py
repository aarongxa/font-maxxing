"""Master font builder for all 6 Sci-Fi & Fantasy terminal font families.

Generates TTF, OTF, and WOFF2 for all 6 styles (Regular, Medium, Bold, Italic,
MediumItalic, BoldItalic) plus OpenType .fea sources and per-font READMEs.
"""

from __future__ import annotations

import argparse
import concurrent.futures
import os
import time
from pathlib import Path

import pathops
from fontTools.fontBuilder import FontBuilder
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.pens.t2CharStringPen import T2CharStringPen
from fontTools.pens.cu2quPen import Cu2QuPen
from fontTools.feaLib.builder import addOpenTypeFeaturesFromString
from fontTools.ttLib import TTFont

from .profiles import ALL_PROFILES, FontProfile, StyleConfig, build_styles
from .glyphs_latin import build_all_latin
from .glyphs_punct import build_all_punct
from .glyphs_ligatures import build_all_ligatures
from .glyphs_terminal import build_all_terminal
from .features import generate_fea

ROOT = Path(__file__).resolve().parent.parent
VERSION = "1.000"

UNICODE_MAP: dict[int, str] = {
    0x0020: "space", 0x00A0: "space",
    0x0021: "exclam", 0x0022: "quotedbl", 0x0023: "numbersign", 0x0024: "dollar",
    0x0025: "percent", 0x0026: "ampersand", 0x0027: "quotesingle", 0x0028: "parenleft",
    0x0029: "parenright", 0x002A: "asterisk", 0x002B: "plus", 0x002C: "comma",
    0x002D: "hyphen", 0x002E: "period", 0x002F: "slash",
    0x0030: "zero", 0x0031: "one", 0x0032: "two", 0x0033: "three", 0x0034: "four",
    0x0035: "five", 0x0036: "six", 0x0037: "seven", 0x0038: "eight", 0x0039: "nine",
    0x003A: "colon", 0x003B: "semicolon", 0x003C: "less", 0x003D: "equal",
    0x003E: "greater", 0x003F: "question", 0x0040: "at",
    **{0x0041 + i: chr(0x41 + i) for i in range(26)},
    0x005B: "bracketleft", 0x005C: "backslash", 0x005D: "bracketright",
    0x005E: "asciicircum", 0x005F: "underscore", 0x0060: "grave",
    **{0x0061 + i: chr(0x61 + i) for i in range(26)},
    0x007B: "braceleft", 0x007C: "bar", 0x007D: "braceright", 0x007E: "asciitilde",
    0x00B0: "degree", 0x00B1: "plusminus", 0x00B7: "periodcentered",
    0x00D7: "multiply", 0x00F7: "divide", 0x0131: "dotlessi",
    0x2013: "endash", 0x2014: "emdash",
    0x2018: "quoteleft", 0x2019: "quoteright", 0x201C: "quotedblleft", 0x201D: "quotedblright",
    0x2022: "bullet", 0x2026: "ellipsis",
    0x2190: "arrowleft", 0x2191: "arrowup", 0x2192: "arrowright", 0x2193: "arrowdown", 0x2194: "arrowboth",
    0x2260: "notequal", 0x2264: "lessequal", 0x2265: "greaterequal",
    0x2713: "checkmark", 0x2714: "checkmark", 0x2717: "ballotx", 0x2718: "ballotx",
    0x00C0: "Agrave", 0x00C1: "Aacute", 0x00C2: "Acircumflex", 0x00C3: "Atilde", 0x00C4: "Adieresis", 0x00C5: "Aring",
    0x00C8: "Egrave", 0x00C9: "Eacute", 0x00CA: "Ecircumflex", 0x00CB: "Edieresis",
    0x00CC: "Igrave", 0x00CD: "Iacute", 0x00CE: "Icircumflex", 0x00CF: "Idieresis",
    0x00D1: "Ntilde",
    0x00D2: "Ograve", 0x00D3: "Oacute", 0x00D4: "Ocircumflex", 0x00D5: "Otilde", 0x00D6: "Odieresis",
    0x00D9: "Ugrave", 0x00DA: "Uacute", 0x00DB: "Ucircumflex", 0x00DC: "Udieresis",
    0x00DD: "Yacute",
    0x00E0: "agrave", 0x00E1: "aacute", 0x00E2: "acircumflex", 0x00E3: "atilde", 0x00E4: "adieresis", 0x00E5: "aring",
    0x00E8: "egrave", 0x00E9: "eacute", 0x00EA: "ecircumflex", 0x00EB: "edieresis",
    0x00EC: "igrave", 0x00ED: "iacute", 0x00EE: "icircumflex", 0x00EF: "idieresis",
    0x00F1: "ntilde",
    0x00F2: "ograve", 0x00F3: "oacute", 0x00F4: "ocircumflex", 0x00F5: "otilde", 0x00F6: "odieresis",
    0x00F9: "ugrave", 0x00FA: "uacute", 0x00FB: "ucircumflex", 0x00FC: "udieresis",
    0x00FD: "yacute", 0x00FF: "ydieresis",
}


def _collect_glyphs(s: StyleConfig) -> tuple[dict[str, pathops.Path], dict[int, str]]:
    latin = build_all_latin(s)
    punct = build_all_punct(s, latin)
    ligs = build_all_ligatures(s)
    term = build_all_terminal(s)

    glyphs: dict[str, pathops.Path] = {".notdef": punct[".notdef"], "space": punct["space"]}
    for d in (latin, punct, ligs):
        glyphs.update(d)

    cmap = dict(UNICODE_MAP)
    for cp, path in sorted(term.items()):
        gname = f"uni{cp:04X}"
        glyphs[gname] = path
        cmap[cp] = gname
    return glyphs, cmap


def _path_to_tt_glyph(p: pathops.Path) -> object:
    pen = TTGlyphPen(None)
    if len(p.verbs) > 0:
        cu2qu = Cu2QuPen(pen, max_err=1.0, reverse_direction=True)
        pathops.simplify(p, fix_winding=True).draw(cu2qu)
    return pen.glyph()


def _path_to_cff_charstring(p: pathops.Path, advance: int) -> object:
    pen = T2CharStringPen(advance, None)
    if len(p.verbs) > 0:
        pathops.simplify(p, fix_winding=True).draw(pen)
    return pen.getCharString()


def _configure_metadata(fb: FontBuilder, s: StyleConfig) -> None:
    prof = s.profile
    legacy_family = (
        prof.family_name
        if s.weight_class in (400, 700)
        else f"{prof.family_name} {s.subfamily.replace(' Italic', '')}"
    )
    fb.setupNameTable({
        "familyName": legacy_family,
        "styleName": s.style_name,
        "uniqueFontIdentifier": f"{VERSION};{prof.vendor_id};{s.postscript_name}",
        "fullName": s.full_name,
        "version": f"Version {VERSION}",
        "psName": s.postscript_name,
        "typographicFamily": prof.family_name,
        "typographicSubfamily": s.subfamily,
        "designer": f"font-maxxing / {prof.family_name} Project",
        "description": prof.description,
        "licenseDescription": "SIL Open Font License 1.1 (OFL-1.1)",
    })

    ascent, descent = int(s.cell_top), int(s.cell_bottom)
    fb.setupHorizontalHeader(ascent=ascent, descent=descent, lineGap=0)

    fs_selection = 1 << 7  # USE_TYPO_METRICS
    if s.is_italic:
        fs_selection |= 1 << 0
    if s.is_bold:
        fs_selection |= 1 << 5
    if not s.is_bold and not s.is_italic:
        fs_selection |= 1 << 6

    fb.setupOS2(
        version=4,
        sTypoAscender=ascent,
        sTypoDescender=descent,
        sTypoLineGap=0,
        usWinAscent=ascent,
        usWinDescent=abs(descent),
        sxHeight=int(s.x_height),
        sCapHeight=int(s.cap_height),
        usWeightClass=s.weight_class,
        usWidthClass=4 if prof.advance <= 520 else (6 if prof.advance >= 635 else 5),
        fsType=0,
        fsSelection=fs_selection,
        achVendID=prof.vendor_id,
        xAvgCharWidth=s.advance,
        yStrikeoutPosition=int(s.x_height * 0.54),
        yStrikeoutSize=int(s.sh * 0.78),
        panose={
            "bFamilyType": 2,
            "bSerifStyle": 8 if prof.has_slabs else 11,
            "bWeight": {400: 5, 500: 6, 600: 7, 700: 8}.get(s.weight_class, 5),
            "bProportion": 9,  # MONOSPACED
            "bContrast": 5 if prof.sh_ratio <= 0.75 else 2,
            "bStrokeVariation": 2,
            "bArmStyle": 3,
            "bLetterForm": 2 if not s.is_italic else 9,
            "bMidline": 2,
            "bXHeight": 4,
        },
    )
    fb.setupPost(
        isFixedPitch=1,
        italicAngle=-s.italic_deg if s.is_italic else 0.0,
        underlinePosition=-140,
        underlineThickness=int(s.sh * 0.82),
    )
    fb.font["head"].macStyle = (1 if s.is_bold else 0) | (2 if s.is_italic else 0)
    fb.font["head"].fontRevision = float(VERSION)
    fb.font["head"].lowestRecPPEM = 8


def build_style(s: StyleConfig, out_root: Path, fea_src: str) -> str:
    glyphs, cmap = _collect_glyphs(s)
    glyph_order = list(glyphs.keys())
    metrics = {
        name: (s.advance, int(round(p.bounds[0])) if (len(p.verbs) > 0 and p.bounds is not None) else 0)
        for name, p in glyphs.items()
    }

    ttf_dir, otf_dir, woff2_dir = out_root / "ttf", out_root / "otf", out_root / "woff2"
    for d in (ttf_dir, otf_dir, woff2_dir):
        d.mkdir(parents=True, exist_ok=True)

    prefix = s.profile.ps_prefix

    # TTF
    fb_ttf = FontBuilder(s.upm, isTTF=True)
    fb_ttf.setupGlyphOrder(glyph_order)
    fb_ttf.setupCharacterMap(cmap)
    fb_ttf.setupGlyf({n: _path_to_tt_glyph(glyphs[n]) for n in glyph_order})
    fb_ttf.setupHorizontalMetrics(metrics)
    _configure_metadata(fb_ttf, s)
    fb_ttf.setupMaxp()
    addOpenTypeFeaturesFromString(fb_ttf.font, fea_src)
    ttf_path = ttf_dir / f"{prefix}-{s.name}.ttf"
    fb_ttf.font.save(str(ttf_path))

    # WOFF2
    woff2_path = woff2_dir / f"{prefix}-{s.name}.woff2"
    wfont = TTFont(str(ttf_path))
    wfont.flavor = "woff2"
    wfont.save(str(woff2_path))

    # OTF (CFF)
    fb_otf = FontBuilder(s.upm, isTTF=False)
    fb_otf.setupGlyphOrder(glyph_order)
    fb_otf.setupCharacterMap(cmap)
    fb_otf.setupCFF(
        psName=s.postscript_name,
        fontInfo={"FullName": s.full_name, "FamilyName": s.profile.family_name, "Weight": s.subfamily},
        charStringsDict={n: _path_to_cff_charstring(glyphs[n], s.advance) for n in glyph_order},
        privateDict={},
    )
    fb_otf.setupHorizontalMetrics(metrics)
    _configure_metadata(fb_otf, s)
    fb_otf.setupMaxp()
    addOpenTypeFeaturesFromString(fb_otf.font, fea_src)
    otf_path = otf_dir / f"{prefix}-{s.name}.otf"
    fb_otf.font.save(str(otf_path))

    return f"{prefix}-{s.name} ({len(glyph_order)} glyphs)"


def _write_readme(prof: FontProfile, font_dir: Path) -> None:
    nf_family = f"{prof.ps_prefix} Nerd Font"
    nfm_family = f"{prof.ps_prefix} Nerd Font Mono"
    content = f"""# {prof.family_name}

**Genre / Aesthetic:** {prof.genre}  
{prof.description}

## Specifications

- **Cell Grid:** `{prof.advance} × 1200` on `1000` UPM (`lineGap = 0`, `USE_TYPO_METRICS`)
- **Vertical Metrics:** `x-height = {int(prof.x_height)}`, `cap-height = {int(prof.cap_height)}`, `ascender = {int(prof.ascender)}`, `descender = {int(prof.descender)}`
- **Retina / 4K / UHD Thickness Ladder (8 Styles):** `Regular` (400, `sv={int(prof.regular_sv)}`), `Medium` (500, `sv={int(prof.medium_sv)}`), `SemiBold` (600, `sv={int(prof.semibold_sv)}`), `Bold` (700, `sv={int(prof.bold_sv)}`), plus true `{prof.italic_deg:.0f}°` Italics for all 4 weights
- **Optical Contrast:** `sh / sv = {prof.sh_ratio:.2f}` (`bottom_weight = {prof.bottom_weight:.2f}×`)
- **Signature Geometry:** `{prof.bowl_style}` bowls, `{prof.terminal_style}` terminals, `{prof.dot_style}` dots, `{prof.seven_style}` 7, `{prof.g_style}`-story `g`, `{prof.italic_deg:.0f}°` true italics
- **Zero Style:** `{prof.zero_default}` zero default (`+zero` / `+ss01` switches to `{prof.zero_alt}`)
- **Programming Ligatures (`calt`):** 35 monospace cell-preserving ligatures (`->`, `<-`, `=>`, `===`, `!==`, `<=`, `>=`, `|>`, `<|`, `:=`, `::`, `&&`, `||`, `**`, `!!`, `??`, `?.`, `//`, `/*`, `*/`, `<!--`, `...`, and more; `--` and `---` stay distinct dashes for CLI flags & diffs)
- **Nerd Fonts v3.5+ Compatible:** Full 11,200+ glyph Nerd Font coverage (Powerline, Powerline Extra, Devicons, Seti-UI, Font Awesome, Material Design Icons, Codicons, Octicons, Weather, Font Logos, IEC Power) in both:
  - `dist/nerd-font/ttf/` (`{nf_family}`) — rich icons for Ghostty, Kitty, WezTerm, iTerm2, VS Code
  - `dist/nerd-font-mono/ttf/` (`{nfm_family}`) — strict single-cell icons

## Install on macOS

```bash
# Standard Nerd Font (recommended for modern terminals)
cp dist/nerd-font/ttf/*.ttf ~/Library/Fonts/

# Or strict single-cell Nerd Font Mono
cp dist/nerd-font-mono/ttf/*.ttf ~/Library/Fonts/
```

## Quick Terminal Config

### Ghostty (`~/.config/ghostty/config`)
```ini
font-family = {nf_family}
font-size = 13
```

### VS Code (`settings.json`)
```json
{{
  "editor.fontFamily": "'{nf_family}', monospace",
  "editor.fontLigatures": true,
  "terminal.integrated.fontFamily": "'{nf_family}'"
}}
```
"""
    (font_dir / "README.md").write_text(content, encoding="utf-8")


def build_profile(prof: FontProfile, workers: int) -> None:
    font_dir = ROOT / "fonts" / prof.slug
    out_root = font_dir / "dist"
    out_root.mkdir(parents=True, exist_ok=True)

    fea_src = generate_fea()
    (out_root / f"{prof.slug}.fea").write_text(fea_src, encoding="utf-8")
    _write_readme(prof, font_dir)

    styles = build_styles(prof)
    t0 = time.perf_counter()
    with concurrent.futures.ThreadPoolExecutor(max_workers=workers) as ex:
        results = list(ex.map(lambda st: build_style(st, out_root, fea_src), styles))
    dt = time.perf_counter() - t0
    print(f"[built] {prof.family_name:16s} ({prof.advance}u, {prof.genre}) -> {len(results)} styles x 3 formats in {dt:.2f}s")


def main() -> None:
    ap = argparse.ArgumentParser(description="Build base TTF/OTF/WOFF2 for the 6 Sci-Fi/Fantasy font families.")
    ap.add_argument("slugs", nargs="*", help="Profile slugs (default: all 6)")
    ap.add_argument("--workers", type=int, default=min(6, os.cpu_count() or 4))
    args = ap.parse_args()

    targets = [ALL_PROFILES[s] for s in args.slugs] if args.slugs else list(ALL_PROFILES.values())
    t0 = time.perf_counter()
    for prof in targets:
        build_profile(prof, args.workers)
    print(f"Done: built {len(targets)} families in {time.perf_counter() - t0:.2f}s.")


if __name__ == "__main__":
    main()
