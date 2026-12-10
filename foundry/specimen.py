"""Visual proof & Retina/4K Nerd Font specimen renderer for all 14 Font-Maxxing families."""

from __future__ import annotations

import shutil
import subprocess
import sys
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
HB_VIEW = shutil.which("hb-view") or "/opt/homebrew/bin/hb-view"

ALL_NINE_CATALOG: list[dict[str, object]] = [
    {"slug": "carbon-mono",    "name": "Carbon Mono",    "ps": "CarbonMono",    "adv": 540, "accent": "F87171", "tag": "Retro-Technical Compact (540u) — Core Trio"},
    {"slug": "jetstream-mono", "name": "Jetstream Mono", "ps": "JetstreamMono", "adv": 600, "accent": "C084FC", "tag": "JetBrains-Faithful Geometric (600u) — Core Trio"},
    {"slug": "kestrel-mono",   "name": "Kestrel Mono",   "ps": "KestrelMono",   "adv": 600, "accent": "60A5FA", "tag": "Crisp Superellipse Coding (600u) — Core Trio"},
    {"slug": "duskloom-mono",  "name": "Duskloom Mono",  "ps": "DuskloomMono",  "adv": 610, "accent": "C4B5FD", "tag": "Fantasy / Chunky Full-Pill Circular & 12° Cursive Italic"},
    {"slug": "runewake-mono",  "name": "Runewake Mono",  "ps": "RunewakeMono",  "adv": 610, "accent": "FCD34D", "tag": "Fantasy / Typewriter Slab-Serif, Ball Terminals & Barred 0"},
    {"slug": "voidframe-mono", "name": "Voidframe Mono", "ps": "VoidframeMono", "adv": 650, "accent": "38BDF8", "tag": "Sci-Fi / Low-Slung 650u 45°-Octagonal Cyberpunk HUD"},
    {"slug": "warpwell-mono",  "name": "Warpwell Mono",  "ps": "WarpwellMono",  "adv": 470, "accent": "34D399", "tag": "Sci-Fi / Tall 795-Cap Ultra-Condensed 470u (+28% cols)"},
    {"slug": "pyrelith-mono",  "name": "Pyrelith Mono",  "ps": "PyrelithMono",  "adv": 620, "accent": "FB7185", "tag": "Science-Fantasy / 0.48 High-Contrast Didone Wedge Editorial"},
    {"slug": "emberfen-mono",  "name": "Emberfen Mono",  "ps": "EmberfenMono",  "adv": 610, "accent": "FDBA74", "tag": "Fantasy / Airy 485 x-Height Circular Humanist & Splayed M/W"},
]

DYSLEXIA_FIVE_CATALOG: list[dict[str, object]] = [
    {"slug": "gravhelm-mono",  "name": "Gravhelm Mono",  "ps": "GravhelmMono",  "adv": 650, "accent": "67E8F9", "tag": "2.25x Pear Heavy-Bottom Teardrop Gravity — anti-mirroring b/d/p/q/6/9"},
    {"slug": "tachylux-mono",  "name": "Tachylux Mono",  "ps": "TachyluxMono",  "adv": 615, "accent": "A78BFA", "tag": "High-Silhouette Hyperlegible (492 x-h / 808 asc) — 55° cuts & 1.34x punct"},
    {"slug": "exospan-mono",   "name": "Exospan Mono",   "ps": "ExospanMono",   "adv": 720, "accent": "5EEAD4", "tag": "Ultra-Wide 720u Anti-Crowding + Soft Pill-Rounded Eye-Tracking Slabs"},
    {"slug": "navdeck-mono",   "name": "Navdeck Mono",   "ps": "NavdeckMono",   "adv": 660, "accent": "FDE047", "tag": "Full Eurostile/B612 Square-Screen HUD (boxy S/2/3/5/6/9, 102u strokes)"},
    {"slug": "veloflux-mono",  "name": "Veloflux Mono",  "ps": "VelofluxMono",  "adv": 630, "accent": "FDA4AF", "tag": "Handwritten Marker Casual — expressive curved stems, tilted 'e' & 1-story 'a'"},
]

NF_ICON_LINE = "\ue0b6\ue0a0 main\ue0b0  \ue711 \ue73c \ue7a8 \ue62b \uf120 \uf023 \uf303 \uf401 \uea60 \ue30d \u23fb \U000f0219"


