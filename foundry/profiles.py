"""Design profiles and Retina/4K/UHD typographic metrics for 11 distinct Sci-Fi, Fantasy & Dyslexia fonts.

Every family ships 8 styles (Regular 400, Medium 500, SemiBold 600, Bold 700 x Roman/Italic)
for crisp optional thickness tuning on Retina, 4K, and UHD displays.
"""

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

    # Optical geometry & 4-step Retina/4K thickness ladder
    overshoot: float
    super_k: float
    italic_deg: float
    sh_ratio: float          # sh / sv contrast (0.46 dramatic Didone .. 0.96 monolinear)
    regular_sv: float        # Regular (400) vertical stem width
    medium_sv: float         # Medium (500) vertical stem width
    semibold_sv: float       # SemiBold (600) — Retina/4K/UHD dark-mode sweet spot
    bold_sv: float           # Bold (700) vertical stem width

    # Deep structural construction axes (each creates an unmistakable silhouette)
    bowl_style: str          # "round" | "eurostile" | "octagonal" | "squircle" | "slab" | "chiseled"
    terminal_style: str      # "rounded" | "slab" | "chamfer" | "angled" | "flat" | "chisel"
    dot_style: str           # "round_soft" | "diamond" | "octagon" | "pill" | "lozenge" | "circle" | "square"
    zero_default: str        # "dotted" | "barred" | "slashed"
    zero_alt: str            # "slashed" | "dotted"
    g_style: str             # "single" | "double"
    seven_style: str         # "curved" | "hooked" | "crossed" | "straight"
    q_tail_style: str        # "external" | "slash" | "chamfer"
    m_apex_ratio: float      # height of M inner V apex relative to cap_height
    asterisk_points: int     # 5 or 6
    brace_style: str         # "rounded" | "classic" | "chamfer" | "sharp"
    slanted_leq: bool
    accent_color: str

    # Specialized typographic architecture switches
    bottom_weight: float = 1.0     # >1.0 heavy-bottom teardrop gravity (1.95x in Gravhelm!)
    top_taper: float = 1.0         # <1.0 tapers upper stems/arcs lighter (0.76 in Gravhelm!)
    anti_mirror: bool = False      # Exaggerated asymmetric b/d, p/q, n/u, non-rotated 6/9
    single_story_a: bool = False   # True single-story 'a' in upright Roman
    wide_aperture: bool = False    # Wide open apertures on C, G, S, c, e, s
    punct_scale: float = 1.0       # Oversized clear punctuation
    ball_terminals: bool = False   # Typewriter teardrop ball terminals (Runewake)
    wedge_spurs: bool = False      # Sharp triangular chiseled wedge spurs (Pyrelith)
    organic_curve: bool = False    # Gently hand-curved casual stems (Veloflux)
    splayed_mw: bool = False       # Classic humanist splayed M/W legs (Emberfen)
    cursive_italic: bool = False   # Expressive calligraphic italic tails (Duskloom, Emberfen)
    slab_scale: float = 1.0        # Slab serif prominence multiplier (1.45x in Runewake)
    soft_slabs: bool = False       # Pill-rounded gentle tracking slabs (Exospan)
    casual_tilt: float = 0.0       # Hand-drawn organic bowl/crossbar tilt deg (Veloflux)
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
    def is_round_bowl(self) -> bool:
        return self.bowl_style == "round"

    @property
    def is_eurostile(self) -> bool:
        return self.bowl_style == "eurostile"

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
    """Derive 8 optically calibrated Retina/4K/UHD styles (400/500/600/700 x Roman/Italic)."""
    r = profile.sh_ratio
    box_scale = min(1.05, max(0.76, profile.advance / 600.0))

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
        sd = round(sv * (0.93 + (r - 0.85) * 0.22), 1)
        thin = round(max(sh * 0.88, 34.0), 1)
        hair = round(max(sh * 0.74, 28.0), 1)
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
        make("Regular",        "Regular",         "Regular",     400, False, False, profile.regular_sv,  68.0, 128.0),
        make("Medium",         "Medium",          "Regular",     500, False, False, profile.medium_sv,   76.0, 140.0),
        make("SemiBold",       "SemiBold",        "Regular",     600, False, False, profile.semibold_sv, 84.0, 152.0),
        make("Bold",           "Bold",            "Bold",        700, True,  False, profile.bold_sv,     92.0, 164.0),
        make("Italic",         "Italic",          "Italic",      400, False, True,  profile.regular_sv,  68.0, 128.0),
        make("MediumItalic",   "Medium Italic",   "Italic",      500, False, True,  profile.medium_sv,   76.0, 140.0),
        make("SemiBoldItalic", "SemiBold Italic", "Italic",      600, False, True,  profile.semibold_sv, 84.0, 152.0),
        make("BoldItalic",     "Bold Italic",     "Bold Italic", 700, True,  True,  profile.bold_sv,     92.0, 164.0),
    ]


