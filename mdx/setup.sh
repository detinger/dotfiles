#!/usr/bin/env bash
# setup.sh – postavlja mdx na ovom računalu. Može se pokretati više puta.
#
#   1. poveznica ~/.local/bin/mdx (za programe koji ne učitavaju .zshrc)
#   2. provjera alata: pandoc, xelatex, rsvg-convert, mmdc
#   3. LaTeX paketi koje stilovi trebaju, a BasicTeX ih nema (sudo tlmgr)
#   4. probni izvoz primjer.md u svim stilovima (PDF)
#
# Alate instalira Brewfile u dotfilesima (pandoc, basictex, librsvg, mermaid-cli).
# DRY_RUN=1 samo ispisuje što bi napravio.
set -euo pipefail

dir=$(cd -P -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)
dry=${DRY_RUN:-0}

# BasicTeX je u /Library/TeX/texbin; novi shell ga ima u PATH-u, ovaj možda nema.
[[ -d /Library/TeX/texbin ]] && PATH="/Library/TeX/texbin:$PATH"
[[ -d /opt/homebrew/bin ]] && PATH="/opt/homebrew/bin:$PATH"

ok()   { printf '✓ %s\n' "$*"; }
warn() { printf '! %s\n' "$*" >&2; }

# LaTeX paket i jedna njegova datoteka, po kojoj se vidi je li instaliran.
# Popis je izveden iz datoteka koje xelatex učita pri izvozu primjer.md u svim
# stilovima (xelatex -recorder), bez paketa koje BasicTeX ima od početka.
latex_packages=(
  caption:caption.sty
  environ:environ.sty
  fancyvrb:fancyvrb.sty
  float:float.sty
  fontspec:fontspec.sty
  infwarerr:infwarerr.sty
  lastpage:lastpage.sty
  lm:lmodern.sty
  lm-math:latinmodern-math.otf
  microtype:microtype.sty
  parskip:parskip.sty
  pdfcol:pdfcol.sty
  pgf:tikz.sty
  ragged2e:ragged2e.sty
  soul:soul.sty
  tcolorbox:tcolorbox.sty
  tikzfill:tikzfill.image.sty
  titlesec:titlesec.sty
  tools:longtable.sty
  trimspaces:trimspaces.sty
  unicode-math:unicode-math.sty
  upquote:upquote.sty
  xcolor:xcolor.sty
  xurl:xurl.sty
  zapfding:uzdr.tfm
)

# 1. Poveznica
link="$HOME/.local/bin/mdx"
if [[ "$dir/mdx" -ef "$link" ]]; then
  ok "Poveznica $link već postoji"
elif [[ "$dry" == 1 ]]; then
  printf '[DRY RUN] ln -sfn %s %s\n' "$dir/mdx" "$link"
else
  mkdir -p "$(dirname "$link")"
  ln -sfn "$dir/mdx" "$link"
  ok "Poveznica $link → $dir/mdx"
fi

# 2. Alati
missing_tools=0
for tool in pandoc xelatex; do
  if command -v "$tool" >/dev/null; then
    ok "$tool"
  else
    warn "$tool nije instaliran (Brewfile: pandoc, cask basictex)"
    missing_tools=1
  fi
done
command -v rsvg-convert >/dev/null && ok "rsvg-convert" \
  || warn "rsvg-convert nije instaliran (brew install librsvg); SVG slike u PDF-u neće raditi"
command -v mmdc >/dev/null && ok "mmdc (Mermaid)" \
  || warn "mmdc nije instaliran (brew install mermaid-cli); Mermaid u PDF-u i DOCX-u neće raditi"

# 3. LaTeX paketi
if command -v kpsewhich >/dev/null && command -v tlmgr >/dev/null; then
  missing=()
  for entry in "${latex_packages[@]}"; do
    kpsewhich "${entry#*:}" >/dev/null || missing+=("${entry%%:*}")
  done
  if (( ${#missing[@]} == 0 )); then
    ok "LaTeX paketi (${#latex_packages[@]})"
  elif [[ "$dry" == 1 ]]; then
    printf '[DRY RUN] sudo tlmgr install %s\n' "${missing[*]}"
  else
    printf 'Instaliram LaTeX pakete: %s\n' "${missing[*]}"
    sudo tlmgr update --self
    sudo tlmgr install "${missing[@]}"
    ok "LaTeX paketi"
  fi
else
  warn "tlmgr nije dostupan; LaTeX paketi nisu provjereni"
fi

# 4. Probni izvoz
if [[ "$dry" == 1 || "$missing_tools" == 1 ]]; then
  exit 0
fi
out=$(mktemp -d "${TMPDIR:-/tmp}/mdx-setup.XXXXXX")
failed=()
while read -r style _; do
  "$dir/mdx" "$style" "$dir/primjer.md" pdf -o "$out/$style" >/dev/null 2>&1 || failed+=("$style")
done < <("$dir/mdx" -l)
if (( ${#failed[@]} == 0 )); then
  ok "Probni izvoz u svim stilovima ($out)"
else
  warn "Probni izvoz nije uspio za: ${failed[*]}. Pokreni npr. mdx ${failed[0]} $dir/primjer.md za poruku o grešci."
  exit 1
fi
