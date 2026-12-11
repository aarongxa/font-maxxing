# Exospan Mono

**Genre / Aesthetic:** Sci-Fi / Wide Soft-Slab Anti-Crowding  
An ultra-spacious 720-unit anti-crowding monospace with 114-unit side bearings and gentle pill-rounded tracking slabs that guide the eye horizontally across wide lines while eliminating visual crowding and harsh glare on 4K/UHD monitors.

## Specifications

- **Cell Grid:** `720 × 1200` on `1000` UPM (`lineGap = 0`, `USE_TYPO_METRICS`)
- **Vertical Metrics:** `x-height = 532`, `cap-height = 740`, `ascender = 784`, `descender = -246`
- **Retina / 4K / UHD Thickness Ladder (8 Styles):** `Regular` (400, `sv=90`), `Medium` (500, `sv=104`), `SemiBold` (600, `sv=120`), `Bold` (700, `sv=138`), plus true `9°` Italics for all 4 weights
- **Optical Contrast:** `sh / sv = 0.92` (`bottom_weight = 1.08×`)
- **Signature Geometry:** `round` bowls, `rounded` terminals, `round_soft` dots, `curved` 7, `single`-story `g`, `9°` true italics
- **Zero Style:** `slashed` zero default (`+zero` / `+ss01` switches to `dotted`)
- **Programming Ligatures (`calt`):** 35 monospace cell-preserving ligatures (`->`, `<-`, `=>`, `===`, `!==`, `<=`, `>=`, `|>`, `<|`, `:=`, `::`, `&&`, `||`, `**`, `!!`, `??`, `?.`, `//`, `/*`, `*/`, `<!--`, `...`, and more; `--` and `---` stay distinct dashes for CLI flags & diffs)
- **Nerd Fonts v3.5+ Compatible:** Full 11,200+ glyph Nerd Font coverage (Powerline, Powerline Extra, Devicons, Seti-UI, Font Awesome, Material Design Icons, Codicons, Octicons, Weather, Font Logos, IEC Power) in both:
  - `dist/nerd-font/ttf/` (`ExospanMono Nerd Font`) — rich icons for Ghostty, Kitty, WezTerm, iTerm2, VS Code
  - `dist/nerd-font-mono/ttf/` (`ExospanMono Nerd Font Mono`) — strict single-cell icons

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
font-family = ExospanMono Nerd Font
font-size = 13
```

### VS Code (`settings.json`)
```json
{
  "editor.fontFamily": "'ExospanMono Nerd Font', monospace",
  "editor.fontLigatures": true,
  "terminal.integrated.fontFamily": "'ExospanMono Nerd Font'"
}
```