# ---------------------------------------------------------------------------
# 6 UNIQUE SCI-FI & FANTASY TERMINAL NERD FONT PROFILES (DISTINCT ARCHITECTURES)
# ---------------------------------------------------------------------------

DUSKLOOM = FontProfile(
    slug="duskloom-mono",
    family_name="Duskloom Mono",
    ps_prefix="DuskloomMono",
    vendor_id="DSKL",
    tagline="Chunky full-pill rounded circular mono with single-story 'a' & expressive 12° cursive italics",
    genre="Fantasy / Cozy-Arcane Pill-Rounded",
    description=(
        "A lush, Retina-weighted soft-rounded coding typeface built on pure circular bowls, "
        "full semicircular pill stroke terminals on every open stem and bar, upright single-story a, "
        "and expressive 12-degree cursive italics."
    ),
    advance=610,
    x_height=540.0,
    cap_height=725.0,
    ascender=760.0,
    descender=-232.0,
    side_bearing=56.0,
    wide_bearing=38.0,
    narrow_bearing=76.0,
    overshoot=15.0,
    super_k=0.5523,
    italic_deg=12.0,
    sh_ratio=0.95,
    regular_sv=94.0,
    medium_sv=108.0,
    semibold_sv=124.0,
    bold_sv=142.0,
    bowl_style="round",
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
    single_story_a=True,
    cursive_italic=True,
)

RUNEWAKE = FontProfile(
    slug="runewake-mono",
    family_name="Runewake Mono",
    ps_prefix="RunewakeMono",
    vendor_id="RNWK",
    tagline="True typewriter slab-serif coding mono with bold slabs, teardrop ball terminals & barred zero",
    genre="Fantasy / Arcane Slab-Serif Typewriter",
    description=(
        "An unmistakable typewriter slab-serif coding typeface with crisp stems, prominent "
        "architectural slab serifs on every capital and lowercase stem, teardrop ball terminals on "
        "c/f/r/s/y, true double-story g, diamond dots, and center-barred zero."
    ),
    advance=610,
    x_height=510.0,
    cap_height=735.0,
    ascender=770.0,
    descender=-236.0,
    side_bearing=58.0,
    wide_bearing=40.0,
    narrow_bearing=76.0,
    overshoot=11.0,
    super_k=0.58,
    italic_deg=8.0,
    sh_ratio=0.86,
    regular_sv=80.0,
    medium_sv=94.0,
    semibold_sv=110.0,
    bold_sv=128.0,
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
    ball_terminals=True,
    slab_scale=1.45,
)

