# Duskloom Mono

**Genre / Aesthetic:** Fantasy / Cozy-Arcane Pill-Rounded  
A lush, Retina-weighted soft-rounded coding typeface built on pure circular bowls, full semicircular pill stroke terminals on every open stem and bar, upright single-story a, and expressive 12-degree cursive italics.

## Specifications

- **Cell Grid:** `610 × 1200` on `1000` UPM (`lineGap = 0`, `USE_TYPO_METRICS`)
- **Vertical Metrics:** `x-height = 540`, `cap-height = 725`, `ascender = 760`, `descender = -232`
- **Retina / 4K / UHD Thickness Ladder (8 Styles):** `Regular` (400, `sv=94`), `Medium` (500, `sv=108`), `SemiBold` (600, `sv=124`), `Bold` (700, `sv=142`), plus true `12°` Italics for all 4 weights
- **Optical Contrast:** `sh / sv = 0.95` (`bottom_weight = 1.00×`)
- **Signature Geometry:** `round` bowls, `rounded` terminals, `round_soft` dots, `curved` 7, `single`-story `g`, `12°` true italics
- **Zero Style:** `dotted` zero default (`+zero` / `+ss01` switches to `slashed`)
- **Programming Ligatures (`calt`):** 35 monospace cell-preserving ligatures (`->`, `<-`, `=>`, `===`, `!==`, `<=`, `>=`, `|>`, `<|`, `:=`, `::`, `&&`, `||`, `**`, `!!`, `??`, `?.`, `//`, `/*`, `*/`, `<!--`, `...`, and more; `--` and `---` stay distinct dashes for CLI flags & diffs)
- **Nerd Fonts v3.5+ Compatible:** Full 11,200+ glyph Nerd Font coverage (Powerline, Powerline Extra, Devicons, Seti-UI, Font Awesome, Material Design Icons, Codicons, Octicons, Weather, Font Logos, IEC Power) in both:
  - `dist/nerd-font/ttf/` (`DuskloomMono Nerd Font`) — rich icons for Ghostty, Kitty, WezTerm, iTerm2, VS Code
  - `dist/nerd-font-mono/ttf/` (`DuskloomMono Nerd Font Mono`) — strict single-cell icons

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
font-family = DuskloomMono Nerd Font
font-size = 13
```

### VS Code (`settings.json`)
```json
{
  "editor.fontFamily": "'DuskloomMono Nerd Font', monospace",
  "editor.fontLigatures": true,
  "terminal.integrated.fontFamily": "'DuskloomMono Nerd Font'"
}
```