def hb_render(
    font_file: Path,
    text: str,
    font_size: int = 44,
    fg: str = "E6EDF3",
    bg: str = "0F141B",
    margin: str = "24",
    line_space: int = 10,
    features: str | None = None,
) -> Image.Image:
    tmp = font_file.parent / f"_tmp_hb_{font_file.stem}.png"
    cmd = [
        HB_VIEW, str(font_file),
        f"--font-size={font_size}", f"--foreground={fg}", f"--background={bg}",
        f"--margin={margin}", f"--line-space={line_space}",
        "--output-format=png", f"--output-file={tmp}",
    ]
    if features:
        cmd.append(f"--features={features}")
    cmd.extend(["--", text])
    subprocess.run(cmd, check=True)
    img = Image.open(tmp).convert("RGB")
    tmp.unlink(missing_ok=True)
    return img


def stack_vertical(images: list[Image.Image], bg_rgb: tuple[int, int, int], pad: int = 8) -> Image.Image:
    w = max(im.width for im in images)
    h = sum(im.height for im in images) + pad * (len(images) - 1)
    canvas = Image.new("RGB", (w, h), bg_rgb)
    y = 0
    for im in images:
        canvas.paste(im, (0, y))
        y += im.height + pad
    return canvas


def render_nerd_proof_for_family(entry: dict[str, object]) -> Path:
    slug = str(entry["slug"])
    ps = str(entry["ps"])
    name = str(entry["name"])
    accent = str(entry["accent"])
    tag = str(entry["tag"])
    fdir = ROOT / "fonts" / slug
    nf_dir = fdir / "dist" / "nerd-font" / "ttf"
    out_dir = fdir / "specimens"
    out_dir.mkdir(parents=True, exist_ok=True)

    reg = nf_dir / f"{ps}NerdFont-Regular.ttf"
    med = nf_dir / f"{ps}NerdFont-Medium.ttf"
    semi = nf_dir / f"{ps}NerdFont-SemiBold.ttf"
    bold = nf_dir / f"{ps}NerdFont-Bold.ttf"
    ital = nf_dir / f"{ps}NerdFont-Italic.ttf"

    bg_ide = "0F141B"
    p_hdr = hb_render(bold, f"{name.upper()} NERD FONT  —  {tag}", font_size=34, fg=accent, bg=bg_ide, margin="28 32 10 32")
    p_alpha = hb_render(
        reg,
        "ABCDEFGHIJKLMNOPQRSTUVWXYZ   0123456789   0O  1lI|  bd pq nu 69\n"
        "abcdefghijklmnopqrstuvwxyz   !\"#$%&'()*+,-./:;<=>?@[\\]^_`{|}~\n"
        "ÀÁÂÃÄÅ ÈÉÊË Ñ ÒÓÔÕÖ ÙÚÛÜ  àáâãäå èéêë ñ òóôõö ùúûü  ← → ↑ ↓ ↔ ≠ ≤ ≥ ✓ ✗",
        font_size=38, fg="E6EDF3", bg=bg_ide, margin="12 32 12 32", line_space=12, features="-calt",
    )
    p_alt0 = hb_render(reg, "Zero alternate (+zero / +ss01):  0000 0xDEADBEEF 1024.00", font_size=34, fg="94A3B8", bg=bg_ide, margin="4 32 12 32", features="+zero")
    p_ital = hb_render(ital, "True Italic: The quick brown fox jumps over a lazy dog! // a f g k l 0123456789", font_size=36, fg="CBD5E1", bg=bg_ide, margin="6 32 14 32")
    p_code = hb_render(
        semi if semi.exists() else reg,
        f"// Retina / 4K {'SemiBold (600)' if semi.exists() else 'Regular (400)'} code specimen\n"
        "pub fn warp_jump<T: Ord>(nodes: &[T], cap: usize) -> Result<usize, Err> {\n"
        "    let mut hops := 0;  /* ligatures: === !== <= >= -> => |> <| && || ** ?? */\n"
        "    if nodes.len() >= cap && hops != 0 { return Ok(hops << 1); }\n"
        "    nodes |> filter(|x| x <= cap) ?? Err(0x7F)\n"
        "}",
        font_size=34, fg="D1D9E6", bg=bg_ide, margin="10 32 16 32", line_space=10,
    )
    nf_row = f" {NF_ICON_LINE}"
    nf_row_padded = nf_row + " " * max(1, 63 - len(nf_row))
    p_term = hb_render(
        reg,
        "╭───────────────────────────────────────────────────────────────╮\n"
        f"│{nf_row_padded}│\n"
        "├────────────────────────────┬──────────────────────────────────┤\n"
        "│ CPU  ████████████▓▒░  78%  │ ╔════════════╦═════════════════╗ │\n"
        "│ NET  ▁▂▃▄▅▆▇█▇▆▅▄▃▂▁       │ ║ ┏━━━┳━━━┓  ║ ⠋⠙⠹⠸⠼⠴⠦⠧⠇⠏ ⣿⣶⣤  ║ │\n"
        "│  NORMAL  UTF-8  100%    │ ║ ┗━━━┻━━━┛  ║ ╱╲╳ ▀▄▌▐ ■□▲▼◆  ║ │\n"
        "╰────────────────────────────┴──────────────────────────────────╯",
        font_size=34, fg="E6EDF3", bg=bg_ide, margin="12 32 24 32", line_space=0,
    )
    weight_rows = [
        hb_render(reg, f"Regular  (400):  fn retina() -> Ok(0x79)  {NF_ICON_LINE}", font_size=30, fg="E6EDF3", bg=bg_ide, margin="4 32"),
        hb_render(med, f"Medium   (500):  fn retina() -> Ok(0x79)  {NF_ICON_LINE}", font_size=30, fg="E6EDF3", bg=bg_ide, margin="4 32"),
    ]
    if semi.exists():
        weight_rows.append(hb_render(semi, f"SemiBold (600):  fn retina() -> Ok(0x79)  {NF_ICON_LINE}", font_size=30, fg="F8FAFC", bg=bg_ide, margin="4 32"))
    weight_rows.append(hb_render(bold, f"Bold     (700):  fn retina() -> Ok(0x79)  {NF_ICON_LINE}", font_size=30, fg="FFFFFF", bg=bg_ide, margin="4 32 16 32"))
    p_weights = stack_vertical(weight_rows, (15, 20, 27), pad=2)

    out_path = out_dir / "specimen_nerd_font.png"
    stack_vertical([p_hdr, p_alpha, p_alt0, p_ital, p_code, p_term, p_weights], (15, 20, 27), pad=6).save(out_path)
    return out_path


