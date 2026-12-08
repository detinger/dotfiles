---
title: Analiza financijskog plana internog projekta
subtitle: Ogledni dokument za provjeru predloška – formule, tablice, kod i slike
author:
  - Voditelj projekta
  - Projektni tim FIPU
date: 8. prosinca 2026.
lang: hr
---

# 1. Uvod

Ovaj dokument provjerava kako predložak prikazuje **podebljani**, *kurzivni* i ~~precrtani~~ tekst, `kod u retku`, eksponente (m^2^, 10^3^), indekse (H~2~O) i [poveznice](https://pandoc.org). Sadrži i fusnote[^1], definicijske liste, citate, formule i tablice različitih vrsta.

Voditelju je za trogodišnje razdoblje odobreno $S = 9\,000\ \text{€}$. U nastavku se za svaku kategoriju troška $k$ i godinu $t \in \{1, 2, 3\}$ planirani iznos označava s $c_{k,t}$, a utrošeni s $\hat{c}_{k,t}$.

[^1]: Fusnota se prikazuje na kraju dokumenta i može sadržavati formulu, npr. $\sum_k u_k \le 1$.

## 1.1. Pojmovi

Ciljani udio
:   Najveći dopušteni udio kategorije u ukupnim sredstvima, izražen kao $\bar{u}_k \in [0, 1]$.

Trogodišnje razdoblje
:   Razdoblje u kojem se sva sredstva istog voditelja prate zajedno, bez obzira na broj projekata.

Indeks izvršenja
:   Omjer utrošenih i planiranih sredstava, $I = \hat{C} / C$.

> Postoci su ciljani maksimalni udjeli za cijelo razdoblje.
> Oni nisu obvezni iznosi koje treba planirati ili potrošiti.
>
> — iz smjernica

# 2. Plan po kategorijama

## 2.1. Jednostavna tablica s poravnanjem

| Kategorija troška                  | 1. god. | 2. god. | 3. god. |  Ukupno |    Udio    |
|:-----------------------------------|--------:|--------:|--------:|--------:|:----------:|
| Istraživačka oprema i materijal    |   1.200 |     400 |     200 |   1.800 | 20,0 % |
| Putni troškovi i kotizacije        |     900 |   1.000 |     800 |   2.700 | 30,0 % |
| Objava rada, lektura i prijevod    |     500 |     400 |     300 |   1.200 | 13,3 % |
| Pristup bazama podataka            |     400 |     200 |     100 |     700 |  7,8 % |
| Organizacija radionice             |       0 |     200 |     200 |     400 |  4,4 % |
| **Ukupno planirano**               | **3.000** | **2.200** | **1.600** | **6.800** | **75,6 %** |

: Tablica 1. Planirani troškovi po kategorijama i godinama (iznosi u eurima)

## 2.2. Tablica s formulama

| Pokazatelj              | Formula                                              | Vrijednost |
|:------------------------|:-----------------------------------------------------|-----------:|
| Udio kategorije         | $u_k = \dfrac{1}{S}\sum_{t=1}^{3} c_{k,t}$           | do 0,35    |
| Ukupni plan             | $C = \sum_{k}\sum_{t} c_{k,t}$                       | 6.800 €    |
| Neraspoređeno           | $R = S - C$                                          | 2.200 €    |
| Indeks izvršenja        | $I = \hat{C} / C$                                    | 94,1 %     |
| Standardna devijacija   | $\sigma = \sqrt{\tfrac{1}{3}\sum_t (d_t - \bar{d})^2}$ | 249,4 €  |

: Tablica 2. Pokazatelji s formulama u ćelijama

## 2.3. Mrežna tablica s više redaka u ćeliji

+---------------------+------------------------------------------+----------------+
| Pravilo             | Uvjeti                                   | Najveći udio   |
+=====================+==========================================+================+
| Opće pravilo        | Vrijedi za sve kategorije troška.        | 35 %           |
+---------------------+------------------------------------------+----------------+
| Iznimka za putovanja| - u projektu sudjeluje barem jedan       | 70 %           |
|                     |   suradnik;                              |                |
|                     | - sredstva koriste barem dva člana tima; |                |
|                     | - iznos je ravnomjerno raspoređen.       |                |
+---------------------+------------------------------------------+----------------+
| Prijenos sredstava  | Kategorija u jednoj godini smije prijeći | ovisi o planu  |
|                     | 35 % godišnje dodjele ako se udio        |                |
|                     | uravnoteži tijekom razdoblja.            |                |
+---------------------+------------------------------------------+----------------+

: Tablica 3. Pravila raspodjele

## 2.4. Grafički prikaz

![Slika 1. Planirana i utrošena sredstva po godinama](primjer-graf.svg)

# 3. Matematički model

## 3.1. Udjeli i ograničenja

Udio kategorije $k$ u ukupnim sredstvima jest

$$
u_k = \frac{1}{S} \sum_{t=1}^{3} c_{k,t}, \qquad k = 1, \dots, K.
$$

Najveći dopušteni udio ovisi o tome je li riječ o putnim troškovima i jesu li ispunjeni uvjeti iznimke:

$$
\bar{u}_k =
\begin{cases}
0{,}70, & \text{ako je } k = \text{putovanja i } m \ge 2,\\[4pt]
0{,}35, & \text{inače,}
\end{cases}
$$

gdje je $m$ broj članova tima koji koriste sredstva. Plan je dopušten ako vrijedi

$$
\begin{aligned}
\sum_{t=1}^{3} c_{k,t} &\le \bar{u}_k \, S, && \forall k,\\
\sum_{k=1}^{K} \sum_{t=1}^{3} c_{k,t} &\le S,\\
c_{k,t} &\ge 0, && \forall k, t.
\end{aligned}
$$

Za putne troškove: $u_2 = \frac{2\,700}{9\,000} = 0{,}30 \le 0{,}35$, pa iznimka nije potrebna.

## 3.2. Matrični zapis

Planirani iznosi čine matricu $\mathbf{C} \in \mathbb{R}^{K \times 3}$, a godišnji zbrojevi dobivaju se množenjem s jediničnim vektorom:

$$
\mathbf{C} =
\begin{pmatrix}
1200 & 400 & 200\\
900 & 1000 & 800\\
500 & 400 & 300\\
400 & 200 & 100\\
0 & 200 & 200
\end{pmatrix},
\qquad
\mathbf{1}^{\top}\mathbf{C} =
\begin{pmatrix} 3000 & 2200 & 1600 \end{pmatrix}.
$$

Determinanta podmatrice prvih triju redaka razvijena po prvom retku:

$$
\begin{vmatrix}
1200 & 400 & 200\\
900 & 1000 & 800\\
500 & 400 & 300
\end{vmatrix}
= 1200 \cdot (-20\,000) - 400 \cdot (-130\,000) + 200 \cdot (-140\,000) = 0,
$$

pa su ti retci linearno zavisni.

## 3.3. Odstupanja od plana

Neka je $d_t = \hat{c}_t - c_t$ odstupanje u godini $t$. Iz slike 1 slijedi $d = (-400,\ 200,\ -200)$, pa je

$$
\bar{d} = \frac{1}{3}\sum_{t=1}^{3} d_t = -133{,}3\ \text{€},
\qquad
\sigma = \sqrt{\frac{1}{3}\sum_{t=1}^{3}\left(d_t - \bar{d}\right)^2} \approx 249{,}4\ \text{€}.
$$

Indeks izvršenja za cijelo razdoblje:

$$
I = \frac{\hat{C}}{C}
  = \frac{\overbrace{2\,600 + 2\,400 + 1\,400}^{\text{utrošeno}}}
         {\underbrace{3\,000 + 2\,200 + 1\,600}_{\text{planirano}}}
  = \frac{6\,400}{6\,800} \approx 94{,}1\,\%.
$$

## 3.4. Kontinuirani model potrošnje

Ako je brzina potrošnje $r(\tau)$ zadana u eurima po mjesecu, ukupni trošak do trenutka $T$ iznosi

$$
\hat{C}(T) = \int_{0}^{T} r(\tau)\, d\tau,
\qquad
r(\tau) = r_0\, e^{-\lambda \tau},
$$

pa je

$$
\hat{C}(T) = \frac{r_0}{\lambda}\left(1 - e^{-\lambda T}\right)
\quad\Longrightarrow\quad
\lim_{T \to \infty} \hat{C}(T) = \frac{r_0}{\lambda}.
$$

Uz $r_0 = 300$ €/mj. i $\lambda = 0{,}04$ granica je $7\,500$ €, što je manje od $S$.

## 3.5. Kombinatorika i vjerojatnost

Broj načina da se od $n = 6$ članova tima odaberu $m = 2$ putnika jest $\binom{6}{2} = \frac{6!}{2!\,4!} = 15$. Ako svaki član putuje neovisno s vjerojatnošću $p = 0{,}4$, vjerojatnost da putuju barem dvojica iznosi

$$
P(X \ge 2) = 1 - \sum_{j=0}^{1} \binom{6}{j} p^{j} (1-p)^{6-j}
           = 1 - 0{,}6^6 - 6 \cdot 0{,}4 \cdot 0{,}6^5 \approx 0{,}767.
$$

Ostali simboli za provjeru: $\alpha, \beta, \gamma, \Delta, \Omega$; $\|\mathbf{x}\|_2$; $\sqrt[3]{27} = 3$; $\prod_{i=1}^{n} (1 + g_i)$; $x \in \mathbb{N} \cup \{0\}$; $f: A \to B$; $a \ne b$, $a \approx b$, $a \gg b$.

::: {.callout}
### Napomena o iznimci

Iznimka od 70 % vrijedi samo za **putne troškove i kotizacije zajedno**. Za iznos $c$ i odobrena sredstva $S$ uvjet glasi $c \le 0{,}70\, S$.

| Uvjet                          | Ispunjen |
|:-------------------------------|:--------:|
| Barem jedan suradnik           | da       |
| Barem dva člana koriste sredstva | da     |
| Ravnomjerna raspodjela         | ne       |
:::

# 4. Provedba i izračun {.page-break}

## 4.1. Postupak

1. Prikupi planirane iznose po kategorijama.
2. Izračunaj udjele:
   a. zbroji iznose po kategoriji,
   b. podijeli zbroj s $S$,
   c. usporedi rezultat s $\bar{u}_k$.
3. Provjeri uvjete iznimke:
   - broj suradnika,
   - broj članova koji koriste sredstva,
   - raspodjelu iznosa među članovima.
4. Dostavi plan nadležnom tijelu.

Kontrolni popis:

- [x] tablica 1 je popunjena
- [x] udjeli su ispod ciljanih vrijednosti
- [ ] plan je odobren

## 4.2. Izračun u Pythonu

```python
S = 9_000
plan = {
    "oprema":     [1200,  400, 200],
    "putovanja":  [ 900, 1000, 800],
    "objava":     [ 500,  400, 300],
    "baze":       [ 400,  200, 100],
    "radionice":  [   0,  200, 200],
}

for kategorija, iznosi in plan.items():
    udio = sum(iznosi) / S
    status = "OK" if udio <= 0.35 else "PREKORAČENJE"
    print(f"{kategorija:<12} {udio:6.1%}  {status}")
```

## 4.3. Izvoz iz Terminala

```bash
mdx primjer.md         # PDF na Desktopu (LaTeX)
mdx primjer.md docx    # Word dokument na Desktopu
mdx primjer.md html    # samostalni HTML (MathJax)
pandoc primjer.md --pdf-engine=xelatex \
  --lua-filter=mdx.lua -o primjer.pdf
```

## 4.4. Zapis u JSON-u

```json
{
  "voditelj": "N. N.",
  "razdoblje": [2026, 2028],
  "odobreno": 9000,
  "iznimka_putovanja": false
}
```

## 4.5. Široka tablica

| Mjesec | Sij. | Velj. | Ožu. | Tra. | Svi. | Lip. | Srp. | Kol. | Ruj. | Lis. | Stu. | Pro. | Ukupno |
|:-------|-----:|------:|-----:|-----:|-----:|-----:|-----:|-----:|-----:|-----:|-----:|-----:|-------:|
| Plan   |  250 |   250 |  250 |  250 |  250 |  250 |  250 |  250 |  250 |  250 |  250 |  250 |  3.000 |
| Stvarno|  120 |   180 |  310 |  290 |  150 |  400 |    0 |   60 |  330 |  280 |  260 |  220 |  2.600 |

: Tablica 4. Mjesečna potrošnja u prvoj godini (€)

---

Dokument je izrađen kao primjer; iznosi su izmišljeni.
