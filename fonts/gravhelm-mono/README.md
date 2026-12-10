# Gravhelm Mono

**Genre / Aesthetic:** Sci-Fi / Dyslexia Gravity Anchor  
A dyslexia-first coding and terminal monospace typeface engineered with 1.48x gravity-weighted baselines and lower bowl arcs to prevent letter flipping, full anti-mirroring asymmetry on b/d, p/q, n/u, and 6/9, wide open apertures, and oversized code punctuation.

## Specifications

- **Cell Grid:** `630 × 1200` on `1000` UPM (`lineGap = 0`, `USE_TYPO_METRICS`)
- **Vertical Metrics:** `x-height = 535`, `cap-height = 745`, `ascender = 785`, `descender = -248`
- **Optical Contrast:** `sh / sv = 0.90` (`Regular sv = 82`, `Medium = 97`, `Bold = 122`)
- **Signature Geometry:** `squircle` bowls, `flat` terminals, `round_soft` dots, `crossed` 7, `single`-story `g`, `8°` true italics
- **Zero Style:** `slashed` zero default (`+zero` / `+ss01` switches to `dotted`)
- **Programming Ligatures (`calt`):** 37 monospace cell-preserving ligatures (`->`, `<-`, `=>`, `===`, `!==`, `<=`, `>=`, `|>`, `<|`, `:=`, `::`, `&&`, `||`, `**`, `!!`, `??`, `?.`, `//`, `/*`, `*/`, `<!--`, `...`, and more)
- **Nerd Fonts v3.5+ Compatible:** Full 11,200+ glyph Nerd Font coverage (Powerline, Powerline Extra, Devicons, Seti-UI, Font Awesome, Material Design Icons, Codicons, Octicons, Weather, Font Logos, IEC Power) in both:
  - `dist/nerd-font/ttf/` (`GravhelmMono Nerd Font`) — rich icons for Ghostty, Kitty, WezTerm, iTerm2, VS Code
  - `dist/nerd-font-mono/ttf/` (`GravhelmMono Nerd Font Mono`) — strict single-cell icons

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
font-family = GravhelmMono Nerd Font
font-size = 13
```

### VS Code (`settings.json`)
```json
{
  "editor.fontFamily": "'GravhelmMono Nerd Font', monospace",
  "editor.fontLigatures": true,
  "terminal.integrated.fontFamily": "'GravhelmMono Nerd Font'"
}
```