def render_master_comparison() -> Path:
    out_dir = ROOT / "specimens"
    out_dir.mkdir(parents=True, exist_ok=True)
    bg_ide = "0F141B"
    panels: list[Image.Image] = []

    title_font = ROOT / "fonts" / "voidframe-mono" / "dist" / "nerd-font" / "ttf" / "VoidframeMonoNerdFont-Bold.ttf"
    panels.append(hb_render(
        title_font,
        "FONT-MAXXING  —  CORE 3 + 6 SCI-FI/FANTASY NERD FONTS  (RETINA / 4K / UHD)",
        font_size=30, fg="F8FAFC", bg=bg_ide, margin="28 32 14 32",
    ))

    for entry in ALL_NINE_CATALOG:
        slug = str(entry["slug"])
        ps = str(entry["ps"])
        name = str(entry["name"])
        adv = entry["adv"]
        accent = str(entry["accent"])
        tag = str(entry["tag"])
        nf_dir = ROOT / "fonts" / slug / "dist" / "nerd-font" / "ttf"
        reg = nf_dir / f"{ps}NerdFont-Regular.ttf"
        semi = nf_dir / f"{ps}NerdFont-SemiBold.ttf"
        bold = nf_dir / f"{ps}NerdFont-Bold.ttf"
        ital = nf_dir / f"{ps}NerdFont-Italic.ttf"

        panels.append(hb_render(bold, f"{name} Nerd Font  ({adv}u)  |  {tag}", font_size=26, fg=accent, bg=bg_ide, margin="16 32 4 32"))
        panels.append(hb_render(
            reg,
            f"Reg  400: fn launch(id: u64) -> Result<bool> {{ id === 0x017 && g <= 9 }}  {NF_ICON_LINE}",
            font_size=28, fg="E6EDF3", bg=bg_ide, margin="4 32 2 32",
        ))
        if semi.exists():
            panels.append(hb_render(
                semi,
                "Semi 600: ABCDEFGHKMNOPQRW  abdefghkmoqrstwy  0123456789  { ( [ ] ) }",
                font_size=26, fg="CBD5E1", bg=bg_ide, margin="2 32 2 32",
            ))
        panels.append(hb_render(
            ital,
            "Italic:   The quick brown fox jumps over a lazy dog! // a f g k r s y z 0123456789",
            font_size=24, fg="94A3B8", bg=bg_ide, margin="2 32 10 32",
        ))

    out_path = out_dir / "all_nine_nerd_fonts.png"
    stack_vertical(panels, (15, 20, 27), pad=2).save(out_path)
    return out_path


