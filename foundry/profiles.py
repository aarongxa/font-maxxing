"""Design profiles and typographic metrics for 6 unique Sci-Fi / Fantasy terminal fonts."""

from __future__ import annotations

from dataclasses import dataclass
import math


@dataclass(frozen=True)
class FontProfile:
    slug: str
    family_name: str
    ps_prefix: str
    vendor_id: str
    tagline: str
    genre: str
    description: str

    # Cell & vertical proportions (1000 UPM, cell_top=950, cell_bottom=-250)
    advance: int
    x_height: float
    cap_height: float
    ascender: float
    descender: float
    side_bearing: float
    wide_bearing: float
    narrow_bearing: float

    # Optical geometry & stroke contrast
    overshoot: float
    super_k: float
    italic_deg: float
    sh_ratio: float          # sh / sv optical contrast ratio (0.72 high-contrast .. 0.94 monolinear)
    regular_sv: float        # Regular (400) vertical stem width
    medium_sv: float         # Medium (500) vertical stem width
    bold_sv: float           # Bold (700) vertical stem width

    # Structural design identity axes
    bowl_style: str          # "squircle" | "octagonal" | "slab" | "chiseled"
    terminal_style: str      # "rounded" | "slab" | "chamfer" | "angled" | "flat" | "chisel"
    dot_style: str           # "round_soft" | "diamond" | "octagon" | "pill" | "lozenge" | "circle"
    zero_default: str        # "dotted" | "barred" | "slashed"
    zero_alt: str            # "slashed" | "dotted"
    g_style: str             # "single" | "double"
    seven_style: str         # "curved" | "hooked" | "crossed" | "straight"
    q_tail_style: str        # "external" | "slash" | "chamfer"
    m_apex_ratio: float      # height of M inner V apex relative to cap_height (0.08..0.34)
    asterisk_points: int     # 5 or 6
    brace_style: str         # "rounded" | "classic" | "chamfer" | "sharp"
    slanted_leq: bool        # parallel-slanted <= >= vs horizontal-bar <= >=
    accent_color: str        # hex accent color for specimen headers

    # Dyslexia & hyperlegibility ergonomic parameters (backward-compatible defaults)
    bottom_weight: float = 1.0    # >1.0 thickens lower bowl arcs & baseline bars (gravity anchor)
    anti_mirror: bool = False     # Asymmetric b/d, p/q, n/u, and non-rotated 6/9
    single_story_a: bool = False  # Open single-story 'a' in upright Roman (eliminates a/o/e confusion)
    wide_aperture: bool = False   # Extra-wide open apertures on C, c, e, s, S, 3, 5
    punct_scale: float = 1.0      # Oversized clear punctuation dots/commas/semicolons for code
    category: str = "scifi-fantasy"

    @property
    def has_slabs(self) -> bool:
        return self.terminal_style == "slab"

    @property
    def rounded_caps(self) -> bool:
        return self.terminal_style == "rounded"

    @property
    def is_octagonal(self) -> bool:
        return self.bowl_style == "octagonal"

    @property
    def has_inktraps(self) -> bool:
        return self.bowl_style == "chiseled"