VOIDFRAME = FontProfile(
    slug="voidframe-mono",
    family_name="Voidframe Mono",
    ps_prefix="VoidframeMono",
    vendor_id="VDFR",
    tagline="Low-slung wide 650u mechanical 45°-octagonal cyberpunk HUD monospace",
    genre="Sci-Fi / Orbital Bridge Octagonal HUD",
    description=(
        "A wide, heavy-presence sci-fi terminal typeface engineered with low-slung 692 cap height, "
        "hard 45-degree chamfered octagonal polygon geometry on every curved letter and digit, "
        "octagonal HUD dots, angular command braces, and tactical 10-degree italics."
    ),
    advance=650,
    x_height=535.0,
    cap_height=692.0,
    ascender=735.0,
    descender=-222.0,
    side_bearing=58.0,
    wide_bearing=40.0,
    narrow_bearing=80.0,
    overshoot=6.0,
    super_k=0.72,
    italic_deg=10.0,
    sh_ratio=0.92,
    regular_sv=96.0,
    medium_sv=112.0,
    semibold_sv=128.0,
    bold_sv=146.0,
    bowl_style="octagonal",
    terminal_style="chamfer",
    dot_style="octagon",
    zero_default="slashed",
    zero_alt="dotted",
    g_style="single",
    seven_style="hooked",
    q_tail_style="chamfer",
    m_apex_ratio=0.24,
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
    tagline="Dramatically tall & ultra-condensed 470u deep-space telemetry mono (+28% more columns)",
    genre="Sci-Fi / Tall Ultra-Condensed Telemetry",
    description=(
        "An ultra-compact 470-unit condensed terminal and tmux-grid typeface packing 28% more "
        "columns per pane, distinguished by soaring 795 caps, tall 595 x-height, crisp Retina-tuned "
        "vertical stems, pill dots, and brisk 11-degree telemetry italics."
    ),
    advance=470,
    x_height=595.0,
    cap_height=795.0,
    ascender=815.0,
    descender=-222.0,
    side_bearing=38.0,
    wide_bearing=24.0,
    narrow_bearing=54.0,
    overshoot=11.0,
    super_k=0.62,
    italic_deg=11.0,
    sh_ratio=0.90,
    regular_sv=76.0,
    medium_sv=88.0,
    semibold_sv=102.0,
    bold_sv=118.0,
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
    tagline="Dramatic high-contrast Didone / wedge-chisel editorial mono (0.48 contrast) with inktraps",
    genre="Science-Fantasy / High-Contrast Didone Editorial",
    description=(
        "A striking high-contrast editorial coding typeface pairing bold 106-unit vertical stems "
        "against razor-crisp 0.48-ratio horizontals, sharp triangular wedge spurs, optical inktrap "
        "vertex cutouts, faceted lozenge dots, and European crossed 7."
    ),
    advance=620,
    x_height=525.0,
    cap_height=755.0,
    ascender=782.0,
    descender=-234.0,
    side_bearing=58.0,
    wide_bearing=40.0,
    narrow_bearing=78.0,
    overshoot=13.0,
    super_k=0.56,
    italic_deg=10.0,
    sh_ratio=0.48,
    regular_sv=106.0,
    medium_sv=120.0,
    semibold_sv=134.0,
    bold_sv=150.0,
    bowl_style="chiseled",
    terminal_style="chisel",
    dot_style="lozenge",
    zero_default="slashed",
    zero_alt="dotted",
    g_style="single",
    seven_style="crossed",
    q_tail_style="external",
    m_apex_ratio=0.28,
    asterisk_points=5,
    brace_style="sharp",
    slanted_leq=False,
    accent_color="FB7185",
    wedge_spurs=True,
)

EMBERFEN = FontProfile(
    slug="emberfen-mono",
    family_name="Emberfen Mono",
    ps_prefix="EmberfenMono",
    vendor_id="EMBF",
    tagline="Classic airy circular-bowl humanist mono with low 485 x-height, soaring 795 ascenders & splayed M/W",
    genre="Fantasy / Classic Airy Humanist",
    description=(
        "A serene Renaissance-proportioned humanist coding typeface built on pure circular bowls "
        "(never boxy squircles), an airy 485 x-height paired with soaring 795 ascenders, classic "
        "splayed M/W legs, diagonal humanist aperture cuts, double-story g, and cursive 11-degree italics."
    ),
    advance=610,
    x_height=485.0,
    cap_height=755.0,
    ascender=795.0,
    descender=-248.0,
    side_bearing=58.0,
    wide_bearing=38.0,
    narrow_bearing=78.0,
    overshoot=15.0,
    super_k=0.5523,
    italic_deg=11.0,
    sh_ratio=0.84,
    regular_sv=90.0,
    medium_sv=104.0,
    semibold_sv=120.0,
    bold_sv=138.0,
    bowl_style="round",
    terminal_style="angled",
    dot_style="circle",
    zero_default="slashed",
    zero_alt="dotted",
    g_style="double",
    seven_style="curved",
    q_tail_style="external",
    m_apex_ratio=0.10,
    asterisk_points=5,
    brace_style="classic",
    slanted_leq=True,
    accent_color="FDBA74",
    splayed_mw=True,
    cursive_italic=True,
)

# ---------------------------------------------------------------------------
# 5 READABILITY, CODING & DYSLEXIA SCI-FI NERD FONT PROFILES (DISTINCT ERGONOMICS)
# ---------------------------------------------------------------------------

