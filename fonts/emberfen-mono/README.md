# Emberfen Mono

**Genre / Aesthetic:** Fantasy / Humanist Lantern  
An open, legible humanist coding and terminal typeface with airy 522 x-height, tall 768 ascenders, soft oval curves, diagonal humanist aperture cuts, double-story g, slashed zero default, and graceful 11-degree italics.

## Specifications

- **Cell Grid:** `600 × 1200` on `1000` UPM (`lineGap = 0`, `USE_TYPO_METRICS`)
- **Vertical Metrics:** `x-height = 522`, `cap-height = 740`, `ascender = 768`, `descender = -235`
- **Optical Contrast:** `sh / sv = 0.88` (`Regular sv = 82`, `Medium = 98`, `Bold = 124`)
- **Signature Geometry:** `squircle` bowls, `angled` terminals, `circle` dots, `curved` 7, `double`-story `g`, `11°` true italics
- **Zero Style:** `slashed` zero default (`+zero` / `+ss01` switches to `dotted`)
- **Programming Ligatures (`calt`):** 37 monospace cell-preserving ligatures (`->`, `<-`, `=>`, `===`, `!==`, `<=`, `>=`, `|>`, `<|`, `:=`, `::`, `&&`, `||`, `**`, `!!`, `??`, `?.`, `//`, `/*`, `*/`, `<!--`, `...`, and more)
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
