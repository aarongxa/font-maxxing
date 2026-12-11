# Voidframe Mono

**Genre / Aesthetic:** Sci-Fi / Orbital Bridge Octagonal HUD  
A wide, heavy-presence sci-fi terminal typeface engineered with low-slung 692 cap height, hard 45-degree chamfered octagonal polygon geometry on every curved letter and digit, octagonal HUD dots, angular command braces, and tactical 10-degree italics.

## Specifications

- **Cell Grid:** `650 × 1200` on `1000` UPM (`lineGap = 0`, `USE_TYPO_METRICS`)
- **Vertical Metrics:** `x-height = 535`, `cap-height = 692`, `ascender = 735`, `descender = -222`
- **Retina / 4K / UHD Thickness Ladder (8 Styles):** `Regular` (400, `sv=96`), `Medium` (500, `sv=112`), `SemiBold` (600, `sv=128`), `Bold` (700, `sv=146`), plus true `10°` Italics for all 4 weights
- **Optical Contrast:** `sh / sv = 0.92` (`bottom_weight = 1.00×`)
- **Signature Geometry:** `octagonal` bowls, `chamfer` terminals, `octagon` dots, `hooked` 7, `single`-story `g`, `10°` true italics
- **Zero Style:** `slashed` zero default (`+zero` / `+ss01` switches to `dotted`)
- **Programming Ligatures (`calt`):** 35 monospace cell-preserving ligatures (`->`, `<-`, `=>`, `===`, `!==`, `<=`, `>=`, `|>`, `<|`, `:=`, `::`, `&&`, `||`, `**`, `!!`, `??`, `?.`, `//`, `/*`, `*/`, `<!--`, `...`, and more; `--` and `---` stay distinct dashes for CLI flags & diffs)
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
