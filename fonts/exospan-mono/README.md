# Exospan Mono

**Genre / Aesthetic:** Sci-Fi / Anti-Crowding Wide  
An airy, anti-crowding monospace typeface built on a spacious 660-unit cell with generous 84-unit side bearings to reduce visual crowding and line-tracking fatigue, paired with soft rounded terminals, anti-mirroring letterforms, and bold code punctuation.

## Specifications

- **Cell Grid:** `660 × 1200` on `1000` UPM (`lineGap = 0`, `USE_TYPO_METRICS`)
- **Vertical Metrics:** `x-height = 535`, `cap-height = 740`, `ascender = 780`, `descender = -245`
- **Optical Contrast:** `sh / sv = 0.92` (`Regular sv = 82`, `Medium = 98`, `Bold = 124`)
- **Signature Geometry:** `squircle` bowls, `rounded` terminals, `round_soft` dots, `curved` 7, `single`-story `g`, `9°` true italics
- **Zero Style:** `slashed` zero default (`+zero` / `+ss01` switches to `dotted`)
- **Programming Ligatures (`calt`):** 37 monospace cell-preserving ligatures (`->`, `<-`, `=>`, `===`, `!==`, `<=`, `>=`, `|>`, `<|`, `:=`, `::`, `&&`, `||`, `**`, `!!`, `??`, `?.`, `//`, `/*`, `*/`, `<!--`, `...`, and more)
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