def render_dyslexia_comparison() -> Path:
    out_dir = ROOT / "specimens"
    out_dir.mkdir(parents=True, exist_ok=True)
    bg_ide = "0F141B"
    panels: list[Image.Image] = []

    title_font = ROOT / "fonts" / "gravhelm-mono" / "dist" / "nerd-font" / "ttf" / "GravhelmMonoNerdFont-Bold.ttf"
    panels.append(hb_render(
        title_font,
        "FONT-MAXXING  —  5 READABILITY, CODING & DYSLEXIA NERD FONTS  (RETINA / 4K)",
        font_size=30, fg="F8FAFC", bg=bg_ide, margin="28 32 14 32",
    ))

    for entry in DYSLEXIA_FIVE_CATALOG:
        slug = str(entry["slug"])
        ps = str(entry["ps"])
        name = str(entry["name"])
        adv = entry["adv"]
        accent = str(entry["accent"])
        tag = str(entry["tag"])
        nf_dir = ROOT / "fonts" / slug / "dist" / "nerd-font" / "ttf"
        reg = nf_dir / f"{ps}NerdFont-Regular.ttf"
        semi = nf_dir / f"{ps}NerdFont-SemiBold.ttf"
        bold = nf_dir / f"{ps}NerdFont-Bold.ttf"
        ital = nf_dir / f"{ps}NerdFont-Italic.ttf"

        panels.append(hb_render(bold, f"{name} Nerd Font  ({adv}u)  |  {tag}", font_size=26, fg=accent, bg=bg_ide, margin="16 32 4 32"))
        panels.append(hb_render(
            reg,
            "Reg  400: bd pq nu 69 0O 1lI| 5S 2Z 8B aoec rn m .,;:!?  "
            f"{NF_ICON_LINE}",
            font_size=28, fg="E6EDF3", bg=bg_ide, margin="4 32 2 32",
        ))
        panels.append(hb_render(
            semi,
            "Semi 600: fn parse(buf: &[u8]) -> Result<u64> { b != d && p <= q && n !== u }",
            font_size=28, fg="F8FAFC", bg=bg_ide, margin="2 32 2 32",
        ))
        panels.append(hb_render(
            ital,
            "Italic:   The quick brown fox jumps over a lazy dog! // b d p q n u 6 9 0 O 1 l I",
            font_size=24, fg="94A3B8", bg=bg_ide, margin="2 32 10 32",
        ))

    out_path = out_dir / "dyslexia_five_nerd_fonts.png"
    stack_vertical(panels, (15, 20, 27), pad=2).save(out_path)
    return out_path


def main() -> None:
    only_dys = "--dyslexia-only" in sys.argv
    if only_dys:
        for entry in DYSLEXIA_FIVE_CATALOG:
            p = render_nerd_proof_for_family(entry)
            print(f"[specimen] {p.relative_to(ROOT)}")
        dys = render_dyslexia_comparison()
        print(f"[dyslexia] {dys.relative_to(ROOT)}")
        return

    for entry in ALL_NINE_CATALOG + DYSLEXIA_FIVE_CATALOG:
        p = render_nerd_proof_for_family(entry)
        print(f"[specimen] {p.relative_to(ROOT)}")
    master = render_master_comparison()
    print(f"[master]   {master.relative_to(ROOT)}")
    dys = render_dyslexia_comparison()
    print(f"[dyslexia] {dys.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
