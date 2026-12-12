---
layout: default
title: "Rozdział 16: Próba — dlaczego trzy generacje?"
permalink: /rozdzialy/liczba-generacji/
---

> **🧪 Próba.** Werdykt na końcu.

Anomalie znoszą się w każdej generacji osobno, więc rozdziały 10 i 15 nie
mówią nic o tym, **ile** jest generacji. Przyroda ma trzy. Spróbujmy
znaleźć zasadę, która to wymusza.

## 16.1. Ograniczenia z góry (fakty)

- **Szerokość bozonu Z** (LEP): liczba lekkich neutrin
  $$N_\nu = 2{,}984 \pm 0{,}008$$. Lekkich generacji jest dokładnie 3.
- **Asymptotyczna swoboda QCD** (rozdział 5.3) wymaga
  $$b_0 = 11 - \tfrac23 N_f > 0$$, czyli $$N_f \le 16$$ zapachów kwarków, czyli
  $$N_g \le 8$$ generacji. Gdyby było ich więcej, nie byłoby uwięzienia
  kwarków (przynajmniej nie w tej postaci) — ani protonów.

To daje $$1 \le N_g \le 8$$, ale nie wybiera trójki.

## 16.2. Pomysł: minimalna liczba generacji z łamaniem CP

Do istnienia materii (przewagi materii nad antymaterią) potrzebne jest
**łamanie symetrii CP** (warunki Sacharowa, 1967). Policzmy, ile
nieusuwalnych faz zespolonych — źródeł łamania CP — ma sektor kwarków z
$$N$$ generacjami.

Macierze Yukawy dla kwarków $$u$$ i $$d$$ to dwie dowolne zespolone macierze
$$N\times N$$: $$2\cdot 2N^2 = 4N^2$$ parametrów rzeczywistych. Część z nich
można usunąć, obracając pola: trzy niezależne obroty unitarne ($$Q$$, $$u^c$$,
$$d^c$$), każdy z $$N^2$$ parametrami, minus jedna wspólna faza (liczba
barionowa), której obroty nie ruszają. Zostaje

$$
4N^2 - (3N^2 - 1) = N^2 + 1
$$

fizycznych parametrów. Z nich $$2N$$ to masy, $$\tfrac12 N(N-1)$$ to kąty
mieszania (jak kąty obrotu w $$N$$ wymiarach), a reszta to **fazy**:

$$
N^2 + 1 - 2N - \tfrac12 N(N-1) = \tfrac12 (N-1)(N-2) .
$$

| $$N_g$$ | masy | kąty | fazy (łamanie CP) |
|---|---|---|---|
| 1 | 2 | 0 | 0 |
| 2 | 4 | 1 | **0** |
| 3 | 6 | 3 | **1** |
| 4 | 8 | 6 | 3 |

**Trzy to najmniejsza liczba generacji, przy której kwarki łamią CP**
(Kobayashi i Maskawa 1973 — przewidzieli trzecią generację, zanim ją
odkryto; Nobel 2008).

> **Wniosek 16-A (🧪).** Minimalność (P6′) + żądanie, żeby istniała
> materia (łamanie CP w sektorze kwarków), daje **dokładnie
> $$N_g = 3$$**.

## 16.3. Uczciwe zastrzeżenia

1. Łamanie CP w macierzy CKM jest **za słabe**, żeby samo wyprodukować
   obserwowaną asymetrię materii (o ok. 10 rzędów wielkości). Asymetria
   prawdopodobnie pochodzi skądinąd — np. z leptogenezy (rozdział 17).
2. Jeśli asymetria pochodzi z leptogenezy z neutrinami Majorany, to fazy
   łamiące CP w sektorze leptonów są już przy **dwóch** generacjach. Wtedy
   argument 16.2 słabnie: „materia istnieje” nie wymaga trzech generacji.
3. Argument ma charakter selekcji („wybieramy najmniejszy świat, w którym
   jest materia”), a nie wyprowadzenia z dynamiki.

## 16.4. Alternatywa: liczba generacji = liczba kolorów

W modelach z grupą słabą $$SU(3)_L$$ zamiast $$SU(2)_L$$ (tzw. modele 3-3-1,
Pisano–Pleitez, Frampton 1992) każda generacja *osobno* jest anomalna,
a anomalia $$[SU(3)_L]^3$$ znosi się tylko wtedy, gdy liczba generacji jest
wielokrotnością liczby kolorów. Leptony dają $$N_g$$ trypletów, a kwarki
(dwie generacje jako antytryplety, jedna jako tryplet) dają
$$3\cdot 1 - 3\cdot 2 = -3$$. Zatem $$N_g - 3 = 0$$. To piękny mechanizm, ale:

- rozdział 15 pokazał, że w najprostszej klasie $$SU(N_w\ge 3)$$ nie ma
  rozwiązań — modele 3-3-1 wymagają dodatkowych, egzotycznych fermionów i
  bardziej złożonego sektora Higgsa, czyli **nie są minimalne**,
- nie ma dla nich (jeszcze) śladów eksperymentalnych.

## 16.5. Werdykt

> **🟡 Częściowo.** Najmocniejszy argument, jaki mamy: **3 to najmniejsza
> liczba generacji, przy której kwarki łamią CP** (16.2). Jest to argument
> selekcyjny, a nie dynamiczny, i słabnie, jeśli materia pochodzi z
> leptogenezy. Mechanizm „$$N_g = N_c$$” (16.4) jest elegancki, ale kłóci się
> z minimalnością z rozdziału 15. **Dynamicznego wyjaśnienia liczby
> generacji nie mamy.**
