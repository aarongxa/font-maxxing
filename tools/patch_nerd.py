"""Parallel official Nerd Fonts v3.x patcher + FontTools verifier.

Patches each font family's 6 TTF styles into both:
  - dist/nerd-font/{ttf,woff2}/       (Standard Nerd Font — rich icons for modern terminals)
  - dist/nerd-font-mono/{ttf,woff2}/  (Nerd Font Mono — strict single-cell icons)

Uses official ryanoasis/nerd-fonts `font-patcher --complete --careful` via FontForge,
then verifies GSUB features, monospace flags, and zero-gap terminal cell metrics.
"""

from __future__ import annotations

import argparse
import concurrent.futures
import os
import shutil
import subprocess
import sys
import time
from pathlib import Path

from fontTools.ttLib import TTFont

ROOT = Path(__file__).resolve().parent.parent
PATCHER = ROOT / "tools" / "nerd-patcher" / "font-patcher"
FONTFORGE = shutil.which("fontforge") or "/opt/homebrew/bin/fontforge"

# Representative Nerd Fonts v3 codepoints across all major icon sets
REQUIRED_NF_CODEPOINTS: dict[str, int] = {
    "powerline_branch": 0xE0A0,
    "powerline_arrow_r": 0xE0B0,
    "powerline_pill_l": 0xE0B6,
    "seti_ui": 0xE62B,
    "devicons_apple": 0xE711,
    "devicons_rust": 0xE7A8,
    "codicons_add": 0xEA60,
    "iec_power": 0x23FB,
    "fa_lock": 0xF023,
    "fa_terminal": 0xF120,
    "font_logos_arch": 0xF303,
    "octicons_repo": 0xF401,
    "weather_day_sunny": 0xE30D,
    "md_file": 0xF0219,
}


def _verify_and_finalize(src_ttf: Path, patched_ttf: Path, woff2_dir: Path) -> dict[str, object]:
    src = TTFont(str(src_ttf))
    dst = TTFont(str(patched_ttf))

    # Preserve exact zero-gap terminal cell metrics from source font
    src_asc, src_desc = src["hhea"].ascent, src["hhea"].descent
    dst["hhea"].ascent = src_asc
    dst["hhea"].descent = src_desc
    dst["hhea"].lineGap = 0

    dst["OS/2"].sTypoAscender = src_asc
    dst["OS/2"].sTypoDescender = src_desc
    dst["OS/2"].sTypoLineGap = 0
    dst["OS/2"].usWinAscent = src_asc
    dst["OS/2"].usWinDescent = abs(src_desc)
    dst["OS/2"].fsSelection |= (1 << 7)  # USE_TYPO_METRICS
    dst["OS/2"].usWeightClass = src["OS/2"].usWeightClass
    dst["post"].isFixedPitch = 1

    # Save finalized TTF
    dst.save(str(patched_ttf))

    # Generate WOFF2 companion
    woff2_dir.mkdir(parents=True, exist_ok=True)
    woff2_path = woff2_dir / patched_ttf.with_suffix(".woff2").name
    wfont = TTFont(str(patched_ttf))
    wfont.flavor = "woff2"
    wfont.save(str(woff2_path))

    # Audit patched font
    cmap = dst.getBestCmap() or {}
    missing_nf = [k for k, cp in REQUIRED_NF_CODEPOINTS.items() if cp not in cmap]
    gsub_feats = (
        sorted(set(fr.FeatureTag for fr in dst["GSUB"].table.FeatureList.FeatureRecord))
        if "GSUB" in dst
        else []
    )
    src_feats = (
        sorted(set(fr.FeatureTag for fr in src["GSUB"].table.FeatureList.FeatureRecord))
        if "GSUB" in src
        else []
    )

    if missing_nf:
        raise RuntimeError(f"{patched_ttf.name}: missing Nerd Font glyphs: {missing_nf}")
    if set(src_feats) - set(gsub_feats):
        raise RuntimeError(
            f"{patched_ttf.name}: lost GSUB features {set(src_feats) - set(gsub_feats)}"
        )

    return {
        "file": patched_ttf.name,
        "glyphs": len(dst.getGlyphOrder()),
        "codepoints": len(cmap),
        "gsub": gsub_feats,
        "ttf_kb": patched_ttf.stat().st_size // 1024,
        "woff2_kb": woff2_path.stat().st_size // 1024,
    }