@dataclass(frozen=True)
class StyleConfig:
    profile: FontProfile
    name: str
    subfamily: str
    style_name: str
    weight_class: int
    is_bold: bool
    is_italic: bool

    sv: float
    sh: float
    sd: float
    thin: float
    hair: float
    box_light: float
    box_heavy: float

    upm: int = 1000
    cell_top: float = 950.0
    cell_bottom: float = -250.0

    @property
    def advance(self) -> int:
        return self.profile.advance

    @property
    def x_height(self) -> float:
        return self.profile.x_height

    @property
    def cap_height(self) -> float:
        return self.profile.cap_height

    @property
    def ascender(self) -> float:
        return self.profile.ascender

    @property
    def descender(self) -> float:
        return self.profile.descender

    @property
    def side_bearing(self) -> float:
        return self.profile.side_bearing

    @property
    def wide_bearing(self) -> float:
        return self.profile.wide_bearing

    @property
    def narrow_bearing(self) -> float:
        return self.profile.narrow_bearing

    @property
    def overshoot(self) -> float:
        return self.profile.overshoot

    @property
    def super_k(self) -> float:
        return self.profile.super_k

    @property
    def italic_deg(self) -> float:
        return self.profile.italic_deg

    @property
    def slant(self) -> float:
        return math.tan(math.radians(self.italic_deg)) if self.is_italic else 0.0

    @property
    def left(self) -> float:
        return self.side_bearing

    @property
    def right(self) -> float:
        return self.advance - self.side_bearing

    @property
    def body_w(self) -> float:
        return self.right - self.left

    @property
    def wx(self) -> float:
        """Horizontal scale factor relative to a 484u standard body width."""
        return self.body_w / 484.0

    @property
    def mid_x(self) -> float:
        return self.advance / 2.0

    @property
    def mid_y(self) -> float:
        return self.x_height * 0.50

    @property
    def cap_mid_y(self) -> float:
        return self.cap_height * 0.52

    @property
    def cell_mid_y(self) -> float:
        return (self.cell_top + self.cell_bottom) / 2.0

    @property
    def postscript_name(self) -> str:
        return f"{self.profile.ps_prefix}-{self.name}"

    @property
    def full_name(self) -> str:
        if self.name == "Regular":
            return self.profile.family_name
        return f"{self.profile.family_name} {self.subfamily}"


def build_styles(profile: FontProfile) -> list[StyleConfig]:
    """Derive 6 optically calibrated styles (Regular/Medium/Bold x Roman/Italic)."""
    r = profile.sh_ratio
    # Clamp scale for box-drawing weights so narrow 500u cells stay crisp
    box_scale = min(1.0, profile.advance / 600.0)

    def make(
        name: str,
        subfamily: str,
        style_name: str,
        wc: int,
        is_bold: bool,
        is_italic: bool,
        sv: float,
        bl: float,
        bh: float,
    ) -> StyleConfig:
        if is_italic:
            sv = round(sv * 0.975, 1)
        sh = round(sv * r, 1)
        sd = round(sv * (0.94 + (r - 0.85) * 0.25), 1)
        thin = round(sh * 0.88, 1)
        hair = round(sh * 0.74, 1)
        return StyleConfig(
            profile=profile,
            name=name,
            subfamily=subfamily,
            style_name=style_name,
            weight_class=wc,
            is_bold=is_bold,
            is_italic=is_italic,
            sv=sv,
            sh=sh,
            sd=sd,
            thin=thin,
            hair=hair,
            box_light=round(bl * box_scale, 1),
            box_heavy=round(bh * box_scale, 1),
        )

    return [
        make("Regular", "Regular", "Regular", 400, False, False, profile.regular_sv, 64.0, 122.0),
        make("Medium", "Medium", "Regular", 500, False, False, profile.medium_sv, 72.0, 134.0),
        make("Bold", "Bold", "Bold", 700, True, False, profile.bold_sv, 84.0, 152.0),
        make("Italic", "Italic", "Italic", 400, False, True, profile.regular_sv, 64.0, 122.0),
        make("MediumItalic", "Medium Italic", "Italic", 500, False, True, profile.medium_sv, 72.0, 134.0),
        make("BoldItalic", "Bold Italic", "Bold Italic", 700, True, True, profile.bold_sv, 84.0, 152.0),
    ]


# ---------------------------------------------------------------------------
# THE 6 UNIQUE SCI-FI & FANTASY TERMINAL NERD FONT PROFILES
# ---------------------------------------------------------------------------

DUSKLOOM = FontProfile(
    slug="duskloom-mono",
    family_name="Duskloom Mono",
    ps_prefix="DuskloomMono",
    vendor_id="DSKL",
    tagline="Cozy-arcane soft-rounded terminal monospace with pill terminals & 12° cursive italics",
    genre="Fantasy / Cozy-Arcane",
    description=(
        "A warm, soft-rounded coding and terminal monospace typeface inspired by twilight lantern-lit "
        "studies, featuring pill-rounded stroke terminals, gentle superellipse bowls, oval-dotted zero, "
        "and flowing 12-degree cursive italics."
    ),
    advance=600,
    x_height=545.0,
    cap_height=725.0,
    ascender=755.0,
    descender=-230.0,
    side_bearing=60.0,
    wide_bearing=42.0,
    narrow_bearing=80.0,
    overshoot=13.0,
    super_k=0.56,
    italic_deg=12.0,
    sh_ratio=0.93,
    regular_sv=83.0,
    medium_sv=99.0,
    bold_sv=125.0,
    bowl_style="squircle",
    terminal_style="rounded",
    dot_style="round_soft",
    zero_default="dotted",
    zero_alt="slashed",
    g_style="single",
    seven_style="curved",
    q_tail_style="external",
    m_apex_ratio=0.14,
    asterisk_points=6,
    brace_style="rounded",
    slanted_leq=True,
    accent_color="C4B5FD",
)

