---
layout: default
title: "Rozdział 10: Eksperyment — skąd taka materia?"
permalink: /rozdzialy/skan-anomalii/
---

> **Status:** obliczenia są nasze, ale ich wyniki **zgadzają się ze znaną
> literaturą** (minimalność generacji SM i warunek nieparzystej liczby
> kolorów są znane). Wartość tego rozdziału to sprawdzenie, a nie odkrycie.
> Interpretacja w ramach hipotezy H (sekcja 10.5) to **🧪**.

W rozdziale 5 tabela cząstek jednej generacji była wstawiona ręcznie.
W rozdziale 9.5 postawiliśmy wniosek H-1: jeśli Wszechświat jest zbudowany
z lokalnych stopni swobody, to zawartość materii musi być wolna od anomalii.
Pytanie tego rozdziału:

> **Ile z tabeli Modelu Standardowego da się wyprowadzić z samego żądania
> „chiralnie i bez anomalii”?**

## 10.1. Postawienie problemu

Ustalamy grupę $$SU(3)\times SU(2)\times U(1)$$ (wyborem grupy zajmiemy się
w 10.4). Szukamy zbiorów lewoskrętnych fermionów Weyla, w których każdy
fermion jest w jednej z najprostszych reprezentacji:

- względem $$SU(3)$$: singlet $$\mathbf 1$$, tryplet $$\mathbf 3$$ albo antytryplet $$\bar{\mathbf 3}$$,
- względem $$SU(2)$$: singlet $$\mathbf 1$$ albo dublet $$\mathbf 2$$,
- z dowolnym hiperładunkiem $$Y$$.

Warunki, które zbiór musi spełnić:

1. **Brak anomalii** (rozdział 5.7): $$[SU(3)]^3$$, $$[SU(3)]^2Y$$,
   $$[SU(2)]^2Y$$, $$Y^3$$, grawitacja$$^2\,Y$$.
2. **Brak anomalii Wittena** (globalnej anomalii $$SU(2)$$, Witten 1982):
   liczba dubletów $$SU(2)$$ (licząc kolory) musi być **parzysta**. To
   subtelna anomalia, której nie widać w sumach z punktu 1 — przy
   nieparzystej liczbie dubletów teoria jest po prostu niespójna.
3. **Chiralność**: żaden fermion nie ma w zbiorze „lustrzanego partnera”
   (sprzężonej reprezentacji z przeciwnym $$Y$$). Gdyby miał, para mogłaby
   dostać masę bez Higgsa — byłaby niewidoczna przy niskich energiach, tak
   jak w P6. Chiralność to warunek, żeby materia w ogóle *była* lekka.
4. **Nietrywialność**: wszystkie trzy grupy działają na coś, a $$Y \neq 0$$
   dla przynajmniej jednego pola.
5. **Masy przez Higgsa**: istnieje jeden dublet Higgsa, przez który
   *każdy* fermion może dostać masę (człon Yukawy). Bez tego niektóre
   naładowane fermiony byłyby bezmasowe, a takich w przyrodzie nie ma.

> **⚠️ Korekta (wprowadzona w rozdziale 15).** Pierwsza wersja tego rozdziału
> miała błąd w warunku 3: pojedynczy dublet $$(1, 2)$$ z $$Y = 0$$ był liczony
> jako „niechiralny”. W rzeczywistości jego masa jest **zabroniona**
> (reprezentacja pseudorzeczywista), więc jest chiralny. Po poprawce bez
> warunku 5 istnieje mniejszy, egzotyczny zbiór z 14 fermionami
> (sekcja 10.3). Warunek 5 go eliminuje. Wnioski poniżej są już poprawione.

## 10.2. Skan na siatce ładunków

