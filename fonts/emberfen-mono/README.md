# Emberfen Mono

**Genre / Aesthetic:** Fantasy / Classic Airy Humanist  
A serene Renaissance-proportioned humanist coding typeface built on pure circular bowls (never boxy squircles), an airy 485 x-height paired with soaring 795 ascenders, classic splayed M/W legs, diagonal humanist aperture cuts, double-story g, and cursive 11-degree italics.

## Specifications

- **Cell Grid:** `610 × 1200` on `1000` UPM (`lineGap = 0`, `USE_TYPO_METRICS`)
- **Vertical Metrics:** `x-height = 485`, `cap-height = 755`, `ascender = 795`, `descender = -248`
- **Retina / 4K / UHD Thickness Ladder (8 Styles):** `Regular` (400, `sv=90`), `Medium` (500, `sv=104`), `SemiBold` (600, `sv=120`), `Bold` (700, `sv=138`), plus true `11°` Italics for all 4 weights
- **Optical Contrast:** `sh / sv = 0.84` (`bottom_weight = 1.00×`)
- **Signature Geometry:** `round` bowls, `angled` terminals, `circle` dots, `curved` 7, `double`-story `g`, `11°` true italics
- **Zero Style:** `slashed` zero default (`+zero` / `+ss01` switches to `dotted`)
- **Programming Ligatures (`calt`):** 35 monospace cell-preserving ligatures (`->`, `<-`, `=>`, `===`, `!==`, `<=`, `>=`, `|>`, `<|`, `:=`, `::`, `&&`, `||`, `**`, `!!`, `??`, `?.`, `//`, `/*`, `*/`, `<!--`, `...`, and more; `--` and `---` stay distinct dashes for CLI flags & diffs)
- **Nerd Fonts v3.5+ Compatible:** Full 11,200+ glyph Nerd Font coverage (Powerline, Powerline Extra, Devicons, Seti-UI, Font Awesome, Material Design Icons, Codicons, Octicons, Weather, Font Logos, IEC Power) in both:
  - `dist/nerd-font/ttf/` (`EmberfenMono Nerd Font`) — rich icons for Ghostty, Kitty, WezTerm, iTerm2, VS Code
  - `dist/nerd-font-mono/ttf/` (`EmberfenMono Nerd Font Mono`) — strict single-cell icons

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
font-family = EmberfenMono Nerd Font
font-size = 13
```

### VS Code (`settings.json`)
```json
{
  "editor.fontFamily": "'EmberfenMono Nerd Font', monospace",
  "editor.fontLigatures": true,
  "terminal.integrated.fontFamily": "'EmberfenMono Nerd Font'"
}
```