RUNEWAKE = FontProfile(
    slug="runewake-mono",
    family_name="Runewake Mono",
    ps_prefix="RunewakeMono",
    vendor_id="RNWK",
    tagline="Arcane architectural slab-serif terminal monospace with diamond dots & barred zero",
    genre="Fantasy / Arcane Grimoire",
    description=(
        "An editorial slab-serif coding and terminal typeface forged with crisp geometric slab feet, "
        "faceted diamond punctuation dots, true double-story g, center-barred zero, and composed "
        "8-degree scholarly italics."
    ),
    advance=600,
    x_height=518.0,
    cap_height=735.0,
    ascender=762.0,
    descender=-232.0,
    side_bearing=58.0,
    wide_bearing=40.0,
    narrow_bearing=76.0,
    overshoot=11.0,
    super_k=0.60,
    italic_deg=8.0,
    sh_ratio=0.84,
    regular_sv=84.0,
    medium_sv=100.0,
    bold_sv=126.0,
    bowl_style="slab",
    terminal_style="slab",
    dot_style="diamond",
    zero_default="barred",
    zero_alt="dotted",
    g_style="double",
    seven_style="hooked",
    q_tail_style="external",
    m_apex_ratio=0.10,
    asterisk_points=6,
    brace_style="classic",
    slanted_leq=False,
    accent_color="FCD34D",
)

VOIDFRAME = FontProfile(
    slug="voidframe-mono",
    family_name="Voidframe Mono",
    ps_prefix="VoidframeMono",
    vendor_id="VDFR",
    tagline="Wide 640u octagonal 45°-chamfered orbital command-bridge HUD monospace",
    genre="Sci-Fi / Orbital Bridge HUD",
    description=(
        "A wide, precision-machined sci-fi terminal typeface built on 45-degree chamfered octagonal "
        "geometry, hexagonal-cut dots, angular command braces, slashed zero, and crisp 10-degree "
        "tactical italics across a spacious 640-unit cell."
    ),
    advance=640,
    x_height=560.0,
    cap_height=735.0,
    ascender=755.0,
    descender=-225.0,
    side_bearing=62.0,
    wide_bearing=44.0,
    narrow_bearing=84.0,
    overshoot=8.0,
    super_k=0.72,
    italic_deg=10.0,
    sh_ratio=0.90,
    regular_sv=86.0,
    medium_sv=103.0,
    bold_sv=130.0,
    bowl_style="octagonal",
    terminal_style="chamfer",
    dot_style="octagon",
    zero_default="slashed",
    zero_alt="dotted",
    g_style="single",
    seven_style="hooked",
    q_tail_style="chamfer",
    m_apex_ratio=0.22,
    asterisk_points=6,
    brace_style="chamfer",
    slanted_leq=True,
    accent_color="38BDF8",
)

WARPWELL = FontProfile(
    slug="warpwell-mono",
    family_name="Warpwell Mono",
    ps_prefix="WarpwellMono",
    vendor_id="WRPW",
    tagline="Ultra-compact 500u condensed deep-space telemetry monospace (+20% more columns)",
    genre="Sci-Fi / Deep-Space Condensed",
    description=(
        "An ultra-dense 500-unit condensed terminal and tmux-grid typeface delivering 20% more "
        "columns per pane, with tall 565 x-height, vertical stadium bowls, pill dots, dotted zero, "
        "and brisk 11-degree starfighter telemetry italics."
    ),
    advance=500,
    x_height=565.0,
    cap_height=755.0,
    ascender=775.0,
    descender=-225.0,
    side_bearing=44.0,
    wide_bearing=30.0,
    narrow_bearing=60.0,
    overshoot=11.0,
    super_k=0.61,
    italic_deg=11.0,
    sh_ratio=0.89,
    regular_sv=72.0,
    medium_sv=86.0,
    bold_sv=108.0,
    bowl_style="squircle",
    terminal_style="flat",
    dot_style="pill",
    zero_default="dotted",
    zero_alt="slashed",
    g_style="single",
    seven_style="straight",
    q_tail_style="slash",
    m_apex_ratio=0.18,
    asterisk_points=5,
    brace_style="sharp",
    slanted_leq=True,
    accent_color="34D399",
)

