# Voidframe Mono

**Genre / Aesthetic:** Sci-Fi / Orbital Bridge HUD  
A wide, precision-machined sci-fi terminal typeface built on 45-degree chamfered octagonal geometry, hexagonal-cut dots, angular command braces, slashed zero, and crisp 10-degree tactical italics across a spacious 640-unit cell.

## Specifications

- **Cell Grid:** `640 × 1200` on `1000` UPM (`lineGap = 0`, `USE_TYPO_METRICS`)
- **Vertical Metrics:** `x-height = 560`, `cap-height = 735`, `ascender = 755`, `descender = -225`
- **Optical Contrast:** `sh / sv = 0.90` (`Regular sv = 86`, `Medium = 103`, `Bold = 130`)
- **Signature Geometry:** `octagonal` bowls, `chamfer` terminals, `octagon` dots, `hooked` 7, `single`-story `g`, `10°` true italics
- **Zero Style:** `slashed` zero default (`+zero` / `+ss01` switches to `dotted`)
- **Programming Ligatures (`calt`):** 37 monospace cell-preserving ligatures (`->`, `<-`, `=>`, `===`, `!==`, `<=`, `>=`, `|>`, `<|`, `:=`, `::`, `&&`, `||`, `**`, `!!`, `??`, `?.`, `//`, `/*`, `*/`, `<!--`, `...`, and more)
- **Nerd Fonts v3.5+ Compatible:** Full 11,200+ glyph Nerd Font coverage (Powerline, Powerline Extra, Devicons, Seti-UI, Font Awesome, Material Design Icons, Codicons, Octicons, Weather, Font Logos, IEC Power) in both:
  - `dist/nerd-font/ttf/` (`VoidframeMono Nerd Font`) — rich icons for Ghostty, Kitty, WezTerm, iTerm2, VS Code
  - `dist/nerd-font-mono/ttf/` (`VoidframeMono Nerd Font Mono`) — strict single-cell icons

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
font-family = VoidframeMono Nerd Font
font-size = 13
```

### VS Code (`settings.json`)
```json
{
  "editor.fontFamily": "'VoidframeMono Nerd Font', monospace",
  "editor.fontLigatures": true,
  "terminal.integrated.fontFamily": "'VoidframeMono Nerd Font'"
}
```
