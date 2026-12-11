# Tachylux Mono

**Genre / Aesthetic:** Sci-Fi / High-Silhouette Hyperlegible  
A razor-sharp Retina/4K hyperlegible monospace engineered for maximum word-shape (bouma) contrast: low 492 x-height against soaring 808 ascenders and -255 descenders, bold exaggerated hooks on b/d/p/q/n/u/6/9/1/l/I, wide 55-degree sliced apertures, and 1.34x punctuation.

## Specifications

- **Cell Grid:** `615 × 1200` on `1000` UPM (`lineGap = 0`, `USE_TYPO_METRICS`)
- **Vertical Metrics:** `x-height = 492`, `cap-height = 762`, `ascender = 808`, `descender = -255`
- **Retina / 4K / UHD Thickness Ladder (8 Styles):** `Regular` (400, `sv=96`), `Medium` (500, `sv=110`), `SemiBold` (600, `sv=126`), `Bold` (700, `sv=144`), plus true `8°` Italics for all 4 weights
- **Optical Contrast:** `sh / sv = 0.88` (`bottom_weight = 1.08×`)
- **Signature Geometry:** `round` bowls, `angled` terminals, `diamond` dots, `hooked` 7, `single`-story `g`, `8°` true italics
- **Zero Style:** `dotted` zero default (`+zero` / `+ss01` switches to `slashed`)
- **Programming Ligatures (`calt`):** 35 monospace cell-preserving ligatures (`->`, `<-`, `=>`, `===`, `!==`, `<=`, `>=`, `|>`, `<|`, `:=`, `::`, `&&`, `||`, `**`, `!!`, `??`, `?.`, `//`, `/*`, `*/`, `<!--`, `...`, and more; `--` and `---` stay distinct dashes for CLI flags & diffs)
- **Nerd Fonts v3.5+ Compatible:** Full 11,200+ glyph Nerd Font coverage (Powerline, Powerline Extra, Devicons, Seti-UI, Font Awesome, Material Design Icons, Codicons, Octicons, Weather, Font Logos, IEC Power) in both:
  - `dist/nerd-font/ttf/` (`TachyluxMono Nerd Font`) — rich icons for Ghostty, Kitty, WezTerm, iTerm2, VS Code
  - `dist/nerd-font-mono/ttf/` (`TachyluxMono Nerd Font Mono`) — strict single-cell icons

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
font-family = TachyluxMono Nerd Font
font-size = 13
```

### VS Code (`settings.json`)
```json
{
  "editor.fontFamily": "'TachyluxMono Nerd Font', monospace",
  "editor.fontLigatures": true,
  "terminal.integrated.fontFamily": "'TachyluxMono Nerd Font'"
}
```