PYRELITH = FontProfile(
    slug="pyrelith-mono",
    family_name="Pyrelith Mono",
    ps_prefix="PyrelithMono",
    vendor_id="PYRL",
    tagline="High-contrast modulated inktrap science-fantasy monospace with crossed 7 & lozenge dots",
    genre="Science-Fantasy / Obsidian Editorial",
    description=(
        "A high-contrast editorial terminal typeface pairing bold vertical stems with crisp "
        "modulated horizontals (0.73 contrast), optical inktrap vertex notches, faceted lozenge "
        "dots, European crossed 7, and hairline-slashed zero in a relaxed 620-unit grid."
    ),
    advance=620,
    x_height=530.0,
    cap_height=745.0,
    ascender=768.0,
    descender=-230.0,
    side_bearing=62.0,
    wide_bearing=44.0,
    narrow_bearing=82.0,
    overshoot=12.0,
    super_k=0.58,
    italic_deg=10.0,
    sh_ratio=0.73,
    regular_sv=92.0,
    medium_sv=108.0,
    bold_sv=134.0,
    bowl_style="chiseled",
    terminal_style="chisel",
    dot_style="lozenge",
    zero_default="slashed",
    zero_alt="dotted",
    g_style="single",
    seven_style="crossed",
    q_tail_style="external",
    m_apex_ratio=0.26,
    asterisk_points=5,
    brace_style="sharp",
    slanted_leq=False,
    accent_color="FB7185",
)

EMBERFEN = FontProfile(
    slug="emberfen-mono",
    family_name="Emberfen Mono",
    ps_prefix="EmberfenMono",
    vendor_id="EMBF",
    tagline="Airy humanist mist-lantern monospace with soft ovals, angled apertures & double-story g",
    genre="Fantasy / Humanist Lantern",
    description=(
        "An open, legible humanist coding and terminal typeface with airy 522 x-height, tall "
        "768 ascenders, soft oval curves, diagonal humanist aperture cuts, double-story g, slashed "
        "zero default, and graceful 11-degree italics."
    ),
    advance=600,
    x_height=522.0,
    cap_height=740.0,
    ascender=768.0,
    descender=-235.0,
    side_bearing=60.0,
    wide_bearing=42.0,
    narrow_bearing=78.0,
    overshoot=13.0,
    super_k=0.54,
    italic_deg=11.0,
    sh_ratio=0.88,
    regular_sv=82.0,
    medium_sv=98.0,
    bold_sv=124.0,
    bowl_style="squircle",
    terminal_style="angled",
    dot_style="circle",
    zero_default="slashed",
    zero_alt="dotted",
    g_style="double",
    seven_style="curved",
    q_tail_style="external",
    m_apex_ratio=0.12,
    asterisk_points=5,
    brace_style="classic",
    slanted_leq=True,
    accent_color="FDBA74",
)

# ---------------------------------------------------------------------------
# 5 READABILITY, CODING & DYSLEXIA SCI-FI TERMINAL NERD FONT PROFILES
# ---------------------------------------------------------------------------

