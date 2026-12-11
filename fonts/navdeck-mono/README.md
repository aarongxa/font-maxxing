# Navdeck Mono

**Genre / Aesthetic:** Sci-Fi / Square-Screen Avionics HUD  
An unmistakable cockpit-instrument monospace applying flat-sided Eurostile/Microgramma square-screen geometry across every curved letter and digit (including S, s, 2, 3, 5, 6, 9), thick 102-unit Retina strokes, tall 585 x-height, barred zero, and calm 5-degree italics.

## Specifications

- **Cell Grid:** `660 × 1200` on `1000` UPM (`lineGap = 0`, `USE_TYPO_METRICS`)
- **Vertical Metrics:** `x-height = 585`, `cap-height = 748`, `ascender = 782`, `descender = -238`
- **Retina / 4K / UHD Thickness Ladder (8 Styles):** `Regular` (400, `sv=102`), `Medium` (500, `sv=118`), `SemiBold` (600, `sv=134`), `Bold` (700, `sv=152`), plus true `5°` Italics for all 4 weights
- **Optical Contrast:** `sh / sv = 0.91` (`bottom_weight = 1.18×`)
- **Signature Geometry:** `eurostile` bowls, `flat` terminals, `square` dots, `hooked` 7, `double`-story `g`, `5°` true italics
- **Zero Style:** `barred` zero default (`+zero` / `+ss01` switches to `slashed`)
- **Programming Ligatures (`calt`):** 35 monospace cell-preserving ligatures (`->`, `<-`, `=>`, `===`, `!==`, `<=`, `>=`, `|>`, `<|`, `:=`, `::`, `&&`, `||`, `**`, `!!`, `??`, `?.`, `//`, `/*`, `*/`, `<!--`, `...`, and more; `--` and `---` stay distinct dashes for CLI flags & diffs)
- **Nerd Fonts v3.5+ Compatible:** Full 11,200+ glyph Nerd Font coverage (Powerline, Powerline Extra, Devicons, Seti-UI, Font Awesome, Material Design Icons, Codicons, Octicons, Weather, Font Logos, IEC Power) in both:
  - `dist/nerd-font/ttf/` (`NavdeckMono Nerd Font`) — rich icons for Ghostty, Kitty, WezTerm, iTerm2, VS Code
  - `dist/nerd-font-mono/ttf/` (`NavdeckMono Nerd Font Mono`) — strict single-cell icons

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
font-family = NavdeckMono Nerd Font
font-size = 13
```

### VS Code (`settings.json`)
```json
{
  "editor.fontFamily": "'NavdeckMono Nerd Font', monospace",
  "editor.fontLigatures": true,
  "terminal.integrated.fontFamily": "'NavdeckMono Nerd Font'"
}
```
