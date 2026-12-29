# mdx – Markdown u PDF, Word i HTML

Predložak za A4 izvješća iz Markdown bilješki. Isti Markdown daje tri izlaza, svaki svojim putem, u jednom od **stilova** iz mape [styles/](styles/):

| Izlaz | Put | Datoteka stila | Zajedničko | Formule |
|---|---|---|---|---|
| **PDF** | Pandoc → LaTeX (xelatex) → PDF | `style.tex` | [mdx.lua](mdx.lua) | LaTeX |
| **HTML** | Pandoc → samostalni HTML | `style.css` | [template.html](template.html) | MathJax, ugrađen u datoteku |
| **DOCX** | Pandoc → Word dokument | `reference.docx` (iz `docx.json`) | [mdx.lua](mdx.lua) | Wordove jednadžbe (mogu se uređivati) |

Stilovi:

| Stil | Za | Ispis | Izgled |
|---|---|---|---|
| **[gartner](styles/gartner/)** (zadani) | izvješća, smjernice | dobar | FIPU-ove financijske smjernice: tamnoplavo i plavo na bijelom, debela plava crta iznad naslova |
| **[course](styles/course/)** | skripte, upute i materijali za kolegije | dobar | tema kolegija FIPU (ITM, MIS, UPP; slajdovi, HTML poglavlja i PDF skripta): plavo-narančasta traka iznad naslova, tamnoplavi naslovi u Interu, narančaste oznake popisa, kod u JetBrains Monu |
| **[fipu](styles/fipu/)** | službeni dopisi i izvještaji Fakulteta | dobar | memorandum FIPU-a: plava traka, logotipi i adresa na svakoj stranici, Georgia, blokovi za primatelja, predmet i potpis |
| **[mckinsey](styles/mckinsey/)** | poslovna izvješća, prijedlozi, revizije | dobar | tamnoplavi serifni naslovi (Georgia), osjenčani istaknuti blokovi, čiste tablice bez obojenih redaka |
| **[swiss](styles/swiss/)** | životopisi, portfelji, specifikacije | dobar | crno-bijelo s crvenim naglaskom, vrlo debele crte i naslovi, široke margine, tekst poravnat ulijevo |
| **[latte](styles/latte/)** | tehnički priručnici, materijali za učenje | dobar | bijela stranica i boje teme Catppuccin Latte: lavanda, ljubičasta, tirkizna |
| **[editorial](styles/editorial/)** | eseji, newsletteri, e-knjige | dobar | bijela stranica s kremastim blokovima, serifni tekst (Charter), veći prored, bordo naglasak |
| **[tokyo](styles/tokyo/)** | bilješke za programere, API dokumentacija | dobar | bijela stranica i svijetle boje teme Tokyo Night (Tokyo Night Day) |
| **[nord](styles/nord/)** | bilješke za programere, šalabahteri | dobar | bijela stranica i boje teme Nord, potamnjene gdje su tekst |
| **[obsidianite](styles/obsidianite/)** | bilješke iz Obsidiana, tehničke bilješke | dobar | bijela stranica i boje teme Obsidianite prilagođene svijetloj podlozi: tirkizni H1, ružičasta crta ispod H2, plavo-ljubičasto podebljano; fontovi SF Pro i SF Mono |
| **[notheme](styles/notheme/)** | kad ne želiš nikakvo oblikovanje | dobar | LaTeX-ov, Wordov i preglednikov zadani izgled, crno na bijelom |

