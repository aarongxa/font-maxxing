# Tachylux Mono

**Genre / Aesthetic:** Sci-Fi / Hyperlegible Coding  
A hyperlegible terminal and programming typeface modeled on low-vision and dyslexia disambiguation research: crisp asymmetric spurs on b/d/p/q/n/u, non-rotated 6/9, tall 788 ascenders and deep -250 descenders for distinct word shapes, and wide-open apertures.

## Specifications

- **Cell Grid:** `620 × 1200` on `1000` UPM (`lineGap = 0`, `USE_TYPO_METRICS`)
- **Vertical Metrics:** `x-height = 525`, `cap-height = 748`, `ascender = 788`, `descender = -250`
- **Optical Contrast:** `sh / sv = 0.89` (`Regular sv = 83`, `Medium = 99`, `Bold = 124`)
- **Signature Geometry:** `squircle` bowls, `angled` terminals, `circle` dots, `hooked` 7, `single`-story `g`, `8°` true italics
- **Zero Style:** `dotted` zero default (`+zero` / `+ss01` switches to `slashed`)
- **Programming Ligatures (`calt`):** 37 monospace cell-preserving ligatures (`->`, `<-`, `=>`, `===`, `!==`, `<=`, `>=`, `|>`, `<|`, `:=`, `::`, `&&`, `||`, `**`, `!!`, `??`, `?.`, `//`, `/*`, `*/`, `<!--`, `...`, and more)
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
