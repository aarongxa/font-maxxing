# Veloflux Mono

**Genre / Aesthetic:** Sci-Fi / Handwritten Marker Casual  
A warm, genuinely handwritten casual dyslexia coding typeface inspired by Comic Mono and Shantell Sans: expressive bowed marker stems, softly tilted organic bowls, diagonally sloped Venetian crossbar on 'e', upright single-story 'a', curved K/k/R/V/W/v/w/y, and rounded marker caps.

## Specifications

- **Cell Grid:** `630 × 1200` on `1000` UPM (`lineGap = 0`, `USE_TYPO_METRICS`)
- **Vertical Metrics:** `x-height = 542`, `cap-height = 745`, `ascender = 788`, `descender = -252`
- **Retina / 4K / UHD Thickness Ladder (8 Styles):** `Regular` (400, `sv=94`), `Medium` (500, `sv=108`), `SemiBold` (600, `sv=124`), `Bold` (700, `sv=142`), plus true `11°` Italics for all 4 weights
- **Optical Contrast:** `sh / sv = 0.95` (`bottom_weight = 1.20×`)
- **Signature Geometry:** `round` bowls, `rounded` terminals, `round_soft` dots, `curved` 7, `single`-story `g`, `11°` true italics
- **Zero Style:** `dotted` zero default (`+zero` / `+ss01` switches to `slashed`)
- **Programming Ligatures (`calt`):** 35 monospace cell-preserving ligatures (`->`, `<-`, `=>`, `===`, `!==`, `<=`, `>=`, `|>`, `<|`, `:=`, `::`, `&&`, `||`, `**`, `!!`, `??`, `?.`, `//`, `/*`, `*/`, `<!--`, `...`, and more; `--` and `---` stay distinct dashes for CLI flags & diffs)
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
