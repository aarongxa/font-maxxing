# Duskloom Mono

**Genre / Aesthetic:** Fantasy / Cozy-Arcane  
A warm, soft-rounded coding and terminal monospace typeface inspired by twilight lantern-lit studies, featuring pill-rounded stroke terminals, gentle superellipse bowls, oval-dotted zero, and flowing 12-degree cursive italics.

## Specifications

- **Cell Grid:** `600 × 1200` on `1000` UPM (`lineGap = 0`, `USE_TYPO_METRICS`)
- **Vertical Metrics:** `x-height = 545`, `cap-height = 725`, `ascender = 755`, `descender = -230`
- **Optical Contrast:** `sh / sv = 0.93` (`Regular sv = 83`, `Medium = 99`, `Bold = 125`)
- **Signature Geometry:** `squircle` bowls, `rounded` terminals, `round_soft` dots, `curved` 7, `single`-story `g`, `12°` true italics
- **Zero Style:** `dotted` zero default (`+zero` / `+ss01` switches to `slashed`)
- **Programming Ligatures (`calt`):** 37 monospace cell-preserving ligatures (`->`, `<-`, `=>`, `===`, `!==`, `<=`, `>=`, `|>`, `<|`, `:=`, `::`, `&&`, `||`, `**`, `!!`, `??`, `?.`, `//`, `/*`, `*/`, `<!--`, `...`, and more)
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
