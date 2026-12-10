# Warpwell Mono

**Genre / Aesthetic:** Sci-Fi / Deep-Space Condensed  
An ultra-dense 500-unit condensed terminal and tmux-grid typeface delivering 20% more columns per pane, with tall 565 x-height, vertical stadium bowls, pill dots, dotted zero, and brisk 11-degree starfighter telemetry italics.

## Specifications

- **Cell Grid:** `500 × 1200` on `1000` UPM (`lineGap = 0`, `USE_TYPO_METRICS`)
- **Vertical Metrics:** `x-height = 565`, `cap-height = 755`, `ascender = 775`, `descender = -225`
- **Optical Contrast:** `sh / sv = 0.89` (`Regular sv = 72`, `Medium = 86`, `Bold = 108`)
- **Signature Geometry:** `squircle` bowls, `flat` terminals, `pill` dots, `straight` 7, `single`-story `g`, `11°` true italics
- **Zero Style:** `dotted` zero default (`+zero` / `+ss01` switches to `slashed`)
- **Programming Ligatures (`calt`):** 37 monospace cell-preserving ligatures (`->`, `<-`, `=>`, `===`, `!==`, `<=`, `>=`, `|>`, `<|`, `:=`, `::`, `&&`, `||`, `**`, `!!`, `??`, `?.`, `//`, `/*`, `*/`, `<!--`, `...`, and more)
- **Nerd Fonts v3.5+ Compatible:** Full 11,200+ glyph Nerd Font coverage (Powerline, Powerline Extra, Devicons, Seti-UI, Font Awesome, Material Design Icons, Codicons, Octicons, Weather, Font Logos, IEC Power) in both:
  - `dist/nerd-font/ttf/` (`WarpwellMono Nerd Font`) — rich icons for Ghostty, Kitty, WezTerm, iTerm2, VS Code
  - `dist/nerd-font-mono/ttf/` (`WarpwellMono Nerd Font Mono`) — strict single-cell icons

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
font-family = WarpwellMono Nerd Font
font-size = 13
```

### VS Code (`settings.json`)
```json
{
  "editor.fontFamily": "'WarpwellMono Nerd Font', monospace",
  "editor.fontLigatures": true,
  "terminal.integrated.fontFamily": "'WarpwellMono Nerd Font'"
}
```
