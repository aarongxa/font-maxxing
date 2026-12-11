# Runewake Mono

**Genre / Aesthetic:** Fantasy / Arcane Slab-Serif Typewriter  
An unmistakable typewriter slab-serif coding typeface with crisp stems, prominent architectural slab serifs on every capital and lowercase stem, teardrop ball terminals on c/f/r/s/y, true double-story g, diamond dots, and center-barred zero.

## Specifications

- **Cell Grid:** `610 × 1200` on `1000` UPM (`lineGap = 0`, `USE_TYPO_METRICS`)
- **Vertical Metrics:** `x-height = 510`, `cap-height = 735`, `ascender = 770`, `descender = -236`
- **Retina / 4K / UHD Thickness Ladder (8 Styles):** `Regular` (400, `sv=80`), `Medium` (500, `sv=94`), `SemiBold` (600, `sv=110`), `Bold` (700, `sv=128`), plus true `8°` Italics for all 4 weights
- **Optical Contrast:** `sh / sv = 0.86` (`bottom_weight = 1.00×`)
- **Signature Geometry:** `slab` bowls, `slab` terminals, `diamond` dots, `hooked` 7, `double`-story `g`, `8°` true italics
- **Zero Style:** `barred` zero default (`+zero` / `+ss01` switches to `dotted`)
- **Programming Ligatures (`calt`):** 35 monospace cell-preserving ligatures (`->`, `<-`, `=>`, `===`, `!==`, `<=`, `>=`, `|>`, `<|`, `:=`, `::`, `&&`, `||`, `**`, `!!`, `??`, `?.`, `//`, `/*`, `*/`, `<!--`, `...`, and more; `--` and `---` stay distinct dashes for CLI flags & diffs)
- **Nerd Fonts v3.5+ Compatible:** Full 11,200+ glyph Nerd Font coverage (Powerline, Powerline Extra, Devicons, Seti-UI, Font Awesome, Material Design Icons, Codicons, Octicons, Weather, Font Logos, IEC Power) in both:
  - `dist/nerd-font/ttf/` (`RunewakeMono Nerd Font`) — rich icons for Ghostty, Kitty, WezTerm, iTerm2, VS Code
  - `dist/nerd-font-mono/ttf/` (`RunewakeMono Nerd Font Mono`) — strict single-cell icons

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
font-family = RunewakeMono Nerd Font
font-size = 13
```

### VS Code (`settings.json`)
```json
{
  "editor.fontFamily": "'RunewakeMono Nerd Font', monospace",
  "editor.fontLigatures": true,
  "terminal.integrated.fontFamily": "'RunewakeMono Nerd Font'"
}
```