GRAVHELM = FontProfile(
    slug="gravhelm-mono",
    family_name="Gravhelm Mono",
    ps_prefix="GravhelmMono",
    vendor_id="GRVH",
    tagline="Gravity-weighted dyslexia anchor mono (1.48x bottom weight) with anti-mirroring b/d/p/q",
    genre="Sci-Fi / Dyslexia Gravity Anchor",
    description=(
        "A dyslexia-first coding and terminal monospace typeface engineered with 1.48x gravity-weighted "
        "baselines and lower bowl arcs to prevent letter flipping, full anti-mirroring asymmetry on "
        "b/d, p/q, n/u, and 6/9, wide open apertures, and oversized code punctuation."
    ),
    advance=630,
    x_height=535.0,
    cap_height=745.0,
    ascender=785.0,
    descender=-248.0,
    side_bearing=68.0,
    wide_bearing=48.0,
    narrow_bearing=88.0,
    overshoot=12.0,
    super_k=0.58,
    italic_deg=8.0,
    sh_ratio=0.90,
    regular_sv=82.0,
    medium_sv=97.0,
    bold_sv=122.0,
    bowl_style="squircle",
    terminal_style="flat",
    dot_style="round_soft",
    zero_default="slashed",
    zero_alt="dotted",
    g_style="single",
    seven_style="crossed",
    q_tail_style="external",
    m_apex_ratio=0.18,
    asterisk_points=6,
    brace_style="classic",
    slanted_leq=False,
    accent_color="67E8F9",
    bottom_weight=1.48,
    anti_mirror=True,
    single_story_a=False,
    wide_aperture=True,
    punct_scale=1.18,
    category="dyslexia-readability",
)

TACHYLUX = FontProfile(
    slug="tachylux-mono",
    family_name="Tachylux Mono",
    ps_prefix="TachyluxMono",
    vendor_id="TCLX",
    tagline="Hyperlegible asymmetric coding mono — maximum disambiguation for b/d, p/q, 1/l/I, 0/O, 6/9",
    genre="Sci-Fi / Hyperlegible Coding",
    description=(
        "A hyperlegible terminal and programming typeface modeled on low-vision and dyslexia "
        "disambiguation research: crisp asymmetric spurs on b/d/p/q/n/u, non-rotated 6/9, tall 788 "
        "ascenders and deep -250 descenders for distinct word shapes, and wide-open apertures."
    ),
    advance=620,
    x_height=525.0,
    cap_height=748.0,
    ascender=788.0,
    descender=-250.0,
    side_bearing=66.0,
    wide_bearing=46.0,
    narrow_bearing=86.0,
    overshoot=12.0,
    super_k=0.56,
    italic_deg=8.0,
    sh_ratio=0.89,
    regular_sv=83.0,
    medium_sv=99.0,
    bold_sv=124.0,
    bowl_style="squircle",
    terminal_style="angled",
    dot_style="circle",
    zero_default="dotted",
    zero_alt="slashed",
    g_style="single",
    seven_style="hooked",
    q_tail_style="external",
    m_apex_ratio=0.14,
    asterisk_points=5,
    brace_style="classic",
    slanted_leq=True,
    accent_color="A78BFA",
    bottom_weight=1.08,
    anti_mirror=True,
    single_story_a=False,
    wide_aperture=True,
    punct_scale=1.16,
    category="dyslexia-readability",
)

EXOSPAN = FontProfile(
    slug="exospan-mono",
    family_name="Exospan Mono",
    ps_prefix="ExospanMono",
    vendor_id="EXSP",
    tagline="Wide 660u low-crowding dyslexia mono with generous letter spacing & soft rounded terminals",
    genre="Sci-Fi / Anti-Crowding Wide",
    description=(
        "An airy, anti-crowding monospace typeface built on a spacious 660-unit cell with generous "
        "84-unit side bearings to reduce visual crowding and line-tracking fatigue, paired with "
        "soft rounded terminals, anti-mirroring letterforms, and bold code punctuation."
    ),
    advance=660,
    x_height=535.0,
    cap_height=740.0,
    ascender=780.0,
    descender=-245.0,
    side_bearing=84.0,
    wide_bearing=64.0,
    narrow_bearing=102.0,
    overshoot=13.0,
    super_k=0.55,
    italic_deg=9.0,
    sh_ratio=0.92,
    regular_sv=82.0,
    medium_sv=98.0,
    bold_sv=124.0,
    bowl_style="squircle",
    terminal_style="rounded",
    dot_style="round_soft",
    zero_default="slashed",
    zero_alt="dotted",
    g_style="single",
    seven_style="curved",
    q_tail_style="external",
    m_apex_ratio=0.16,
    asterisk_points=6,
    brace_style="rounded",
    slanted_leq=True,
    accent_color="5EEAD4",
    bottom_weight=1.10,
    anti_mirror=True,
    single_story_a=False,
    wide_aperture=True,
    punct_scale=1.18,
    category="dyslexia-readability",
)

