# Veloflux Mono

**Genre / Aesthetic:** Sci-Fi / Warm Single-Story Dyslexia  
A friendly, high-readability coding and dyslexia monospace typeface featuring a true single-story open 'a' in upright Roman to eliminate a/o/e confusion, gentle 1.24x bottom gravity weighting, pill-rounded terminals, anti-mirroring b/d/p/q/6/9, and tall 782 ascenders.

## Specifications

- **Cell Grid:** `620 × 1200` on `1000` UPM (`lineGap = 0`, `USE_TYPO_METRICS`)
- **Vertical Metrics:** `x-height = 532`, `cap-height = 742`, `ascender = 782`, `descender = -248`
- **Optical Contrast:** `sh / sv = 0.92` (`Regular sv = 82`, `Medium = 98`, `Bold = 123`)
- **Signature Geometry:** `squircle` bowls, `rounded` terminals, `round_soft` dots, `curved` 7, `single`-story `g`, `9°` true italics
- **Zero Style:** `dotted` zero default (`+zero` / `+ss01` switches to `slashed`)
- **Programming Ligatures (`calt`):** 37 monospace cell-preserving ligatures (`->`, `<-`, `=>`, `===`, `!==`, `<=`, `>=`, `|>`, `<|`, `:=`, `::`, `&&`, `||`, `**`, `!!`, `??`, `?.`, `//`, `/*`, `*/`, `<!--`, `...`, and more)
- **Nerd Fonts v3.5+ Compatible:** Full 11,200+ glyph Nerd Font coverage (Powerline, Powerline Extra, Devicons, Seti-UI, Font Awesome, Material Design Icons, Codicons, Octicons, Weather, Font Logos, IEC Power) in both:
  - `dist/nerd-font/ttf/` (`VelofluxMono Nerd Font`) — rich icons for Ghostty, Kitty, WezTerm, iTerm2, VS Code
  - `dist/nerd-font-mono/ttf/` (`VelofluxMono Nerd Font Mono`) — strict single-cell icons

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
font-family = VelofluxMono Nerd Font
font-size = 13
```

### VS Code (`settings.json`)
```json
{
  "editor.fontFamily": "'VelofluxMono Nerd Font', monospace",
  "editor.fontLigatures": true,
  "terminal.integrated.fontFamily": "'VelofluxMono Nerd Font'"
}
```
