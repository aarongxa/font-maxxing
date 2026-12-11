"""Full FontTools verification suite across all 14 Font-Maxxing Nerd Font families."""

from __future__ import annotations

import shutil
import subprocess
import sys
from pathlib import Path
from fontTools.ttLib import TTFont

ROOT = Path(__file__).resolve().parent.parent
HB_SHAPE = shutil.which("hb-shape") or "/opt/homebrew/bin/hb-shape"

# slug -> (expected_advance, expected_style_count)
EXPECTED_FAMILIES: dict[str, tuple[int, int]] = {
    "carbon-mono":    (540, 6),
    "jetstream-mono": (600, 6),
    "kestrel-mono":   (600, 6),
    "duskloom-mono":  (610, 8),
    "runewake-mono":  (610, 8),
    "voidframe-mono": (650, 8),
    "warpwell-mono":  (470, 8),
    "pyrelith-mono":  (620, 8),
    "emberfen-mono":  (610, 8),
    "gravhelm-mono":  (650, 8),
    "tachylux-mono":  (615, 8),
    "exospan-mono":   (720, 8),
    "navdeck-mono":   (660, 8),
    "veloflux-mono":  (630, 8),
}

NF_CHECKPOINTS: dict[str, int] = {
    "powerline_branch": 0xE0A0,
    "powerline_arrow": 0xE0B0,
    "powerline_pill": 0xE0B6,
    "seti_ui": 0xE62B,
    "devicons_apple": 0xE711,
    "devicons_python": 0xE73C,
    "devicons_rust": 0xE7A8,
    "codicons_add": 0xEA60,
    "weather_sunny": 0xE30D,
    "iec_power": 0x23FB,
    "fa_lock": 0xF023,
    "fa_terminal": 0xF120,
    "font_logos_arch": 0xF303,
    "octicons_repo": 0xF401,
    "material_file": 0xF0219,
}


def audit_family(slug: str, expected_adv: int, expected_styles: int) -> tuple[int, list[str]]:
    fdir = ROOT / "fonts" / slug / "dist"
    errors: list[str] = []
    checked = 0

    for variant in ("nerd-font", "nerd-font-mono"):
        ttf_dir = fdir / variant / "ttf"
        woff2_dir = fdir / variant / "woff2"
        ttfs = sorted(ttf_dir.glob("*.ttf"))
        woff2s = sorted(woff2_dir.glob("*.woff2"))
        if len(ttfs) != expected_styles:
            errors.append(f"{slug}/{variant}: expected {expected_styles} TTFs, found {len(ttfs)}")
        if len(woff2s) != expected_styles:
            errors.append(f"{slug}/{variant}: expected {expected_styles} WOFF2s, found {len(woff2s)}")

        for ttf_path in ttfs:
            checked += 1
            tt = TTFont(str(ttf_path))
            cmap = tt.getBestCmap() or {}
            glyph_count = len(tt.getGlyphOrder())
            if glyph_count < 10000:
                errors.append(f"{ttf_path.name}: too few glyphs ({glyph_count})")

            missing = [k for k, cp in NF_CHECKPOINTS.items() if cp not in cmap]
            if missing:
                errors.append(f"{ttf_path.name}: missing NF glyphs {missing}")

            if "GSUB" not in tt:
                errors.append(f"{ttf_path.name}: missing GSUB table")
            else:
                feats = {fr.FeatureTag for fr in tt["GSUB"].table.FeatureList.FeatureRecord}
                for req in ("calt", "zero", "ss01"):
                    if req not in feats:
                        errors.append(f"{ttf_path.name}: missing GSUB feature {req}")

            if tt["hhea"].ascent != 950 or tt["hhea"].descent != -250 or tt["hhea"].lineGap != 0:
                errors.append(f"{ttf_path.name}: unexpected hhea metrics {(tt['hhea'].ascent, tt['hhea'].descent, tt['hhea'].lineGap)}")
            if tt["OS/2"].sTypoAscender != 950 or tt["OS/2"].sTypoDescender != -250 or tt["OS/2"].sTypoLineGap != 0:
                errors.append(f"{ttf_path.name}: unexpected OS/2 typo metrics")
            if tt["post"].isFixedPitch != 1:
                errors.append(f"{ttf_path.name}: isFixedPitch != 1")

            hmtx = tt["hmtx"]
            for g in ("A", "a", "zero", "space", "LIG"):
                if hmtx[g][0] != expected_adv:
                    errors.append(f"{ttf_path.name}: glyph {g} advance {hmtx[g][0]} != {expected_adv}")

            glyph_set = set(tt.getGlyphOrder())
            for forbidden in ("hyphen_hyphen.liga", "hyphen_hyphen_hyphen.liga"):
                if forbidden in glyph_set:
                    errors.append(f"{ttf_path.name}: forbidden merged-dash glyph {forbidden} still present")

            if Path(HB_SHAPE).exists():
                for sample, expected_glyphs in (("--", ["hyphen", "hyphen"]), ("---", ["hyphen", "hyphen", "hyphen"])):
                    out = subprocess.check_output(
                        [HB_SHAPE, "--no-positions", "--no-clusters", str(ttf_path), f"--text={sample}"],
                        text=True,
                    ).strip()
                    shaped = out.strip("[]").split("|") if out.startswith("[") else []
                    if shaped != expected_glyphs:
                        errors.append(f"{ttf_path.name}: '{sample}' shaped as {shaped}, expected {expected_glyphs}")

    return checked, errors


def main() -> None:
    total_checked = 0
    all_errors: list[str] = []
    for slug, (adv, styles) in EXPECTED_FAMILIES.items():
        n, errs = audit_family(slug, adv, styles)
        total_checked += n
        status = "PASS" if not errs else f"FAIL ({len(errs)})"
        print(f"  [{status}] {slug:16s} | adv={adv}u | {styles} styles | {n} patched TTFs + {n} WOFF2s verified")
        all_errors.extend(errs)

    if all_errors:
        print("\nFAILURES:", file=sys.stderr)
        for e in all_errors:
            print(f"  - {e}", file=sys.stderr)
        sys.exit(1)

    print(f"\nALL {total_checked} Nerd Font TTFs (+ {total_checked} WOFF2s) across {len(EXPECTED_FAMILIES)} families PASSED 100%.")


if __name__ == "__main__":
    main()
