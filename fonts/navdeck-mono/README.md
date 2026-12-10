# Navdeck Mono

**Genre / Aesthetic:** Sci-Fi / Avionics Clarity  
A high-clarity instrument-grade terminal typeface inspired by cockpit avionics typography: open humanist counters, subtle 1.18x baseline grounding, double-story g, hooked 7, center-barred zero, oversized punctuation, and calm 7-degree low-fatigue italics.

## Specifications

- **Cell Grid:** `640 × 1200` on `1000` UPM (`lineGap = 0`, `USE_TYPO_METRICS`)
- **Vertical Metrics:** `x-height = 542`, `cap-height = 745`, `ascender = 782`, `descender = -245`
- **Optical Contrast:** `sh / sv = 0.88` (`Regular sv = 85`, `Medium = 101`, `Bold = 127`)
- **Signature Geometry:** `squircle` bowls, `angled` terminals, `octagon` dots, `hooked` 7, `double`-story `g`, `7°` true italics
- **Zero Style:** `barred` zero default (`+zero` / `+ss01` switches to `slashed`)
- **Programming Ligatures (`calt`):** 37 monospace cell-preserving ligatures (`->`, `<-`, `=>`, `===`, `!==`, `<=`, `>=`, `|>`, `<|`, `:=`, `::`, `&&`, `||`, `**`, `!!`, `??`, `?.`, `//`, `/*`, `*/`, `<!--`, `...`, and more)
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