Skrypt
[`skrypty/skan_anomalii.py`](https://github.com/Ch3shireDev/theory-of-everything/blob/master/skrypty/skan_anomalii.py)
przegląda wszystkie zbiory do 6 multipletów, z hiperładunkami
$$Y \in \{-2, -\tfrac{11}{6}, \dots, \tfrac{11}{6}, 2\}$$ (krok $$1/6$$), i
sprawdza warunki 1–5 w dokładnej arytmetyce całkowitej (warunek 5 —
opcja `--higgs`).

**Wynik.** Najmniejszy zbiór spełniający 1–5 ma **15 fermionów Weyla** i
jest **jedyny** (z dokładnością do sprzężenia wszystkich pól naraz i
przeskalowania $$Y$$):

| Pole | $$SU(3)$$ | $$SU(2)$$ | $$Y$$ (znaleziony) | $$Y$$ (po skalowaniu ×½) | w SM |
|---|---|---|---|---|---|
| 1 | 3 | 2 | $$1/3$$ | $$1/6$$ | $$Q$$ |
| 2 | $$\bar 3$$ | 1 | $$-4/3$$ | $$-2/3$$ | $$u^c$$ |
| 3 | $$\bar 3$$ | 1 | $$2/3$$ | $$1/3$$ | $$d^c$$ |
| 4 | 1 | 2 | $$-1$$ | $$-1/2$$ | $$L$$ |
| 5 | 1 | 1 | $$2$$ | $$1$$ | $$e^c$$ |

To jest **dokładnie jedna generacja Modelu Standardowego**. Komputer jej nie
znał — znalazł ją sam z warunków 1–5. Następne rozwiązania mają już
16 fermionów (np. warianty z dwoma naładowanymi singletami zamiast jednego).

## 10.3. A może mniejsze rozwiązanie ma „dziwne” ładunki?

Siatka $$1/6$$ mogła coś przeoczyć: może istnieje mniejszy zbiór, ale z
ładunkami typu $$1/7$$ albo $$\sqrt 2$$? Liczba fermionów zależy tylko od
*typów* multipletów, nie od $$Y$$. Skrypt
[`skrypty/skan_anomalii_ciagly.py`](https://github.com/Ch3shireDev/theory-of-everything/blob/master/skrypty/skan_anomalii_ciagly.py)
bierze każdy zestaw typów o mniej niż 15 fermionach, który przechodzi
warunki niezależne od $$Y$$ ([SU(3)]³, Witten, nietrywialność) — jest ich
9 — i rozwiązuje układ równań anomalii **symbolicznie, dla dowolnych
rzeczywistych $$Y$$**.

**Wynik:** 7 z 9 przypadków ma tylko rozwiązania niechiralne (pola łączą
się w pary lustrzane). Dwa przypadki (wzajemnie sprzężone, 14 fermionów)
są chiralne:

$$
(3, 2, 0),\quad (1, 2, 0),\quad (\bar 3, 1, +y),\quad (\bar 3, 1, -y).
$$

To dziwny świat: hiperładunek w ogóle nie działa na dublety, a dublet
„leptonowy” $$(1,2,0)$$ nie ma partnera-singletu, więc **nie może dostać
masy od Higgsa** — zostałby bezmasową naładowaną cząstką. Warunek 5 go
odrzuca (sprawdzone też w ogólniejszym skanie w rozdziale 15).

> **Wniosek 10-A.** W klasie reprezentacji z 10.1 (do 6 multipletów)
> generacja Modelu Standardowego to **jedyny najmniejszy** chiralny zbiór
> fermionów wolny od anomalii, w którym wszystkie fermiony mogą dostać masę
> od jednego dubletu Higgsa. Jej hiperładunki — a więc ładunki
> elektryczne $$+\tfrac23$$, $$-\tfrac13$$, $$-1$$, $$0$$ — są **wyznaczone**
> (z dokładnością do wspólnej skali, którą ustala $$Y_H = 1/2$$).

## 10.4. Dlaczego trzy kolory?

Zamieńmy $$SU(3)$$ na $$SU(N_c)$$ i weźmy tę samą strukturę
($$Q, u^c, d^c, L, e^c$$) z niewiadomymi ładunkami $$a, b, c, l, f$$.
Rozwiążmy warunki anomalii ręcznie:

- $$[SU(N_c)]^2Y$$: $$2a + b + c = 0$$,
- $$[SU(2)]^2Y$$: $$N_c\,a + l = 0$$, czyli $$l = -N_c a$$,
- grawitacja: $$2N_c a + N_c(b + c) + 2l + f = 0$$, czyli $$f = 2N_c a$$.

Podstawiamy $$b = -a + t$$, $$c = -a - t$$. Wtedy $$b^3 + c^3 = -2a^3 - 6at^2$$, a
warunek $$Y^3$$:

$$
2N_c a^3 + N_c(-2a^3 - 6at^2) + 2(-N_c a)^3 + (2N_c a)^3
= -6N_c a\,t^2 + 6N_c^3 a^3 = 0
\quad\Rightarrow\quad t = \pm N_c a .
$$

Normalizując $$l = Y_L = -\tfrac12$$ (czyli $$a = \frac{1}{2N_c}$$), ładunki
elektryczne $$Q = T_3 + Y$$ kwarków to

$$
Q_u = \frac12 + \frac{1}{2N_c}, \qquad Q_d = -\frac12 + \frac{1}{2N_c} .
$$

Dla $$N_c = 3$$: $$\tfrac23$$ i $$-\tfrac13$$ ✓. Barion z $$N_c$$ kwarków
($$\tfrac{N_c+1}{2}$$ kwarków $$u$$ i $$\tfrac{N_c-1}{2}$$ kwarków $$d$$) ma ładunek
dokładnie $$+1 = -Q_e$$ — **atomy są obojętne dla każdego $$N_c$$**.

Ale jest **anomalia Wittena**: dubletów jest $$N_c$$ (z $$Q$$) $$+ 1$$ (z $$L$$).
To musi być liczba parzysta, więc

$$
\boxed{\; N_c \text{ musi być nieparzyste} \;}
$$

$$N_c = 1$$ to brak oddziaływań silnych (i brak uwięzienia — $$U(1)$$ nie
uwięzia). Więc **$$N_c = 3$$ to najmniejsza liczba kolorów, dla której ta
struktura w ogóle działa.** Skan numeryczny potwierdza: dla $$N_c = 5$$
najmniejsze rozwiązanie to analog SM z 23 fermionami, a dla $$N_c = 4$$ i
$$6$$ analogu SM **nie ma** (najmniejsze rozwiązania to egzotyczne zbiory bez
leptonów).

> **Wniosek 10-B.** Minimalność + brak anomalii (w tym Wittena) wybiera
> $$N_c = 3$$ spośród struktur typu Modelu Standardowego.

## 10.5. Co to znaczy dla hipotezy H (🧪)

1. Wniosek H-1 z rozdziału 9 („materia musi być wolna od anomalii, bo świat
   jest zbudowany z lokalnych stopni swobody”) połączony z **zasadą
   minimalności** daje *całą tabelę jednej generacji*, łącznie z ładunkami
   ułamkowymi kwarków i $$N_c = 3$$, przy ustalonej grupie elektrosłabej.
2. Zostają trzy rzeczy, których ten rachunek **nie** wyjaśnia:
   - dlaczego grupa elektrosłaba to $$SU(2)\times U(1)$$ (założyliśmy),
   - dlaczego **trzy generacje** (anomalie znoszą się w każdej osobno, więc
     liczba generacji jest dowolna — to wynik negatywny),
   - czy jest prawe neutrino: pole $$(1,1,0)$$ jest „niewidzialne” dla
     anomalii z 10.1; tylko subtelna anomalia $$\mathbb{Z}_{16}$$ z 9.5 go
     wymaga.
3. Szczególnie ciekawe: **liczba generacji**. W SM jest dokładnie tyle
   generacji, ile trzeba, żeby istniało łamanie CP w macierzy CKM (co
   najmniej 3, Kobayashi–Maskawa). Jeśli asymetria materia–antymateria
   wymaga łamania CP, to „3” może być minimalnością innego rodzaju. Wpisujemy
   na listę zadań.

## Co włożyliśmy, co dostaliśmy

> **Włożyliśmy:** grupę $$SU(N_c)\times SU(2)\times U(1)$$, ograniczenie do
> reprezentacji fundamentalnych, warunki anomalii, chiralność, minimalność.
>
> **Dostaliśmy:** jedną generację Modelu Standardowego jako *jedyne*
> minimalne rozwiązanie (także przy dowolnych rzeczywistych ładunkach),
> kwantyzację ładunku z obojętnością atomów, oraz $$N_c = 3$$ jako
> najmniejszą działającą liczbę kolorów.
>
> **Nie dostaliśmy:** liczby generacji, wyboru grupy elektrosłabej.