U svakom stilu (osim notheme) sva tri izlaza imaju iste boje, veličine i tablice, a PDF i DOCX u podnožju „FIPU“ lijevo (u stilu fipu adresu Fakulteta) i broj stranice („1 / 2“) desno. Kako se dodaje novi stil, opisano je u odjeljku [Stilovi](#stilovi).

## Preduvjeti

Sve što `mdx` treba postavlja installer dotfilesa (vidi [Instalacija](#instalacija)):

- iz [Brewfilea](../Brewfile): Pandoc, BasicTeX (`xelatex`), `librsvg` (SVG slike) i `mermaid-cli` (Mermaid dijagrami u PDF-u i DOCX-u), uz Google Chrome, koji mermaid-cli koristi;
- iz [setup.sh](setup.sh): LaTeX pakete koje stilovi trebaju, a BasicTeX ih nema, među njima i `tcolorbox`, s kojim istaknuti blokovi, citati i kod u PDF-u imaju pozadinu i lijevu crtu i lome se preko stranica;
- fontove Helvetica Neue, Charter, Georgia i Menlo ima macOS, a Inter i JetBrains Mono (stil course) dolaze iz Brewfilea (`font-inter`, `font-jetbrains-mono`).

Python 3 treba samo ako mijenjaš Word stil i ponovno izrađuješ `reference.docx` nekog stila.

`mdx` se nalazi u dotfilesima, u mapi `~/dotfiles/mdx`. Datoteke stila pronalazi uz sebe, pa ga možeš pokrenuti iz bilo koje mape.

## Naredba `mdx`

```text
mdx [STIL] BILJEŠKA.md [pdf|docx|html] [opcije]
```

Stil je ime mape u `styles/` (može se izostaviti; vidi [Stil u zaglavlju bilješke](#stil-u-zaglavlju-bilješke)), a format riječ `pdf` (zadano, može se izostaviti), `docx` ili `html`. Gotova datoteka sprema se **na Desktop**, pod imenom bilješke.

```bash
mdx test.md                 # PDF u stilu gartner
mdx tokyo test.md           # PDF u stilu tokyo
mdx gartner test.md docx    # Word dokument u stilu gartner
mdx test.md html -s tokyo   # HTML u stilu tokyo
mdx -l                      # popis stilova i formata koje podržavaju
```

### Instalacija

Na novom računalu `mdx` postavlja installer dotfilesa: `./install.sh` u `~/dotfiles`, s komponentama **Homebrew packages** (alati iz Brewfilea) i **mdx (Pandoc styles)**. Komponenta mdx pokreće [setup.sh](setup.sh), koji:

1. izrađuje poveznicu `~/.local/bin/mdx` → `~/dotfiles/mdx/mdx`, za programe koji ne učitavaju `.zshrc` (skripte, editori);
2. provjerava `pandoc`, `xelatex`, `rsvg-convert` i `mmdc`;
3. instalira LaTeX pakete koji nedostaju (`sudo tlmgr install …`, pa traži lozinku);
4. izvozi [primjer.md](primjer.md) u svim stilovima i javlja koji stil ne radi.

`setup.sh` se može pokrenuti i sam, bilo kada i više puta: `~/dotfiles/mdx/setup.sh`. S `DRY_RUN=1` samo ispisuje što bi napravio.

U Terminalu `mdx` dolazi iz aliasa u `~/dotfiles/zsh/zshrc` (odjeljak „Misc commands”):

```zsh
alias mdx="$HOME/dotfiles/mdx/mdx"
```

Postavke za VS Code (vidi [Izvoz iz VS Codea](#izvoz-iz-vs-codea)) prenosi Settings Sync, a postavke Obsidiana vault na iCloudu, pa ih na novom računalu ne treba unositi. Obje koriste putanje `/Users/etinger/dotfiles/mdx/…`, pa rade dok je korisničko ime isto.

Provjera: `whence -v mdx` ispisuje alias ili poveznicu, a `mdx -h` ispisuje pomoć. Promjene u skripti i stilovima vrijede odmah.

Naziv se ne sukobljava ni s jednom naredbom na ovom računalu. `.mdx` je inače i nastavak datoteka (Markdown s JSX-om), ali to ne smeta.

### Brzi početak

U macOS Terminalu prijeđi u mapu s bilješkama, npr. u UNIPU vault:

```bash
cd "$HOME/Library/Mobile Documents/iCloud~md~obsidian/Documents/ObsidianVault/UNIPU"
```

PDF na Desktopu (`~/Desktop/FIPU - Interni projekti - smjernice.pdf`):

```bash
mdx "FIPU - Interni projekti - smjernice.md"
mdx "FIPU - Interni projekti - smjernice.md" pdf    # isto
```

Word dokument (DOCX) na Desktopu:

```bash
mdx "FIPU - Interni projekti - smjernice.md" docx
```

Samostalni HTML na Desktopu:

```bash
mdx "FIPU - Interni projekti - smjernice.md" html
```

Za HTML izvoz potreban je internet jer Pandoc preuzima MathJax i ugrađuje ga u datoteku. Gotov HTML formule prikazuje i bez interneta.

Pravila:

- Format se može napisati bilo gdje među argumentima i velikim slovima (`mdx docx test.md`, `mdx test.md PDF`). Dva različita formata u istom pozivu su greška.
- Stil se također može napisati bilo gdje među argumentima (`mdx test.md tokyo docx`) ili zadati opcijom `-s`. Dva različita stila u istom pozivu su greška, a za nepoznati stil `mdx` ispisuje postojeće.
- Nastavak `.md` smiješ izostaviti: `mdx test docx` izvozi `test.md`, ako datoteka `test` ne postoji.
- Bilješku možeš zadati relativnom ili apsolutnom putanjom. Ako je povučeš iz Findera u Terminal, putanja se umetne sama.
- `mdx` na kraju ispisuje lokaciju gotove datoteke. Postojeću datoteku istog naziva zamjenjuje bez pitanja, ali tek nakon uspješnog izvoza.
- Bilješka koja se zove `pdf`, `docx`, `html` ili kao neki stil (npr. `gartner`), a zadaješ je bez nastavka, mora se zadati s nastavkom, npr. `mdx gartner.md`.

Za provjeru predloška izvezi [primjer.md](primjer.md). Sadrži formule, različite tablice, kod, sliku i istaknuti blok.

### Druga odredišna mapa

```bash
mdx test.md docx --here              # test.docx uz bilješku, ne na Desktopu
mdx test.md -o "$HOME/Desktop/PDF"   # u zadanu mapu, koja se stvara ako ne postoji
```

### Više bilješki odjednom

Navedi sve bilješke ili upotrijebi zamjenski znak. Format vrijedi za sve:

```bash
mdx "Prva.md" "Druga.md" docx
mdx *.md pdf -o "$HOME/Desktop/PDF"
```

Ako neka bilješka ne uspije, `mdx` ispisuje Pandocovu ili LaTeX-ovu poruku o grešci, nastavlja s ostalima i na kraju javlja koliko ih nije uspjelo.

### Opcije

| Opcija | Značenje |
|---|---|
| `pdf`, `docx`, `html` | format izlaza (zadano `pdf`); radi i `--pdf`, `--docx`, `--html` |
| `STIL`, `-s`, `--style STIL` | stil iz mape `styles/` (zadano `gartner`) |
| `-l`, `--list` | popis stilova i formata koje svaki podržava |
| `-o`, `--out-dir MAPA` | spremi u zadanu mapu umjesto na Desktop |
| `--here` | spremi uz svaku bilješku umjesto na Desktop |
| `--tex DATOTEKA` | za PDF upotrijebi ovu LaTeX datoteku umjesto `style.tex` stila |
| `-c`, `--css DATOTEKA` | za HTML upotrijebi ovaj CSS umjesto `style.css` stila |
| `-h`, `--help` | prikaži pomoć |

Varijable okruženja:

- `MDX_STYLE` mijenja zadani stil, npr. `export MDX_STYLE=tokyo` u `~/.zshrc`.
- `PDF_ENGINE` mijenja LaTeX program, npr. `PDF_ENGINE=lualatex mdx test.md`.

## Stilovi

Svaki stil je mapa u [styles/](styles/). `mdx` u njoj traži datoteku za traženi format:

| Datoteka | Za | Obavezna |
|---|---|---|
| `style.tex` | PDF | za PDF |
| `style.css` | HTML | za HTML |
| `reference.docx` | DOCX | za DOCX; izrađuje je `make-reference-docx.py` iz `docx.json` |
| `docx.json` | boje, fontove i tekst podnožja za `reference.docx` | samo za izradu `reference.docx` |
| `highlight.theme` | boje koda u sva tri formata (Pandocova tema, JSON) | ne; bez nje vrijede Pandocove zadane boje |
| `template.html` | vlastiti HTML kostur | ne; bez njega vrijedi zajednički [template.html](template.html) |
| `mermaid.json` | boje Mermaid dijagrama (konfiguracija Mermaida) | ne; bez nje vrijede Mermaidove zadane boje |

Stil ne mora imati sva tri formata. Ako mu datoteka za neki format nedostaje, `mdx` javlja grešku (npr. „Stil x nema izlaz docx“) i ne prelazi tiho na drugi stil. `mdx -l` pokazuje koje formate koji stil ima.

### Stil u zaglavlju bilješke

Bilješka može sama odrediti svoj stil, retkom `mdx-style` u YAML zaglavlju:

```yaml
---
title: Bilješke o API-ju
mdx-style: nord
---
```

`mdx` stil bira ovim redom: riječ ili `-s` u naredbi, zatim `mdx-style` iz bilješke, zatim varijabla `MDX_STYLE`, a na kraju `gartner`. Tako `mdx *.md` svaku bilješku izvozi u njezinu stilu, a `mdx swiss *.md` sve u stilu swiss. Isti redak koriste i Obsidian i VS Code (vidi [Stilovi u Obsidianu i VS Codeu](#stilovi-u-obsidianu-i-vs-codeu)).

### Novi stil

Najlakše je kopirati postojeći stil i promijeniti boje:

```bash
cd ~/dotfiles/mdx
cp -R styles/gartner styles/moj-stil
# uredi boje u styles/moj-stil/style.tex, style.css i docx.json
python3 make-reference-docx.py moj-stil     # izradi styles/moj-stil/reference.docx
mdx moj-stil primjer.md && mdx moj-stil primjer.md html && mdx moj-stil primjer.md docx
```

Ime mape je ime stila. Ne smije sadržavati `/`, a ne bi smjelo biti ni `pdf`, `docx` ili `html`.

**Što `style.tex` mora definirati.** Filter `mdx.lua` piše tablice, istaknute blokove, kod i crte s nazivima koje daje stil, pa ih svaki `style.tex` mora definirati:

| Naziv | Vrsta | Za |
|---|---|---|
| `mdxHeadBg` | boja | pozadina zaglavlja tablice |
| `mdxStripe` | boja | svaki drugi redak tablice |
| `mdxMuted` | boja | potpis tablice |
| `mdxAccent` | boja | oznake popisa u ćeliji tablice |
| `\mdxTableFont`, `\mdxTableStretch` | naredbe | font i visina redaka tablice |
| `\mdxHeadCell` | naredba | izgled ćelije zaglavlja (npr. boja teksta) |
| `\mdxCellItem` | naredba | oznaka popisa u ćeliji |
| `\mdxNeedSpace` | naredba | nova stranica ako ispod naslova nema mjesta |
| `\mdxRuleLine` | naredba | vodoravna crta (`---`) |
| `mdxcallout`, `mdxcode` | okruženja | istaknuti blok i citat, blok koda |

Kopija `styles/gartner/style.tex` sve to već ima, pa je dovoljno mijenjati boje (`\definecolor`) i po želji fontove, naslove i podnožje. Boja stranice zadaje se naredbom `\pagecolor`; svi stilovi imaju bijelu stranicu, zbog ispisa. Stilovi mckinsey, swiss, latte, editorial i nord imaju za svaku ulogu posebnu boju (`mdxHeadingTwo`, `mdxHeadingThree`, `mdxLink`, `mdxTitleRule`, `mdxSectionRule`, `mdxHeadText`…), pa ih je zgodnije kopirati kad želiš mijenjati boje pojedinih naslova. Najjednostavniji primjer svih obaveznih naziva je [styles/notheme/style.tex](styles/notheme/style.tex).

**`docx.json`** sadrži: `font`, `mono`, `lang`, `ink` (tekst), `heading` (naslovi), `accent` (crta iznad naslova, podnaslov, poveznice, lijeva crta bloka), `muted`, `tint` (obojeni retci, pozadina bloka), `rule`, `code_bg`, `table_head_bg`, `table_head_text` i `footer` (tekst lijevo u podnožju). Boje se pišu heksadecimalno, bez `#`. Neobavezni ključevi: `page_bg` (boja stranice), `heading_font` (font naslova), `body_size` (veličina teksta u polovinama točke, zadano 21 = 10,5 pt), `line` (prored u 240-tinama, zadano 343), `margins_mm` (gore, desno, dolje, lijevo; zadano `[15, 18, 17, 18]`), `h1_rule` i `h2_rule` (debljina crte iznad naslova u osminama točke, zadano 30 i 6; 0 = bez crte), `h1_rule_color`, `h2_rule_color`, `h2`, `h3`, `link` i `stripe` (boja obojenih redaka tablice). Stil notheme nema `docx.json`: njegov `reference.docx` je Pandocov zadani (`pandoc -o styles/notheme/reference.docx --print-default-data-file reference.docx`).

**`highlight.theme`** je Pandocova tema za bojanje koda. Polazište dobiješ naredbom `pandoc --print-highlight-style breezedark > styles/moj-stil/highlight.theme` (ili `pygments`, `tango`, `zenburn`, …). Polje `background-color` na vrhu ostavi `null`: s bojom pozadine Pandoc za PDF učitava LaTeX paket `framed`, kojeg BasicTeX nema. Pozadinu koda ionako daju stilovi (`pre` u CSS-u, `mdxcode` u LaTeX-u, `code_bg` u Wordu).

### Napomene uz pojedine stilove

- **Bijele stranice:** svi stilovi imaju bijelu stranicu u PDF-u, Wordu i HTML-u, da se dokument ispisuje bez trošenja tinte na pozadinu. Zato su tokyo, nord i obsidianite svijetle inačice svojih tema, a latte i editorial su zadržali svoje boje uz bijelu stranicu. Neobavezni `page_bg` u `docx.json` i dalje radi: Pandoc boju stranice iz referentnog dokumenta ne prenosi u izvezeni dokument, pa je `mdx` dodaje sam, nakon izvoza.
- **Kod:** tokyo, nord, obsidianite (Alucard, svijetla inačica Dracule) i latte boje kod bojama svoje teme (`highlight.theme`), swiss crno-bijelo (Pandocova tema `monochrome`), a ostali Pandocovim zadanim bojama.
- **Slike** zadržavaju vlastitu pozadinu.
- **Fontovi:** PDF koristi Helvetica Neue, a editorial Charter; naslovi u mckinseyju su u Georgiji. U Wordu je font Aptos, u swissu Arial, a u editorialu Georgia, jer te fontove ima i Word na Windowsima.
- **course** preuzima boje, fontove i komponente iz tema kolegija (`TEMPLATE/themes/` u `fipu-ITM`, `fipu-MIS`, `fipu-UPP`: `marp-fipu-modern.css`, `fipu-doc.css`, `fipu-book.css`). PDF i HTML koriste Inter (tekst; naslovi ExtraBold) i JetBrains Mono (kod). xelatex treba statične rezove iz casks `font-inter` i `font-jetbrains-mono`: varijabilni Inter (npr. s Google Fontsa) ne daje podebljano, a JetBrains Mono zadaje se PostScript imenima (`JetBrainsMono-Regular` …). Bez tih fontova PDF koristi Helvetica Neue i Menlo. HTML fontove učitava s Google Fontsa i ugrađuje u datoteku, pa je HTML oko 2,5 MB veći nego u ostalim stilovima. Word koristi Aptos i Consolas, kao ostali stilovi. Iza naslova ispred kojeg je drugi naslov (npr. H1 pa H2 pa tablica) PDF ne prelazi na novu stranicu, da H1 ne ostane sam na dnu stranice.
- **fipu** ima zaglavlje i podnožje iz memoranduma Fakulteta. Namjerno nema `docx.json`: `make-reference-docx.py` bi s njim prepisao `reference.docx` i izbrisao zaglavlje memoranduma. Adresa u podnožju je u fontu Brioni Std, a bez njega u zamjenskom fontu. Primatelj, predmet i potpis pišu se kao blokovi, po jedan odlomak s `\` na kraju retka (`#primatelj` i `Primatelj`, `#predmet` i `Predmet`, `#potpis` i `Potpis`):
  ```
  ::: {#primatelj custom-style="Primatelj"}
  Istarska županija\
  52100 Pula
  :::
  ```
- **obsidianite** u PDF-u i HTML-u koristi Appleove fontove SF Pro Text (tekst), SF Pro Display (naslovi) i SF Mono (kod), koji moraju biti instalirani (developer.apple.com/fonts); podebljano je rez Semibold. Word koristi Aptos i Consolas, kao ostali stilovi. Podebljano je u HTML-u prijelaz iz plave u ljubičastu (`#2f72d6` → `#8a4fd6`), kao u Obsidianu, u PDF-u jedna boja iz sredine prijelaza (`#5d5fd9`), a u Wordu boja naslova, jer `docx.json` nema zasebnu boju za podebljano. H1 i H2 počinju na novoj stranici ako do dna nema mjesta za naslov i nekoliko redaka.
- **notheme** u PDF-u ima LaTeX-ov zadani izgled (Latin Modern, centrirani naslov, broj stranice dolje u sredini, margine 25 mm), u Wordu Pandocov zadani referentni dokument, a u HTML-u preglednikov zadani izgled uz samo širinu retka, crte u tablicama i slike unutar stranice.

## Izvoz iz Obsidiana

PDF i Word dokument u istom stilu možeš izraditi i izravno u Obsidianu, community pluginom **Pandoc Plugin** (Oliver Balfour, verzija 0.4.1). Njegov PDF izvoz ionako ide preko LaTeX-a, pa mu treba samo zadati naš stil.

1. U Obsidianu instaliraj i uključi **Pandoc Plugin** (Settings → Community plugins → Browse).
2. U postavkama plugina postavi:
   - **Export files from HTML or markdown?** Markdown (ne HTML, inače se YAML zaglavlje i stil ne primjenjuju kako treba)
   - **Pandoc path:** `/opt/homebrew/bin/pandoc`
   - **PDFLaTeX path:** `/Library/TeX/texbin/pdflatex`. Plugin mapu ove datoteke dodaje u PATH, pa tako pronalazi i `xelatex`.
   - **Extra Pandoc arguments**, svaki u svoj redak:
     ```
     --pdf-engine=xelatex
     --lua-filter=/Users/etinger/dotfiles/mdx/mdx.lua
     --reference-doc=/Users/etinger/dotfiles/mdx/styles/gartner/reference.docx
     ```
3. Otvori bilješku i u izborniku naredbi (`Cmd+P`) pokreni **Pandoc Plugin: Export as PDF** ili **Export as Word Document (docx)**. Ako je zadan **Export folder**, datoteka nastaje tamo, a inače uz bilješku.

Kako plugin poziva Pandoc: `pandoc --from markdown --to <format> -o <izlaz> <bilješka> <dodatni argumenti>`, iz mape bilješke. Za PDF sam dodaje i `--pdf-engine=xelatex`.

Važno za dodatne argumente:

- **Vrijede za sve formate.** Zato tu ne smiju biti argumenti samo za HTML, kao `--template=…/template.html` ili `--css=…`. S njima Pandoc HTML predložak primijeni i na DOCX, pa nastaje Word datoteka koju Word ne može otvoriti. Gornja tri argumenta djeluju svaki samo na svoj format: `--pdf-engine` na PDF, `--reference-doc` na DOCX, a filter na PDF i DOCX. Pri izvozu u HTML i ostale formate ne mijenjaju ništa.
- **`--pdf-engine` mora biti kratko ime `xelatex`, ne puna putanja.** Plugin Pandocu predaje `--to pdf`, a Pandoc taj format uz punu putanju ne prepoznaje („cannot produce pdf output from pdf“).
- **Putanje moraju biti pune**, jer se `~` i `$HOME` ne proširuju, i **bez razmaka**, jer plugin argumente dijeli na razmacima.
- Postavke su spremljene u `.obsidian/plugins/obsidian-pandoc/data.json` u vaultu. Ako tu datoteku mijenjaš izvan Obsidiana, potpuno zatvori Obsidian (`Cmd+Q`) i ponovno ga otvori. Inače Obsidian pri sljedećoj promjeni postavki vrati stare vrijednosti.

Obsidian pokrenut iz Docka nema Homebrew u PATH-u, pa Pandoc sam ne nalazi `rsvg-convert` za SVG slike. Filter ga zato traži i u `/opt/homebrew/bin`: za PDF pretvara SVG u PDF, a za DOCX u PNG.

Ako slike nedostaju, dodaj argument `--resource-path=` s punom putanjom do mape sa slikama.

### Stilovi u Obsidianu i VS Codeu

Plugin u Obsidianu i proširenje u VS Codeu same po sebi ne znaju za stilove: postavke iznad uvijek daju stil gartner. Stil se ipak može odabrati:

- **PDF: redak `mdx-style: ime` u YAML zaglavlju bilješke.** Filter `mdx.lua` tada uzima LaTeX stil i boje Mermaid dijagrama iz `styles/ime/`. Boje koda (`highlight.theme`) ostaju Pandocove zadane, jer njih bira Pandoc prije filtra.
- **DOCX i HTML** u Obsidianu i VS Codeu ostaju u stilu gartner: referentni dokument i CSS zadaju postavke, a ne bilješka. Za DOCX ili HTML u drugom stilu upotrijebi `mdx`, koji `mdx-style` iz zaglavlja poštuje u sva tri formata.
- **VS Code:** za svaki stil može se dodati vlastiti profil vscode-pandoca (npr. `nord` s `--metadata=mdx-style-dir=…/styles/nord`, `--reference-doc=…/styles/nord/reference.docx` i `--css=…/styles/nord/style.css`), a između profila se prebacuje naredbom **Pandoc: Select Profile**.

## Izvoz iz VS Codea

U VS Codeu isto radi proširenje **vscode-pandoc** (`chrischinchilla.vscode-pandoc`). U korisničke postavke (`settings.json`) dodaj:

```jsonc
"pandoc.executable": "/opt/homebrew/bin/pandoc",
"pandoc.profiles": {
    "gartner": {
        "pdfOptString": "--to=latex --pdf-engine=/Library/TeX/texbin/xelatex --lua-filter=/Users/etinger/dotfiles/mdx/mdx.lua",
        "docxOptString": "--reference-doc=/Users/etinger/dotfiles/mdx/styles/gartner/reference.docx --lua-filter=/Users/etinger/dotfiles/mdx/mdx.lua",
        "htmlOptString": "--standalone --template=/Users/etinger/dotfiles/mdx/template.html --css=/Users/etinger/dotfiles/mdx/styles/gartner/style.css --embed-resources --math-method=mathjax:https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-svg-full.js"
    },
    "latex": {}
},
"pandoc.defaultProfile": "gartner",
```

Otvori bilješku, pritisni `Cmd+K` pa `P` (ili pokreni naredbu **Pandoc Render**) i odaberi `pdf`, `docx` ili `html`. Datoteka nastaje uz bilješku.

Proširenje Pandocu uvijek predaje `--to=pdf`, a Pandoc taj format uz punu putanju do xelatexa ne prepoznaje. Zato profil dodaje `--to=latex`. Uz izlaznu datoteku `.pdf` Pandoc i dalje izrađuje PDF, samo preko LaTeX-a.

Profil `gartner` vrijedi za PDF, DOCX i HTML, a ostali formati rade kao i prije. Profil `latex` nema vlastitih opcija i vraća opću postavku `pandoc.pdfOptString`, npr. `--pdf-engine=pdflatex`. Između profila prebacuješ se naredbom **Pandoc: Select Profile**.

## Oblikovanje bilješke

Upotrijebi uobičajenu Markdown sintaksu za naslove, tablice, slike, blokove koda (s bojanjem sintakse) i LaTeX formule (`$...$` u retku, `$$...$$` izdvojeno, uključujući `aligned`, `cases` i matrice). Za decimalni zarez u formulama piši `0{,}70`. Polja `title`, `subtitle`, `author` i `date` iz YAML zaglavlja prikazuju se na vrhu prve stranice:

```yaml
---
title: Interni projekti
subtitle: Financijske smjernice
author: FIPU
date: 8. 12. 2026.
lang: hr
---
```

Relativne putanje do slika računaju se od mape bilješke. SVG slike filter za PDF pretvara pomoću `rsvg-convert` (`brew install librsvg`). Obsidianovi dodaci i njihove posebne sintakse (npr. `![[slika.png]]`, Dataview) ne izvršavaju se pri izvozu, pa za slike upotrijebi standardni oblik `![opis](slika.png)`.

Tablice se u PDF-u protežu preko cijele širine stranice. Ako ih Markdown ne zadaje (kratke tablice), širine stupaca računaju se iz sadržaja. Zadnji stupac je desno poravnat, osim ako Markdown kaže drugačije. Potpis tablice piše se ispod nje, npr. `: Tablica 1. Opis`.

Ako je neki redak tablice s okomitim crtama (`|`) dulji od 72 znaka, Pandoc širine stupaca određuje prema broju crtica u retku ispod zaglavlja. Stupac s premalo crtica tada se lomi u dva retka; rješenje je dodati mu crtica, npr. `:----------:`.

Za istaknuti blok ili početak nove stranice upotrijebi Pandocove atribute:

```markdown
::: {.callout}
### Iznimka za putovanja i kotizacije

Tekst iznimke.
:::

## Raspodjela troškova po godinama {.page-break}
```

### Mermaid dijagrami

Blok koda s jezikom `mermaid` postaje dijagram:

````markdown
```mermaid
flowchart LR
  A[Bilješka] --> B{Format?}
  B -->|pdf| C[PDF]
  B -->|html| D[HTML]
```
````

- **HTML:** dijagram iscrtava mermaid.js, koji se (kao MathJax) ugrađuje u datoteku, pa radi i bez interneta. Za izvoz je potreban internet.
- **PDF i DOCX:** dijagram iscrtava mermaid-cli (`mmdc`, vidi [Preduvjeti](#preduvjeti)), u PDF kao vektorsku sliku, a u DOCX kao PNG. Ako `mmdc` nije instaliran, blok ostaje prikazan kao kod, a `mdx` ispisuje uputu za instalaciju.
- Boje dijagrama daje `mermaid.json` stila; dijagrami su svijetli, kao stranica.

### Posebni znakovi u PDF-u

Fontovi teksta nemaju sve znakove: Helvetica Neue nema npr. strelice (→ ⇒), kvačice (✓ ✗), zvjezdice (★), ⚠ i ☐, a Latin Modern (notheme) ni ≤ ≥ ≠ ≈. Filter za svaki znak od U+2000 do U+2BFF provjerava ima li ga font teksta, a one kojih nema piše fontom Menlo, koji ih ima. Znakovi koje font stila ima ostaju u njemu. U HTML-u i Wordu to nije potrebno, jer preglednik i Word nedostajući znak sami uzimaju iz drugog fonta. Emojiji u PDF-u i dalje nedostaju (xelatex ne podržava fontove s emojijima u boji).

## Kako radi PDF izvoz

Pandoc pretvara bilješku u LaTeX pomoću svog zadanog predloška, a xelatex iz toga izrađuje PDF. Filter [mdx.lua](mdx.lua) prije toga prilagođava dokument:

1. U zaglavlje LaTeX-a dodaje `style.tex` stila. Putanju mu predaje `mdx` metapodatkom `mdx-tex`. Bez njega (Obsidian, VS Code) filter uzima [styles/gartner/style.tex](styles/gartner/style.tex).
2. Postavlja babel opciju `provide=*`. BasicTeX nema klasičnu hrvatsku datoteku za babel (`croatian.ldf`), pa bi `lang: hr` bez toga javio grešku.
3. SVG slike pretvara u PDF pomoću `rsvg-convert`, jer ih LaTeX ne može učitati. Pandoc to sam radi samo kad je `--pdf-engine` zadan kratkim imenom.
4. Tablice piše sam:
   - kao `longtable` pune širine, čije se zaglavlje ponavlja na svakoj stranici;
   - s obojenim zaglavljem (`mdxHeadBg`), svakim drugim retkom obojenim (`mdxStripe`) i tankim crtama;
   - sa širinama stupaca procijenjenima iz sadržaja, tako da svaki stupac bude barem širok kao njegova najdulja riječ (pretijesne tablice dobivaju manji razmak između stupaca);
   - s popisima u ćelijama kao recima s oznakom, jer LaTeX popis u ćeliji dodaje prazan redak.
5. Istaknuti blok (`.callout`) i citat postaju okruženje `mdxcallout`, a blok koda okruženje `mdxcode`. Tablice unutar njih pišu se kao `tabular`, jer `longtable` ne može biti u okviru.
6. Izdvojenu formulu (`$$...$$`) spaja s odlomkom iznad, inače LaTeX iznad nje ostavlja prazan redak.
7. Naslov iza kojeg slijedi tablica ili slika prebacuje na novu stranicu ako ispod njega nema mjesta, da ne ostane sam na dnu stranice.
8. Klasa `.page-break` započinje novu stranicu, a `---` postaje tanka crta pune širine.
9. Znakove kojih nema u fontu teksta piše fontom Menlo (vidi [Posebni znakovi u PDF-u](#posebni-znakovi-u-pdf-u)).
10. Blokove `mermaid` pretvara u slike pomoću mermaid-cli (vidi [Mermaid dijagrami](#mermaid-dijagrami)). Za HTML i DOCX filter radi isto (mermaid.js odnosno PNG).

[styles/gartner/style.tex](styles/gartner/style.tex) uz to postavlja:
- A4 s marginama 15/18/17 mm, font Helvetica Neue (tekst) i Menlo (kod);
- naslove s plavom ili sivom crtom iznad, naslovni blok (naslov, podnaslov, autori · datum) i podnožje;
- uspravan serifni `\mathbf` u formulama, kao u klasičnom LaTeX-u;
- jednak razmak iza točke i između riječi (`\frenchspacing`).

Za izvoz u druge formate (HTML, .docx) filter ne mijenja ništa.

## Word (DOCX)

Pandoc Word dokument ne oblikuje CSS-om, nego preuzima stilove iz **referentnog dokumenta** `reference.docx` stila (npr. [styles/gartner/reference.docx](styles/gartner/reference.docx)). Taj dokument izrađuje skripta [make-reference-docx.py](make-reference-docx.py), polazeći od Pandocova zadanog referentnog dokumenta i vrijednosti iz `docx.json` stila. Sadrži (opis za stil gartner):

- **stilove odlomaka:** Title (s plavom crtom), Subtitle, Author, Date, Heading 1–6, Body Text, Block Text (citat), Callout, Callout Heading, Source Code, Caption i druge;
- **stil tablice:** tamnoplavo zaglavlje s bijelim podebljanim tekstom, svaki drugi redak obojen, tanke crte, tekst 10 pt, tablica preko cijele širine;
- **A4 s marginama** kao u PDF-u i **podnožje** „FIPU“ lijevo te „stranica / ukupno“ desno (Wordova polja PAGE i NUMPAGES).

Filter `mdx.lua` za DOCX:
- `::: {.callout}` daje stil „Callout“ (pozadina i plava lijeva crta), a naslovu u njemu stil „Callout Heading“;
- `.page-break` pretvara u prijelom stranice;
- zadnji stupac tablice desno poravnava.

Font je **Aptos** (u oba stila), prvi font u `style.css` i zadani font Worda na Macu i Windowsima. Helvetica Neue, koju koristi PDF, na Windowsima ne postoji, pa bi je Word kod primatelja zamijenio drugim fontom. Kod koristi Consolas, koji dolazi s Officeom.

Formule postaju Wordove jednadžbe, pa ih primatelj može uređivati. Stilovi u Wordu nose ista imena (npr. „Heading 1“), pa promjena stila u dokumentu mijenja sve takve odlomke.

**Promjena Word stila:** uredi `docx.json` stila (boje, fontovi, tekst podnožja), a za veličine i razmake definicije u funkciji `build` u `make-reference-docx.py`, koje vrijede za sve stilove. Zatim pokreni:

```bash
cd ~/dotfiles/mdx
python3 make-reference-docx.py              # svi stilovi koji imaju docx.json
python3 make-reference-docx.py tokyo  # samo jedan stil
```

Referentni dokument možeš urediti i ručno u Wordu (Format → Style), ali sljedeće pokretanje skripte prepisat će te promjene.

## Održavanje stila

Unutar jednog stila boje su definirane na tri mjesta, istim vrijednostima. Za stil gartner:

| Uloga | `style.css` | `style.tex` | `docx.json` | Vrijednost |
|---|---|---|---|---|
| tekst | `--ink` | `mdxInk` | `ink` | `#203145` |
| naslovi, zaglavlje tablice, podebljano | `--navy` | `mdxNavy` (i `mdxHeadBg`) | `heading`, `table_head_bg` | `#112d49` |
| crta iznad naslova, poveznice, oznake popisa | `--blue` | `mdxBlue` (i `mdxAccent`) | `accent` | `#006a9c` |
| podnožje, potpisi, autor i datum | `--muted` | `mdxMuted` | `muted` | `#465e73` |
| obojeni retci tablice, pozadina bloka | `--tint` | `mdxTint` (i `mdxStripe`) | `tint` | `#eef5fa` |
| tanke crte | `--rule` | `mdxRule` | `rule` | `#c9d8e4` |
| pozadina koda | `#f6f8fa` u `pre` | `mdxCode` | `code_bg` | `#f6f8fa` |

Stil tokyo ima još pozadinu stranice (`--bg`, `mdxBg`; bijela), boje naslova drugog i trećeg reda (`--blue`, `--magenta`) i poveznica (`--cyan`), a zaglavlje tablice ima zasebnu boju (`--head-bg`, `mdxHeadBg`, `table_head_bg`).

Veličine fontova (tekst 10,5 pt, naslovi 30/15/12 pt, tablice 10 pt, kod 9 pt) i margine također su usklađene. Kad mijenjaš izgled stila, promijeni sve tri datoteke, ponovno izradi `reference.docx` i izvezi [primjer.md](primjer.md) u PDF, HTML i DOCX za provjeru.

## Razlike između izlaza

- LaTeX dijeli riječi na kraju retka (po hrvatskim pravilima), a HTML ne.
- Kod u retku u PDF-u nema pozadinu.
- Bez paketa `tcolorbox` (instalira ga `setup.sh`) istaknuti blokovi, citati i kod u PDF-u stilova gartner i tokyo nemaju pozadinu ni lijevu crtu, nego su samo uvučeni; u ostalim stilovima istaknuti blok tada ima pozadinu, ali se ne lomi preko stranica.
- U HTML-u je prvi odlomak iza svakog naslova prvog reda plav (CSS pravilo `h1 + p`, zamišljeno za podnaslov). U PDF-u je plav samo podnaslov.
- U HTML-u CSS zadnji stupac tablice uvijek poravnava desno. U PDF-u i DOCX-u to vrijedi samo kad Markdown ne zadaje poravnanje.
- DOCX: font je Aptos (u PDF-u Helvetica Neue). Podebljani tekst nije tamnoplav, oznake popisa nisu plave, a autori i datum su u zasebnim recima. Word te stvari ne može zadati stilom, nego samo izravnim oblikovanjem.
- DOCX: tablica unutar istaknutog bloka nema pozadinu bloka.

## Rješavanje problema

| Poruka ili simptom | Uzrok i rješenje |
|---|---|
| `File 'nešto.sty' not found` | BasicTeX nema taj LaTeX paket. Instaliraj ga: `sudo tlmgr install nešto`. |
| `Package babel Error: Unknown option 'croatian'` | Pandoc je pokrenut bez filtra `mdx.lua`. Dodaj `--lua-filter=…/mdx.lua`. |
| `cannot produce pdf output from pdf` | Pandoc je dobio `--to=pdf` (Obsidian plugin, VS Code) i punu putanju do xelatexa. U Obsidianu upiši `--pdf-engine=xelatex`, a u VS Codeu dodaj `--to=latex`. |
| Word ne može otvoriti DOCX izvezen iz Obsidiana | Među dodatnim argumentima plugina je `--template=…/template.html` (ili drugi argument samo za HTML). Ukloni ga; vidi [Izvoz iz Obsidiana](#izvoz-iz-obsidiana). |
| `xelatex nije dostupan` | LaTeX nije instaliran ili nije u PATH-u. Provjeri `which xelatex`; uobičajena putanja je `/Library/TeX/texbin/xelatex`. |
| SVG slika nedostaje | Nema `rsvg-convert`: `brew install librsvg`. |
| Slika nedostaje (iz Obsidiana) | Dodaj `--resource-path=` s mapom slika ili upotrijebi `![opis](slika.png)` umjesto `![[slika.png]]`. |
| HTML izvoz javlja grešku s MathJaxom | Za HTML izvoz potreban je internet jer se MathJax preuzima i ugrađuje u datoteku. |
| DOCX nema naš izgled | Pandoc je pokrenut bez `--reference-doc=…/styles/gartner/reference.docx`. |
| `Nema stila 'x'` | U `styles/` nema mape tog imena. `mdx -l` ispisuje postojeće stilove. |
| `Stil x nema izlaz docx` | Stilu nedostaje datoteka za taj format (vidi [Stilovi](#stilovi)). Za DOCX pokreni `python3 make-reference-docx.py x`. |
| `Missing character: There is no → …` | Znak nema ni Menlo (npr. emoji). Za ostale znakove filter to rješava sam; ako se poruka javlja za strelice ili kvačice, Pandoc nije pokrenut s `mdx.lua`. |
| Mermaid dijagram u PDF-u ili DOCX-u je prikazan kao kod | Nema mermaid-cli. Instaliraj ga (vidi [Preduvjeti](#preduvjeti)). Poruka `Mermaid dijagram nije iscrtan` znači grešku u samom dijagramu; ispod nje je Mermaidov opis greške. |
| Mermaid dijagram u HTML-u je prikazan kao tekst | HTML je otvoren u pregledniku s isključenim JavaScriptom, ili je izvezen bez filtra `mdx.lua`. |
| `File 'framed.sty' not found` | `highlight.theme` stila ima `background-color`. Postavi ga na `null` ili instaliraj paket: `sudo tlmgr install framed`. |
| Obsidian ili VS Code ne nalazi `gartner.lua` | Datoteke su premještene (vidi Povijest promjena). Putanje u postavkama promijeni na `mdx.lua` i `styles/gartner/…`. |
| Greška u formuli (`Undefined control sequence`) | LaTeX ne poznaje naredbu u formuli. `mdx` ispiše redak s greškom i nastavi s ostalim bilješkama. |
| `command not found: mdx` | Nema aliasa ili poveznice u `~/.local/bin`. Pokreni `~/dotfiles/mdx/setup.sh` i otvori novi Terminal. Vidi [Instalacija](#instalacija). |
| `File 'environ.sty' not found` (ili drugi `.sty` uz `tcolorbox`) | `tcolorbox` je instaliran bez svojih ovisnosti. Pokreni `~/dotfiles/mdx/setup.sh`, koji instalira i `environ`, `trimspaces`, `pdfcol`, `tikzfill` i `pgf`. |
| `Zadano je više formata` | U pozivu su dvije riječi formata, npr. `pdf` i `docx`. Bilješku s takvim imenom zadaj s nastavkom `.md`. |

## Što nije isprobano

- Instalacija na novom računalu. Popis LaTeX paketa u `setup.sh` izveden je iz datoteka koje xelatex učitava pri izvozu svih stilova, bez paketa koje BasicTeX ima od početka; na ovom računalu `setup.sh` prolazi, ali na čistom BasicTeX-u nije isproban. Ako paket nedostaje, probni izvoz na kraju `setup.sh` javlja koji stil ne radi.
- Izvoz unutar same aplikacije VS Code. Isprobani su isti Pandoc pozivi iz Terminala.
- Izvoz iz Obsidiana nakon ispravka argumenata. Simuliran je točan poziv plugina (iz njegova koda), s ograničenim PATH-om kakav ima Obsidian; PDF i DOCX su ispravni.
- DOCX stilova mckinsey, swiss, latte, editorial, nord i notheme u Wordu; pregledani su PDF i HTML.
- DOCX u stilu obsidianite u Wordu; provjereni su fontovi i boje stilova u samoj datoteci, a PDF i HTML su pregledani.
- DOCX u stilu tokyo u samom Wordu. Pregledan je samo u Quick Looku (boje teksta i naslova); Quick Look ne prikazuje stilove tablica ni formule, pa njih treba provjeriti u Wordu.

## Povijest promjena

**29. 12. 2026. (stil fipu)**

- Novi stil `fipu`: memorandum Fakulteta informatike u Puli za službene dopise i izvještaje. Isproban u PDF-u, HTML-u i DOCX-u (Word).

**14. 12. 2026. (bijele stranice)**

- Svi stilovi imaju bijelu stranicu, da se mogu ispisati. tokyo, nord i obsidianite su svijetle inačice svojih tema (naglasne boje su zadržane, a gdje su tekst, potamnjene); latte i editorial su izgubili obojenu pozadinu stranice. Promijenjeni su `style.css`, `style.tex`, `docx.json` (bez `page_bg`), `reference.docx`, `highlight.theme` i `mermaid.json`.
- obsidianite: kod u bojama Alucard (svijetla inačica Dracule); u Mermaid dijagramima font je `-apple-system` umjesto „SF Pro Text”, pa tekst bilješke u dijagramu slijeda više ne izlazi iz okvira.
- Mermaid je provjeren u svih devet stilova u PDF-u, DOCX-u i HTML-u (mermaid-cli 12.2).

**9. 12. 2026. (stil course)**

- Novi stil `course`: tema kolegija FIPU (fipu-ITM, fipu-MIS, fipu-UPP), s bojama, fontovima i komponentama iz njihovih tema za slajdove, HTML poglavlja i PDF skriptu. Isproban na [primjer.md](primjer.md) u PDF-u i HTML-u (pregledano) i DOCX-u (Quick Look); PDF i bez Intera i JetBrains Mona (Helvetica Neue i Menlo).
- Brewfile: dodani `font-inter` i `font-jetbrains-mono`.

**8. 12. 2026. (stil obsidianite)**

- Novi stil `obsidianite`: tamna stranica i boje teme Obsidianite (Benny Guo, MIT) kakve su u Obsidianu, fontovi SF Pro i SF Mono u PDF-u i HTML-u, Aptos u Wordu, kod u Dracula bojama. Isproban na [primjer.md](primjer.md) u sva tri formata.

**8. 12. 2026. (dotfiles)**

- Projekt je premješten iz `~/Documents/FIPU/pandoc-gartner-template` u `~/dotfiles/mdx`. Alias, poveznica `~/.local/bin/mdx`, VS Code (`settings.json`) i Obsidian (`data.json` plugina) pokazuju na novu lokaciju; stare postavke spremljene su uz njih s nastavkom `.bak-mdx-dotfiles`.
- Novi [setup.sh](setup.sh) postavlja `mdx` na novom računalu: poveznica, provjera alata, LaTeX paketi (i `tcolorbox`), probni izvoz. Pokreće ga installer dotfilesa (komponenta „mdx (Pandoc styles)“).
- Brewfile: dodani `librsvg` i `mermaid-cli`. Mermaid-cli je sad iz Homebrewa umjesto iz npm-a; filter ga nalazi i bez Homebrewa u PATH-u (Obsidian).
- `tcolorbox` je instaliran: istaknuti blokovi, citati i kod u PDF-u svih stilova (osim notheme) imaju pozadinu i lijevu crtu i lome se preko stranica. Tekst u njima ima boju teksta stila (`coltext=mdxInk`), a ne crnu.

**8. 12. 2026. (više stilova, Mermaid, znakovi)**

- Novi stilovi: `mckinsey`, `swiss`, `latte` (Catppuccin Latte), `editorial`, `nord` i `notheme` (bez oblikovanja). Izrađeni su iz stila gartner s vlastitim bojama, fontovima, marginama i crtama.
- Preimenovani stilovi: `tokyo-night` → `tokyo`.
- Stil se može zadati u YAML zaglavlju bilješke (`mdx-style: nord`); to poštuju `mdx` (sva tri formata) i filter (PDF iz Obsidiana i VS Codea).
- Mermaid dijagrami: u HTML-u preko ugrađenog mermaid.js, u PDF-u i DOCX-u preko mermaid-cli; boje iz `mermaid.json` stila. `mdx` sad i za HTML pokreće filter `mdx.lua`.
- Mermaid je isproban s mermaid-cli 12.2 (PDF u stilovima swiss i nord, DOCX u stilu swiss, HTML u stilu nord). Verzija 12 nema opciju `--pdfFit`; PDF sama prilagođava veličini dijagrama.
- PDF: znakove kojih nema u fontu teksta (→ ✓ ★ ⚠ ☐ …) filter piše fontom Menlo, umjesto da ih xelatex izostavi.
- Ispravljeno: znak koji u UTF-8 završava bajtom A0 (npr. ⚠) na kraju ćelije tablice gubio je zadnji bajt i u PDF-u se pojavljivao kao „�“. Uzrok je Lua uzorak `%s`, koji na macOS-u taj bajt smatra razmakom.
- `make-reference-docx.py` ima nove neobavezne ključeve u `docx.json` (font naslova, margine, prored, debljine crta, boje H2, H3, poveznica i redaka tablice). Stil tokyo u Wordu sad ima iste boje naslova i poveznica kao u PDF-u.
- Izgled stila gartner nije promijenjen (PDF i HTML `primjer.md` provjereni su usporedbom).

**8. 12. 2026. (stilovi)**

- Više stilova: svaki je mapa u `styles/` (`style.tex`, `style.css`, `reference.docx`, `docx.json`, neobavezno `highlight.theme`). Stil se bira riječju (`mdx tokyo-night test.md`), opcijom `-s` ili varijablom `MDX_STYLE`; `mdx -l` ih ispisuje.
- Novi stil `tokyo-night` (tamna stranica, boje teme Tokyo Night, obojen kod).
- Premještene datoteke: `gartner.tex` → `styles/gartner/style.tex`, `style.css` → `styles/gartner/style.css`, `gartner-reference.docx` → `styles/gartner/reference.docx`, `gartner.lua` → `mdx.lua`. Putanje u VS Codeu (`settings.json`) i Obsidianu (`data.json` plugina) su ažurirane; stare postavke spremljene su uz njih s nastavkom `.bak-mdx-styles`.
- Zajednički LaTeX nazivi preimenovani su iz `fipu…` u `mdx…` (`mdxcallout`, `mdxcode`, `\mdxHeadCell`, …), a filter boje uzima po ulozi (`mdxHeadBg`, `mdxStripe`, `mdxAccent`, `mdxMuted`).
- Opcija `-s` sad bira stil; drugu LaTeX datoteku zadaje nova opcija `--tex`. Metapodatak `gartner-style` zamijenjen je s `mdx-tex`.
- `make-reference-docx.py` čita vrijednosti iz `docx.json` stila i izrađuje `reference.docx` za jedan ili sve stilove.
- Izgled stila gartner nije promijenjen: PDF `primjer.md` podudara se s prijašnjim piksel po piksel (preko `mdx` i preko poziva kakav šalje Obsidian), HTML je jednak bajt po bajt, a DOCX se razlikuje samo u vremenu izrade.

**8. 12. 2026. (`mdx`)**

- Skripta `md-to-pdf.sh` zamijenjena je naredbom `mdx` (alias u `~/dotfiles/zsh/zshrc` i poveznica u `~/.local/bin`): `mdx BILJEŠKA.md [pdf|docx|html]`.
- Izlaz se po zadanom sprema na Desktop; `--here` sprema uz bilješku (ranije zadano), `-o` u zadanu mapu.
- Format se zadaje riječju (`pdf`, `docx`, `html`); opcije `--html` i `--docx` i dalje rade.
- Nastavak `.md` može se izostaviti.
- Uklonjen je oblik poziva s izlaznom datotekom (`BILJEŠKA.md IZLAZ.pdf`); umjesto njega koristi `-o`.

**8. 12. 2026. (Obsidian)**

- Ispravljen DOCX izvoz iz Obsidiana: u pluginu su ostali stari argumenti iz WeasyPrint faze (`--template=…/template.html`, `--css`, …), pa je Pandoc HTML predložak primijenio i na DOCX. Argumenti plugina zamijenjeni su s tri nova (stara vrijednost spremljena je kao sigurnosna kopija).
- Za Obsidian `--pdf-engine=xelatex` (kratko ime), jer plugin sam predaje `--to pdf`.
- `gartner.lua`: SVG slike rade i kad `rsvg-convert` nije u PATH-u (Obsidian iz Docka). Za DOCX filter tada sam izrađuje PNG.

**8. 12. 2026. (DOCX)**

- Novi izlaz: Word dokument (`--docx`) u Gartner stilu, preko referentnog dokumenta `gartner-reference.docx`, koji izrađuje `make-reference-docx.py`.
- `gartner.lua` sad obrađuje i DOCX (istaknuti blok, prijelom stranice, poravnanje zadnjeg stupca).
- Upute za Obsidian i VS Code dopunjene su argumentom `--reference-doc` odnosno postavkom `docxOptString`.
- Izgled DOCX-a provjeren je u Wordu i radi kako treba.

**8. 12. 2026.**

- PDF se više ne izrađuje preko HTML-a i Chromea, nego preko LaTeX-a (xelatex), uz nove datoteke `gartner.tex` i `gartner.lua`. Razlog: Chrome je formule (MathML) prikazivao nepotpuno (poravnanja, `cases`, matrice, decimalni zarez), a WeasyPrint ih nije prikazivao uopće.
- HTML formule iscrtava MathJax, ugrađen u datoteku; `template.html` je dopunjen mjestom za njega.
- Skripta: nova opcija `-s` za LaTeX stil i varijabla `PDF_ENGINE`; Chrome i `CHROME_BIN` više se ne koriste.
- Skripta: ispravljeno imenovanje izlaza za bilješku bez nastavka u mapi s točkom u nazivu (npr. `v1.2/biljeska` sad daje `v1.2/biljeska.pdf`, ranije `v1.pdf`).
- Upute za Obsidian (Pandoc Plugin) i VS Code (vscode-pandoc, profil `gartner`) prebačene su s WeasyPrinta na LaTeX. WeasyPrint više nije potreban.
- Dodani `primjer.md` i `primjer-graf.svg` za provjeru predloška.
- README: putanje ispravljene na stvarnu lokaciju predloška (`~/Documents/FIPU/pandoc-gartner-template`, ranije je pisalo da je u UNIPU vaultu).

## Datoteke predloška

- [mdx](mdx) je naredba za izvoz iz Terminala (poveznica u `~/.local/bin/mdx`).
- [styles/](styles/) sadrži stilove, svaki u svojoj mapi (vidi [Stilovi](#stilovi)): `style.tex`, `style.css`, `reference.docx`, `docx.json`, a po potrebi `highlight.theme` i `mermaid.json`. `style.tex` definira LaTeX stil PDF-a: boje, fontove, naslove, naslovni blok, podnožje, istaknute blokove i kod.
- [mdx.lua](mdx.lua) je Pandoc filter za PDF i DOCX, zajednički svim stilovima. Za PDF dodaje `style.tex` stila, piše tablice u našem stilu, pretvara `.callout`, citate i kod u odgovarajuća okruženja, SVG slike u PDF i obrađuje `.page-break`. Za DOCX postavlja stil istaknutog bloka, prijelome stranica i poravnanje zadnjeg stupca.
- `reference.docx` u mapi stila je Pandocov referentni dokument sa stilom za DOCX.
- [make-reference-docx.py](make-reference-docx.py) izrađuje `reference.docx` stilova iz njihovih `docx.json`.
- `style.css` u mapi stila definira stil HTML-a.
- [template.html](template.html) definira strukturu HTML dokumenta, zajedničku svim stilovima.
- [primjer.md](primjer.md) i [primjer-graf.svg](primjer-graf.svg) služe za provjeru predloška.