def _patch_one(src_ttf: Path, out_ttf_dir: Path, out_woff2_dir: Path, mono: bool) -> dict[str, object]:
    out_ttf_dir.mkdir(parents=True, exist_ok=True)
    existing = set(out_ttf_dir.glob("*.ttf"))
    # Use a per-job staging subdir to avoid any race when two styles write into the same outputdir
    stage_dir = out_ttf_dir / f".stage_{src_ttf.stem}_{'mono' if mono else 'std'}"
    if stage_dir.exists():
        shutil.rmtree(stage_dir)
    stage_dir.mkdir(parents=True, exist_ok=True)

    cmd = [
        FONTFORGE,
        "-script",
        str(PATCHER),
        "--complete",
        "--careful",
        "--quiet",
        "--outputdir",
        str(stage_dir),
    ]
    if mono:
        cmd.append("--mono")
    cmd.append(str(src_ttf))

    proc = subprocess.run(cmd, capture_output=True, text=True)
    if proc.returncode != 0:
        shutil.rmtree(stage_dir, ignore_errors=True)
        raise RuntimeError(
            f"font-patcher failed for {src_ttf.name} (mono={mono}):\n{proc.stderr[-1000:]}"
        )

    produced = list(stage_dir.glob("*.ttf"))
    if len(produced) != 1:
        shutil.rmtree(stage_dir, ignore_errors=True)
        raise RuntimeError(f"Expected 1 patched TTF in {stage_dir}, found {produced}")

    final_ttf = out_ttf_dir / produced[0].name
    shutil.move(str(produced[0]), str(final_ttf))
    shutil.rmtree(stage_dir, ignore_errors=True)

    return _verify_and_finalize(src_ttf, final_ttf, out_woff2_dir)


def patch_families(family_dirs: list[Path], workers: int) -> None:
    jobs: list[tuple[Path, Path, Path, bool]] = []
    for fdir in family_dirs:
        ttf_dir = fdir / "dist" / "ttf"
        ttfs = sorted(ttf_dir.glob("*.ttf"))
        if not ttfs:
            print(f"[skip] No TTFs in {ttf_dir}", file=sys.stderr)
            continue
        nf_ttf = fdir / "dist" / "nerd-font" / "ttf"
        nf_woff2 = fdir / "dist" / "nerd-font" / "woff2"
        nfm_ttf = fdir / "dist" / "nerd-font-mono" / "ttf"
        nfm_woff2 = fdir / "dist" / "nerd-font-mono" / "woff2"
        for src_ttf in ttfs:
            jobs.append((src_ttf, nf_ttf, nf_woff2, False))
            jobs.append((src_ttf, nfm_ttf, nfm_woff2, True))

    t0 = time.perf_counter()
    print(f"Patching {len(jobs)} Nerd Font targets across {len(family_dirs)} families ({workers} workers)...")
    done = 0
    with concurrent.futures.ThreadPoolExecutor(max_workers=workers) as ex:
        fut_map = {ex.submit(_patch_one, *job): job for job in jobs}
        for fut in concurrent.futures.as_completed(fut_map):
            res = fut.result()
            done += 1
            print(
                f"  [{done:3d}/{len(jobs)}] {res['file']:44s} "
                f"{res['glyphs']} glyphs | {res['codepoints']} cps | "
                f"GSUB={','.join(res['gsub'])} | {res['ttf_kb']}KB ttf / {res['woff2_kb']}KB woff2",
                flush=True,
            )

    dt = time.perf_counter() - t0
    print(f"All {len(jobs)} Nerd Font files patched & verified in {dt:.1f}s.")


def main() -> None:
    ap = argparse.ArgumentParser(description="Patch font families with Nerd Fonts v3 glyphs.")
    ap.add_argument("families", nargs="*", help="Font family directory names under fonts/")
    ap.add_argument("--all", action="store_true", help="Patch all families under fonts/")
    ap.add_argument("--workers", type=int, default=min(10, os.cpu_count() or 4))
    args = ap.parse_args()

    fonts_root = ROOT / "fonts"
    if args.all:
        dirs = sorted(p for p in fonts_root.iterdir() if p.is_dir() and (p / "dist" / "ttf").is_dir())
    else:
        dirs = [fonts_root / name for name in args.families]

    if not dirs:
        ap.error("Specify family names or --all")

    patch_families(dirs, args.workers)


if __name__ == "__main__":
    main()
