# Warpwell Mono

**Genre / Aesthetic:** Sci-Fi / Tall Ultra-Condensed Telemetry  
An ultra-compact 470-unit condensed terminal and tmux-grid typeface packing 28% more columns per pane, distinguished by soaring 795 caps, tall 595 x-height, crisp Retina-tuned vertical stems, pill dots, and brisk 11-degree telemetry italics.

## Specifications

- **Cell Grid:** `470 × 1200` on `1000` UPM (`lineGap = 0`, `USE_TYPO_METRICS`)
- **Vertical Metrics:** `x-height = 595`, `cap-height = 795`, `ascender = 815`, `descender = -222`
- **Retina / 4K / UHD Thickness Ladder (8 Styles):** `Regular` (400, `sv=76`), `Medium` (500, `sv=88`), `SemiBold` (600, `sv=102`), `Bold` (700, `sv=118`), plus true `11°` Italics for all 4 weights
- **Optical Contrast:** `sh / sv = 0.90` (`bottom_weight = 1.00×`)
- **Signature Geometry:** `squircle` bowls, `flat` terminals, `pill` dots, `straight` 7, `single`-story `g`, `11°` true italics
- **Zero Style:** `dotted` zero default (`+zero` / `+ss01` switches to `slashed`)
- **Programming Ligatures (`calt`):** 35 monospace cell-preserving ligatures (`->`, `<-`, `=>`, `===`, `!==`, `<=`, `>=`, `|>`, `<|`, `:=`, `::`, `&&`, `||`, `**`, `!!`, `??`, `?.`, `//`, `/*`, `*/`, `<!--`, `...`, and more; `--` and `---` stay distinct dashes for CLI flags & diffs)
- **Nerd Fonts v3.5+ Compatible:** Full 11,200+ glyph Nerd Font coverage (Powerline, Powerline Extra, Devicons, Seti-UI, Font Awesome, Material Design Icons, Codicons, Octicons, Weather, Font Logos, IEC Power) in both:
  - `dist/nerd-font/ttf/` (`WarpwellMono Nerd Font`) — rich icons for Ghostty, Kitty, WezTerm, iTerm2, VS Code
  - `dist/nerd-font-mono/ttf/` (`WarpwellMono Nerd Font Mono`) — strict single-cell icons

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
font-family = WarpwellMono Nerd Font
font-size = 13
```

### VS Code (`settings.json`)
```json
{
  "editor.fontFamily": "'WarpwellMono Nerd Font', monospace",
  "editor.fontLigatures": true,
  "terminal.integrated.fontFamily": "'WarpwellMono Nerd Font'"
}
```
