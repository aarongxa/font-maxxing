# Runewake Mono

**Genre / Aesthetic:** Fantasy / Arcane Grimoire  
An editorial slab-serif coding and terminal typeface forged with crisp geometric slab feet, faceted diamond punctuation dots, true double-story g, center-barred zero, and composed 8-degree scholarly italics.

## Specifications

- **Cell Grid:** `600 × 1200` on `1000` UPM (`lineGap = 0`, `USE_TYPO_METRICS`)
- **Vertical Metrics:** `x-height = 518`, `cap-height = 735`, `ascender = 762`, `descender = -232`
- **Optical Contrast:** `sh / sv = 0.84` (`Regular sv = 84`, `Medium = 100`, `Bold = 126`)
- **Signature Geometry:** `slab` bowls, `slab` terminals, `diamond` dots, `hooked` 7, `double`-story `g`, `8°` true italics
- **Zero Style:** `barred` zero default (`+zero` / `+ss01` switches to `dotted`)
- **Programming Ligatures (`calt`):** 37 monospace cell-preserving ligatures (`->`, `<-`, `=>`, `===`, `!==`, `<=`, `>=`, `|>`, `<|`, `:=`, `::`, `&&`, `||`, `**`, `!!`, `??`, `?.`, `//`, `/*`, `*/`, `<!--`, `...`, and more)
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
