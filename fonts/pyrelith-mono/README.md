# Pyrelith Mono

**Genre / Aesthetic:** Science-Fantasy / Obsidian Editorial  
A high-contrast editorial terminal typeface pairing bold vertical stems with crisp modulated horizontals (0.73 contrast), optical inktrap vertex notches, faceted lozenge dots, European crossed 7, and hairline-slashed zero in a relaxed 620-unit grid.

## Specifications

- **Cell Grid:** `620 × 1200` on `1000` UPM (`lineGap = 0`, `USE_TYPO_METRICS`)
- **Vertical Metrics:** `x-height = 530`, `cap-height = 745`, `ascender = 768`, `descender = -230`
- **Optical Contrast:** `sh / sv = 0.73` (`Regular sv = 92`, `Medium = 108`, `Bold = 134`)
- **Signature Geometry:** `chiseled` bowls, `chisel` terminals, `lozenge` dots, `crossed` 7, `single`-story `g`, `10°` true italics
- **Zero Style:** `slashed` zero default (`+zero` / `+ss01` switches to `dotted`)
- **Programming Ligatures (`calt`):** 37 monospace cell-preserving ligatures (`->`, `<-`, `=>`, `===`, `!==`, `<=`, `>=`, `|>`, `<|`, `:=`, `::`, `&&`, `||`, `**`, `!!`, `??`, `?.`, `//`, `/*`, `*/`, `<!--`, `...`, and more)
- **Nerd Fonts v3.5+ Compatible:** Full 11,200+ glyph Nerd Font coverage (Powerline, Powerline Extra, Devicons, Seti-UI, Font Awesome, Material Design Icons, Codicons, Octicons, Weather, Font Logos, IEC Power) in both:
  - `dist/nerd-font/ttf/` (`PyrelithMono Nerd Font`) — rich icons for Ghostty, Kitty, WezTerm, iTerm2, VS Code
  - `dist/nerd-font-mono/ttf/` (`PyrelithMono Nerd Font Mono`) — strict single-cell icons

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
font-family = PyrelithMono Nerd Font
font-size = 13
```

### VS Code (`settings.json`)
```json
{
  "editor.fontFamily": "'PyrelithMono Nerd Font', monospace",
  "editor.fontLigatures": true,
  "terminal.integrated.fontFamily": "'PyrelithMono Nerd Font'"
}
```