GRAVHELM = FontProfile(
    slug="gravhelm-mono",
    family_name="Gravhelm Mono",
    ps_prefix="GravhelmMono",
    vendor_id="GRVH",
    tagline="True 2.25x pear-shaped heavy-bottom teardrop gravity dyslexia mono with flared baseline anchors",
    genre="Sci-Fi / Heavy-Bottom Teardrop Gravity",
    description=(
        "A dyslexia-first Retina coding typeface engineered with dramatic 2.25x pear-shaped "
        "heavy-bottom bowls and 1.55x flared teardrop stems tapering up to light 0.68x crowns, "
        "visually anchoring every letter to the baseline while breaking b/d, p/q, n/u, and 6/9 symmetry."
    ),
    advance=650,
    x_height=540.0,
    cap_height=752.0,
    ascender=792.0,
    descender=-252.0,
    side_bearing=62.0,
    wide_bearing=42.0,
    narrow_bearing=82.0,
    overshoot=14.0,
    super_k=0.56,
    italic_deg=8.0,
    sh_ratio=0.88,
    regular_sv=88.0,
    medium_sv=102.0,
    semibold_sv=116.0,
    bold_sv=132.0,
    bowl_style="gravity",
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
    bottom_weight=2.25,
    top_taper=0.68,
    anti_mirror=True,
    wide_aperture=True,
    punct_scale=1.30,
    category="dyslexia-readability",
)

TACHYLUX = FontProfile(
    slug="tachylux-mono",
    family_name="Tachylux Mono",
    ps_prefix="TachyluxMono",
    vendor_id="TCLX",
    tagline="Hyperlegible high-silhouette coding mono — low 492 x-height, soaring 808 ascenders & 55° open cuts",
    genre="Sci-Fi / High-Silhouette Hyperlegible",
    description=(
        "A razor-sharp Retina/4K hyperlegible monospace engineered for maximum word-shape "
        "(bouma) contrast: low 492 x-height against soaring 808 ascenders and -255 descenders, "
        "bold exaggerated hooks on b/d/p/q/n/u/6/9/1/l/I, wide 55-degree sliced apertures, and 1.34x punctuation."
    ),
    advance=615,
    x_height=492.0,
    cap_height=762.0,
    ascender=808.0,
    descender=-255.0,
    side_bearing=58.0,
    wide_bearing=38.0,
    narrow_bearing=78.0,
    overshoot=13.0,
    super_k=0.5523,
    italic_deg=8.0,
    sh_ratio=0.88,
    regular_sv=96.0,
    medium_sv=110.0,
    semibold_sv=126.0,
    bold_sv=144.0,
    bowl_style="round",
    terminal_style="angled",
    dot_style="diamond",
    zero_default="dotted",
    zero_alt="slashed",
    g_style="single",
    seven_style="hooked",
    q_tail_style="external",
    m_apex_ratio=0.12,
    asterisk_points=5,
    brace_style="sharp",
    slanted_leq=True,
    accent_color="A78BFA",
    bottom_weight=1.08,
    anti_mirror=True,
    wide_aperture=True,
    punct_scale=1.34,
    category="dyslexia-readability",
)

EXOSPAN = FontProfile(
    slug="exospan-mono",
    family_name="Exospan Mono",
    ps_prefix="ExospanMono",
    vendor_id="EXSP",
    tagline="Ultra-wide 720u anti-crowding mono with soft pill-rounded eye-tracking slabs (114u side bearings)",
    genre="Sci-Fi / Wide Soft-Slab Anti-Crowding",
    description=(
        "An ultra-spacious 720-unit anti-crowding monospace with 114-unit side bearings and "
        "gentle pill-rounded tracking slabs that guide the eye horizontally across wide lines "
        "while eliminating visual crowding and harsh glare on 4K/UHD monitors."
    ),
    advance=720,
    x_height=532.0,
    cap_height=740.0,
    ascender=784.0,
    descender=-246.0,
    side_bearing=114.0,
    wide_bearing=90.0,
    narrow_bearing=132.0,
    overshoot=14.0,
    super_k=0.5523,
    italic_deg=9.0,
    sh_ratio=0.92,
    regular_sv=90.0,
    medium_sv=104.0,
    semibold_sv=120.0,
    bold_sv=138.0,
    bowl_style="round",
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
    bottom_weight=1.08,
    anti_mirror=True,
    wide_aperture=True,
    punct_scale=1.24,
    soft_slabs=True,
    slab_scale=1.12,
    category="dyslexia-readability",
)

