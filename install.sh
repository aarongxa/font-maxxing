#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

if [[ "$(uname -s)" == "Darwin" ]]; then
  DEST="${HOME}/Library/Fonts"
else
  DEST="${HOME}/.local/share/fonts/font-maxxing"
fi

VARIANT="nerd-font"
FAMILIES=()

usage() {
  cat <<'EOF'
Usage: ./install.sh [--mono | --both] [--all | <family-slug>...]

Options:
  --mono     Install strict single-cell Nerd Font Mono variants (*NerdFontMono-*.ttf)
  --both     Install both standard Nerd Font and Nerd Font Mono variants
  --all      Install all 14 Nerd Font families (default if no family slugs given)
  -h, --help Show this help message

Families (14):
  carbon-mono     jetstream-mono  kestrel-mono
  duskloom-mono   runewake-mono   voidframe-mono
  warpwell-mono   pyrelith-mono   emberfen-mono
  gravhelm-mono   tachylux-mono   exospan-mono
  navdeck-mono    veloflux-mono
EOF
}

while [[ $# -gt 0 ]]; do
  case "$1" in
    --mono) VARIANT="nerd-font-mono"; shift ;;
    --both) VARIANT="both"; shift ;;
    --all) shift ;;
    -h|--help) usage; exit 0 ;;
    *) FAMILIES+=("$1"); shift ;;
  esac
done

if [[ ${#FAMILIES[@]} -eq 0 ]]; then
  for d in "${ROOT}"/fonts/*; do
    [[ -d "${d}/dist/nerd-font/ttf" ]] && FAMILIES+=("$(basename "$d")")
  done
fi

mkdir -p "${DEST}"
count=0

install_variant() {
  local slug="$1"
  local v="$2"
  local src="${ROOT}/fonts/${slug}/dist/${v}/ttf"
  if [[ ! -d "${src}" ]]; then
    echo "Warning: missing ${src}" >&2
    return
  fi
  for f in "${src}"/*.ttf; do
    cp -f "${f}" "${DEST}/"
    count=$((count + 1))
  done
}

for slug in "${FAMILIES[@]}"; do
  if [[ "${VARIANT}" == "both" ]]; then
    install_variant "${slug}" "nerd-font"
    install_variant "${slug}" "nerd-font-mono"
  else
    install_variant "${slug}" "${VARIANT}"
  fi
  echo "Installed ${slug} (${VARIANT}) -> ${DEST}"
done

if command -v fc-cache >/dev/null 2>&1 && [[ "$(uname -s)" != "Darwin" ]]; then
  fc-cache -f "${DEST}"
fi

echo "Done: installed ${count} Nerd Font TTF files into ${DEST}."
