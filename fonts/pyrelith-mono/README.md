# Pyrelith Mono

**Genre / Aesthetic:** Science-Fantasy / High-Contrast Didone Editorial  
A striking high-contrast editorial coding typeface pairing bold 106-unit vertical stems against razor-crisp 0.48-ratio horizontals, sharp triangular wedge spurs, optical inktrap vertex cutouts, faceted lozenge dots, and European crossed 7.

## Specifications

- **Cell Grid:** `620 × 1200` on `1000` UPM (`lineGap = 0`, `USE_TYPO_METRICS`)
- **Vertical Metrics:** `x-height = 525`, `cap-height = 755`, `ascender = 782`, `descender = -234`
- **Retina / 4K / UHD Thickness Ladder (8 Styles):** `Regular` (400, `sv=106`), `Medium` (500, `sv=120`), `SemiBold` (600, `sv=134`), `Bold` (700, `sv=150`), plus true `10°` Italics for all 4 weights
- **Optical Contrast:** `sh / sv = 0.48` (`bottom_weight = 1.00×`)
- **Signature Geometry:** `chiseled` bowls, `chisel` terminals, `lozenge` dots, `crossed` 7, `single`-story `g`, `10°` true italics
- **Zero Style:** `slashed` zero default (`+zero` / `+ss01` switches to `dotted`)
- **Programming Ligatures (`calt`):** 35 monospace cell-preserving ligatures (`->`, `<-`, `=>`, `===`, `!==`, `<=`, `>=`, `|>`, `<|`, `:=`, `::`, `&&`, `||`, `**`, `!!`, `??`, `?.`, `//`, `/*`, `*/`, `<!--`, `...`, and more; `--` and `---` stay distinct dashes for CLI flags & diffs)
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