NAVDECK = FontProfile(
    slug="navdeck-mono",
    family_name="Navdeck Mono",
    ps_prefix="NavdeckMono",
    vendor_id="NVDK",
    tagline="Full Eurostile/B612 square-screen avionics HUD mono (660u, boxy k=0.80 across ALL letters & digits)",
    genre="Sci-Fi / Square-Screen Avionics HUD",
    description=(
        "An unmistakable cockpit-instrument monospace applying flat-sided Eurostile/Microgramma "
        "square-screen geometry across every curved letter and digit (including S, s, 2, 3, 5, 6, 9), "
        "thick 102-unit Retina strokes, tall 585 x-height, barred zero, and calm 5-degree italics."
    ),
    advance=660,
    x_height=585.0,
    cap_height=748.0,
    ascender=782.0,
    descender=-238.0,
    side_bearing=62.0,
    wide_bearing=44.0,
    narrow_bearing=82.0,
    overshoot=6.0,
    super_k=0.80,
    italic_deg=5.0,
    sh_ratio=0.91,
    regular_sv=102.0,
    medium_sv=118.0,
    semibold_sv=134.0,
    bold_sv=152.0,
    bowl_style="eurostile",
    terminal_style="flat",
    dot_style="square",
    zero_default="barred",
    zero_alt="slashed",
    g_style="double",
    seven_style="hooked",
    q_tail_style="external",
    m_apex_ratio=0.22,
    asterisk_points=5,
    brace_style="sharp",
    slanted_leq=False,
    accent_color="FDE047",
    bottom_weight=1.18,
    anti_mirror=True,
    wide_aperture=True,
    punct_scale=1.28,
    category="dyslexia-readability",
)

VELOFLUX = FontProfile(
    slug="veloflux-mono",
    family_name="Veloflux Mono",
    ps_prefix="VelofluxMono",
    vendor_id="VLFX",
    tagline="True friendly handwritten marker-pen dyslexia mono — expressive curved stems, tilted 'e' & single-story 'a'",
    genre="Sci-Fi / Handwritten Marker Casual",
    description=(
        "A warm, genuinely handwritten casual dyslexia coding typeface inspired by Comic Mono and "
        "Shantell Sans: expressive bowed marker stems, softly tilted organic bowls, diagonally sloped "
        "Venetian crossbar on 'e', upright single-story 'a', curved K/k/R/V/W/v/w/y, and rounded marker caps."
    ),
    advance=630,
    x_height=542.0,
    cap_height=745.0,
    ascender=788.0,
    descender=-252.0,
    side_bearing=60.0,
    wide_bearing=40.0,
    narrow_bearing=80.0,
    overshoot=16.0,
    super_k=0.5523,
    italic_deg=11.0,
    sh_ratio=0.95,
    regular_sv=94.0,
    medium_sv=108.0,
    semibold_sv=124.0,
    bold_sv=142.0,
    bowl_style="round",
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
    bottom_weight=1.20,
    anti_mirror=True,
    single_story_a=True,
    wide_aperture=True,
    punct_scale=1.28,
    organic_curve=True,
    cursive_italic=True,
    casual_tilt=4.5,
    category="dyslexia-readability",
)

DYSLEXIA_PROFILES: dict[str, FontProfile] = {
    p.slug: p for p in (GRAVHELM, TACHYLUX, EXOSPAN, NAVDECK, VELOFLUX)
}

SCIFI_SIX_PROFILES: dict[str, FontProfile] = {
    p.slug: p for p in (DUSKLOOM, RUNEWAKE, VOIDFRAME, WARPWELL, PYRELITH, EMBERFEN)
}

ALL_PROFILES: dict[str, FontProfile] = {
    p.slug: p
    for p in (
        DUSKLOOM, RUNEWAKE, VOIDFRAME, WARPWELL, PYRELITH, EMBERFEN,
        GRAVHELM, TACHYLUX, EXOSPAN, NAVDECK, VELOFLUX,
    )
}
