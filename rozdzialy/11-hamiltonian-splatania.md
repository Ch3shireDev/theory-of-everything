---
layout: default
title: "Rozdział 11: Eksperyment — temperatura Unruha na sieci"
permalink: /rozdzialy/hamiltonian-splatania/
---

> **Status:** obliczenie nasze, wynik zgodny z literaturą (Peschel, Eisler
> i in. badali hamiltoniany splątania łańcuchów fermionowych). Znaczenie dla
> hipotezy H to **🧪**.

Wyprowadzenie Jacobsona (rozdział 8) stało na dwóch nogach:

1. prawo pola dla entropii splątania — sprawdzone w rozdziale 9.3,
2. **twierdzenie Bisognano–Wichmanna**: próżnia ograniczona do połowy
   przestrzeni jest stanem termicznym względem generatora boostów, z
   „temperaturą” rosnącą liniowo do brzegu. Z tego wyszła temperatura
   Unruha.

Twierdzenie BW udowodniono dla relatywistycznych teorii pola w ciągłej
czasoprzestrzeni. Ale w hipotezie H fundamentalna jest **sieć** stopni
swobody, a Lorentz jest tylko przybliżeniem. Czy BW przeżywa na sieci?

## 11.1. Co dokładnie sprawdzamy

Macierz gęstości obszaru $$A$$ zawsze można zapisać jako

$$
\rho_A = \frac{1}{Z}e^{-K_A},
$$

gdzie $$K_A$$ to **hamiltonian splątania** (modularny). Dla dowolnego stanu
$$K_A$$ jest skomplikowanym, nielokalnym operatorem. BW twierdzi, że dla
próżni i połowy przestrzeni jest on **lokalny** i ma prostą postać:

$$
K_A = \int_A \beta(x)\,\mathcal{H}(x)\,dx, \qquad \beta(x) = \frac{2\pi x}{\hbar v},
$$

gdzie $$\mathcal{H}(x)$$ to gęstość energii, $$x$$ — odległość od brzegu,
$$v$$ — prędkość światła w danej teorii. Czyli: „temperatura”
$$T(x) = 1/\beta(x)$$ jest nieskończona przy brzegu i maleje jak $$1/x$$ —
to dokładnie temperatura Unruha obserwatora z przyspieszeniem $$a = v^2/x$$.

## 11.2. Model

Łańcuch $$2N = 120$$ węzłów z fermionami, przeskok $$t = 1$$ między
sąsiadami, potencjał naprzemienny $$\pm m$$ (masa). Przy półwypełnieniu
wzbudzenia o niskiej energii zachowują się jak relatywistyczne fermiony
Diraca w 1+1 wymiarach z „prędkością światła” $$v = 2t = 2$$ i masą $$m$$.
Obszar $$A$$ to lewa połowa.

Dla stanów gaussowskich (swobodne fermiony) hamiltonian splątania jest
kwadratowy, $$K_A = \sum_{ij} h_{ij}\,c_i^\dagger c_j$$, a macierz $$h$$ wynika
z macierzy korelacji: $$h = \ln\left[(1 - C)/C\right]$$ (Peschel 2003).
Wartości własne $$C$$ są wykładniczo bliskie 0 i 1, więc liczymy w
arytmetyce 60-cyfrowej. Skrypt:
[`skrypty/hamiltonian_splatania.py`](https://github.com/Ch3shireDev/theory-of-everything/blob/master/skrypty/hamiltonian_splatania.py).

Przewidywanie BW na sieci: hamiltonian łańcucha ma przeskoki $$-t$$ i
potencjał $$\pm m$$, więc powinno być

$$
h_{n,n+1} \approx -\beta(x)\,t = -\pi x, \qquad
h_{nn} \approx \beta(x)\,(\pm m) = \pm\pi x\, m .
$$

## 11.3. Wynik

![Lokalna odwrotna temperatura hamiltonianu splątania w funkcji odległości od cięcia]({{ '/assets/img/hamiltonian-splatania.svg' | relative_url }})

| $$x$$ (od cięcia) | $$-h_{n,n+1}$$ dla $$m=0$$ | BW: $$\pi x$$ | $$h_{nn}/(\pm m)$$ dla $$m=0{,}2$$ |
|---|---|---|---|
| 0,5 | — | 1,571 | 1,567 |
| 1 | 3,141 | 3,142 | — |
| 2 | 6,281 | 6,283 | — |
| 4 | 12,552 | 12,566 | — |
| 4,5 | — | 14,137 | 14,099 |
| 8 | 25,019 | 25,133 | — |
| 8,5 | — | 26,704 | 26,559 |

Nachylenie dopasowane do $$x \le 8$$: $$-3{,}126$$ ($$m = 0$$) i $$-3{,}133$$
($$m = 0{,}2$$), wobec $$-\pi = -3{,}1416$$. Zgodność do **0,5%**, a dla
najbliższych wiązań do 0,03%. Dalej od cięcia punkty lekko odchylają się w
dół — to efekt skończonego łańcucha (drugi brzeg jest w odległości 60).

Co ważne:

1. **Hamiltonian splątania jest lokalny.** W pasie 20 węzłów przy cięciu
   największy przeskok do sąsiada ma wartość ok. 58, a elementy dalsze
   ($$\lvert i - j\rvert = 2, \dots, 5$$) nie przekraczają 0,24 — poniżej
   0,5%. Dominuje struktura „taka sama jak hamiltonian, tylko pomnożona
   przez $$\beta(x)$$”.
2. **Ten sam profil $$\beta(x)$$ dla przeskoku i dla członu masowego.** To
   nie jest oczywiste: oznacza, że splątanie „widzi” pełną gęstość energii,
   a nie tylko jej część. Dokładnie tego potrzebował krok 2 wyprowadzenia
   Jacobsona (ciepło $$\delta Q$$ liczone z pełnego $$T_{ab}$$).
3. **Prędkość w $$\beta$$ to prędkość wzbudzeń sieci** ($$v = 2t$$), nie
   żadna zewnętrzna stała. Temperatura Unruha „wie”, jaka jest prędkość
   światła w danym materiale.

## 11.4. Wniosek dla H (🧪)

> **Wniosek 11-A.** Druga noga wyprowadzenia Jacobsona (BW / temperatura
> Unruha) **zachodzi w modelu sieciowym**, bez zakładania symetrii Lorentza
> na poziomie fundamentalnym — wystarcza, że wzbudzenia niskoenergetyczne
> są relatywistyczne.

Ale punkt 3 to ostrzeżenie: jeśli różne pola miałyby **różne** prędkości
$$v$$, to każde miałoby swój własny profil $$\beta(x)$$, swoją „temperaturę
Unruha” i — po wyprowadzeniu Jacobsona — **swoją własną geometrię**. Jedna
wspólna czasoprzestrzeń istnieje tylko wtedy, gdy wszystkie wzbudzenia mają
**tę samą** prędkość graniczną. To jest dokładnie problem Lorentza z 9.4,
teraz widziany od strony splątania. Zajmujemy się nim w rozdziale 13.

## Co włożyliśmy, co dostaliśmy

> **Włożyliśmy:** łańcuch fermionów (sieć, bez Lorentza), stan podstawowy,
> podział na pół.
>
> **Dostaliśmy:** hamiltonian splątania o postaci BW z dokładnością < 1%,
> ten sam profil temperatury dla wszystkich członów energii, oraz
> przeformułowanie problemu Lorentza: *wspólna geometria wymaga wspólnej
> prędkości granicznej*.
