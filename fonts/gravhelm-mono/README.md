# Gravhelm Mono

**Genre / Aesthetic:** Sci-Fi / Heavy-Bottom Teardrop Gravity  
A dyslexia-first Retina coding typeface engineered with dramatic 2.25x pear-shaped heavy-bottom bowls and 1.55x flared teardrop stems tapering up to light 0.68x crowns, visually anchoring every letter to the baseline while breaking b/d, p/q, n/u, and 6/9 symmetry.

## Specifications

- **Cell Grid:** `650 × 1200` on `1000` UPM (`lineGap = 0`, `USE_TYPO_METRICS`)
- **Vertical Metrics:** `x-height = 540`, `cap-height = 752`, `ascender = 792`, `descender = -252`
- **Retina / 4K / UHD Thickness Ladder (8 Styles):** `Regular` (400, `sv=88`), `Medium` (500, `sv=102`), `SemiBold` (600, `sv=116`), `Bold` (700, `sv=132`), plus true `8°` Italics for all 4 weights
- **Optical Contrast:** `sh / sv = 0.88` (`bottom_weight = 2.25×`)
- **Signature Geometry:** `gravity` bowls, `flat` terminals, `round_soft` dots, `crossed` 7, `single`-story `g`, `8°` true italics
- **Zero Style:** `slashed` zero default (`+zero` / `+ss01` switches to `dotted`)
- **Programming Ligatures (`calt`):** 35 monospace cell-preserving ligatures (`->`, `<-`, `=>`, `===`, `!==`, `<=`, `>=`, `|>`, `<|`, `:=`, `::`, `&&`, `||`, `**`, `!!`, `??`, `?.`, `//`, `/*`, `*/`, `<!--`, `...`, and more; `--` and `---` stay distinct dashes for CLI flags & diffs)
- **Nerd Fonts v3.5+ Compatible:** Full 11,200+ glyph Nerd Font coverage (Powerline, Powerline Extra, Devicons, Seti-UI, Font Awesome, Material Design Icons, Codicons, Octicons, Weather, Font Logos, IEC Power) in both:
  - `dist/nerd-font/ttf/` (`GravhelmMono Nerd Font`) — rich icons for Ghostty, Kitty, WezTerm, iTerm2, VS Code
  - `dist/nerd-font-mono/ttf/` (`GravhelmMono Nerd Font Mono`) — strict single-cell icons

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
font-family = GravhelmMono Nerd Font
font-size = 13
```

### VS Code (`settings.json`)
```json
{
  "editor.fontFamily": "'GravhelmMono Nerd Font', monospace",
  "editor.fontLigatures": true,
  "terminal.integrated.fontFamily": "'GravhelmMono Nerd Font'"
}
```
