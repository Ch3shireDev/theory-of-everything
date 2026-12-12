---
layout: default
title: "Rozdział 15: Próba — dlaczego SU(3)×SU(2)×U(1)?"
permalink: /rozdzialy/wybor-grupy/
---

> **Część III: próby rozwiązania otwartych problemów.** Każdy rozdział tej
> części to **🧪 próba**, z uczciwym werdyktem na końcu: ✅ (udało się w
> zadeklarowanych granicach), 🟡 (częściowo), ❌ (nie udało się).

W rozdziale 10 ustaliliśmy grupę i wyprowadziliśmy zawartość materii.
Teraz odwracamy pytanie: **czy ta sama zasada (spójność + minimalność)
wybiera też samą grupę?**

## 15.1. Najpierw korekta

Przygotowując ten skan, znalazłem błąd w rozdziale 10: pojedynczy dublet
$$SU(2)$$ z $$Y = 0$$ był traktowany jako pole, które może dostać masę „samo
z sobą”. To nieprawda — dublet $$SU(2)$$ jest reprezentacją
**pseudorzeczywistą**, a dla pojedynczego fermionu Weyla w takiej
reprezentacji człon masy znika tożsamościowo (z tego samego powodu
istnieje anomalia Wittena). Po poprawce okazało się, że istnieje egzotyczny
chiralny zbiór z 14 fermionami, mniejszy od Modelu Standardowego. Odpada
on dopiero po dodaniu warunku fizycznego: **każdy fermion musi móc dostać
masę od jednego pola Higgsa**. Rozdział 10 jest poprawiony i opisuje to
jawnie.

## 15.2. Kryteria

Dla grupy $$G$$ szukamy najmniejszego zbioru fermionów Weyla w
reprezentacjach fundamentalnych, który spełnia:

1. brak wszystkich anomalii perturbacyjnych + anomalii Wittena,
2. chiralność (żaden fermion nie może dostać masy bez Higgsa),
3. **ładunki wymierne** — grupa $$U(1)$$ jest zwarta, więc ładunki muszą być
   współmierne (inaczej nie byłoby kwantyzacji ładunku; w grawitacji
   kwantowej uważa się to za konieczne),
4. jeden skalar Higgsa (singlet koloru, w fundamentalnej reprezentacji
   grupy „słabej”), przez który każdy fermion dostaje masę,
5. każdy czynnik grupy działa nietrywialnie.

Grupy: $$SU(N_w)\times U(1)$$ (bez koloru) dla $$N_w = 2..5$$ oraz
$$SU(N_c)\times SU(N_w)\times U(1)$$ dla $$2 \le N_w \le N_c \le 5$$ — razem
14 grup. Do 6 multipletów. Ładunki **nie** są brane z siatki: układ
równań (anomalie + warunki Yukawy) jest rozwiązywany dokładnie w sympy.
Skrypt:
[`skrypty/skan_grup.py`](https://github.com/Ch3shireDev/theory-of-everything/blob/master/skrypty/skan_grup.py).

## 15.3. Wynik

| Grupa | Najmniejszy zbiór | Uwagi |
|---|---|---|
| $$\mathbf{SU(3)\times SU(2)\times U(1)}$$ | **15** | dokładnie generacja SM (w postaci sprzężonej) |
| $$SU(4)\times SU(2)\times U(1)$$ | 16 | $$(4,2,0)$$, $$(\bar 4,1,\pm\tfrac12)$$ — świat bez leptonów |
| $$SU(5)\times SU(2)\times U(1)$$ | 23 | analog SM z 5 kolorami |
| $$SU(2)\times U(1)$$, $$SU(3)\times U(1)$$, $$SU(4)\times U(1)$$, $$SU(5)\times U(1)$$ | brak | |
| $$SU(2)\times SU(2)\times U(1)$$ | brak | |
| $$SU(N_c)\times SU(N_w\ge 3)\times U(1)$$ (6 grup) | brak | |

Trzy wnioski:

> **Wniosek 15-A.** Spośród 14 badanych grup **globalnie najmniejszy**
> spójny świat z masywnymi fermionami ma grupę $$SU(3)\times SU(2)\times U(1)$$
> i zawartość jednej generacji Modelu Standardowego.

> **Wniosek 15-B.** **Bez koloru nie da się.** Żadna grupa „tylko
> elektrosłaba” $$SU(N_w)\times U(1)$$ nie ma rozwiązania. Leptony same w sobie
> są anomalne — oddziaływania silne są potrzebne, żeby świat z oddziaływaniami
> słabymi był spójny.

> **Wniosek 15-C.** Grupa słaba musi być $$SU(2)$$: dla $$SU(N_w \ge 3)$$
> nie ma rozwiązań w tej klasie.

## 15.4. Ciekawostka: zgodność z wielką unifikacją

Generacja SM to dokładnie $$\bar{\mathbf 5} + \mathbf{10}$$ grupy $$SU(5)$$
(Georgi–Glashow 1974), a z $$\nu^c$$ — spinor $$\mathbf{16}$$ grupy
$$SO(10)$$. Anomalia $$SU(5)$$ znosi się, bo $$A(\bar{\mathbf 5}) = -1$$ i
$$A(\mathbf{10}) = +1$$. Czyli zbiór wybrany przez minimalność jest
jednocześnie najprostszym zbiorem wielkiej unifikacji. Minimalność i
unifikacja nie są w konflikcie.

## 15.5. Werdykt

> **🟡 Częściowo.** W zadeklarowanej klasie (iloczyny $$SU\times SU\times U(1)$$
> z czynnikami do $$SU(5)$$, reprezentacje fundamentalne, do 6 multipletów)
> zasada „spójność + minimalność + masy przez Higgsa” **wybiera grupę
> Modelu Standardowego i jego zawartość materii**. Nie sprawdziliśmy:
> reprezentacji wyższych (np. sprzężonych, symetrycznych), grup
> wyjątkowych, więcej niż trzech czynników. Nie wiemy też, *dlaczego*
> przyroda miałaby być minimalna — to pozostaje postulatem P6′.