NAVDECK = FontProfile(
    slug="navdeck-mono",
    family_name="Navdeck Mono",
    ps_prefix="NavdeckMono",
    vendor_id="NVDK",
    tagline="Avionics cockpit clarity mono (640u) — zero-error glance recognition & low-fatigue 7° italic",
    genre="Sci-Fi / Avionics Clarity",
    description=(
        "A high-clarity instrument-grade terminal typeface inspired by cockpit avionics typography: "
        "open humanist counters, subtle 1.18x baseline grounding, double-story g, hooked 7, "
        "center-barred zero, oversized punctuation, and calm 7-degree low-fatigue italics."
    ),
    advance=640,
    x_height=542.0,
    cap_height=745.0,
    ascender=782.0,
    descender=-245.0,
    side_bearing=72.0,
    wide_bearing=52.0,
    narrow_bearing=92.0,
    overshoot=12.0,
    super_k=0.59,
    italic_deg=7.0,
    sh_ratio=0.88,
    regular_sv=85.0,
    medium_sv=101.0,
    bold_sv=127.0,
    bowl_style="squircle",
    terminal_style="angled",
    dot_style="octagon",
    zero_default="barred",
    zero_alt="slashed",
    g_style="double",
    seven_style="hooked",
    q_tail_style="external",
    m_apex_ratio=0.20,
    asterisk_points=5,
    brace_style="classic",
    slanted_leq=False,
    accent_color="FDE047",
    bottom_weight=1.18,
    anti_mirror=True,
    single_story_a=False,
    wide_aperture=True,
    punct_scale=1.20,
    category="dyslexia-readability",
)

VELOFLUX = FontProfile(
    slug="veloflux-mono",
    family_name="Veloflux Mono",
    ps_prefix="VelofluxMono",
    vendor_id="VLFX",
    tagline="Warm single-story 'a' dyslexia coding mono with gentle baseline weight & pill caps",
    genre="Sci-Fi / Warm Single-Story Dyslexia",
    description=(
        "A friendly, high-readability coding and dyslexia monospace typeface featuring a true "
        "single-story open 'a' in upright Roman to eliminate a/o/e confusion, gentle 1.24x bottom "
        "gravity weighting, pill-rounded terminals, anti-mirroring b/d/p/q/6/9, and tall 782 ascenders."
    ),
    advance=620,
    x_height=532.0,
    cap_height=742.0,
    ascender=782.0,
    descender=-248.0,
    side_bearing=66.0,
    wide_bearing=46.0,
    narrow_bearing=86.0,
    overshoot=13.0,
    super_k=0.54,
    italic_deg=9.0,
    sh_ratio=0.92,
    regular_sv=82.0,
    medium_sv=98.0,
    bold_sv=123.0,
    bowl_style="squircle",
    terminal_style="rounded",
    dot_style="round_soft",
    zero_default="dotted",
    zero_alt="slashed",
    g_style="single",
    seven_style="curved",
    q_tail_style="external",
    m_apex_ratio=0.14,
    asterisk_points=6,
    brace_style="rounded",
    slanted_leq=True,
    accent_color="FDA4AF",
    bottom_weight=1.24,
    anti_mirror=True,
    single_story_a=True,
    wide_aperture=True,
    punct_scale=1.18,
    category="dyslexia-readability",
)

DYSLEXIA_PROFILES: dict[str, FontProfile] = {
    p.slug: p for p in (GRAVHELM, TACHYLUX, EXOSPAN, NAVDECK, VELOFLUX)
}

ALL_PROFILES: dict[str, FontProfile] = {
    p.slug: p
    for p in (
        DUSKLOOM, RUNEWAKE, VOIDFRAME, WARPWELL, PYRELITH, EMBERFEN,
        GRAVHELM, TACHYLUX, EXOSPAN, NAVDECK, VELOFLUX,
    )
}
