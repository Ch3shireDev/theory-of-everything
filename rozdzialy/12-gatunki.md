---
layout: default
title: "Rozdział 12: Eksperyment — ile splątania daje każde pole?"
permalink: /rozdzialy/gatunki/
---

> **Status:** obliczenia nasze; wyniki jakościowe znane w literaturze
> (addytywność entropii splątania, łamanie prawa pola przez powierzchnię
> Fermiego — Wolf 2006, Gioev i Klich 2006). Oszacowanie w 12.4 to **🧪**.

W rozdziale 8 wyszło $$1/G = 4\hbar\,\eta$$, gdzie $$\eta$$ to gęstość
splątania próżni na jednostkę pola. Każde pole kwantowe ma swoje splątanie.
Pytania:

1. Czy wkłady różnych pól się **dodają**?
2. Czy **oddziaływanie** między polami to psuje?
3. Czy **każdy** rodzaj pola jest dobry jako „materiał na geometrię”?

Model: ta sama sieć $$40\times 40$$ co w rozdziale 9.3, obszar
$$\ell\times\ell$$, dopasowanie $$S = \eta\cdot\text{obwód} + c$$. Skrypt:
[`skrypty/gatunki.py`](https://github.com/Ch3shireDev/theory-of-everything/blob/master/skrypty/gatunki.py).

## 12.1. Różne rodzaje pól mają różne $$\eta$$

| Pole | Parametr masy | $$\eta$$ (na stałą sieci) |
|---|---|---|
| fermion | $$m = 0{,}5$$ | 0,312 |
| fermion | $$m = 1$$ | 0,221 |
| fermion | $$m = 2$$ | 0,133 |
| bozon (oscylatory) | $$\mu = 0{,}5$$ | 0,045 |
| bozon (oscylatory) | $$\mu = 1$$ | 0,025 |
| bozon (oscylatory) | $$\mu = 2$$ | 0,009 |

Wkład zależy od rodzaju pola i od jego masy w jednostkach sieci (cięższe
pola są mniej splątane — korelacje sięgają na odległość $$\sim 1/m$$).
Czyli: **$$G$$ zależy od całego spisu pól**, ich mas i spinów.

## 12.2. Wkłady się dodają — dopóki próżnia ma przerwę

Weźmy **dwa** identyczne gatunki fermionów ($$m = 1$$) i sprzężmy je
członem $$g\,(c_1^\dagger c_2 + \text{h.c.})$$ w każdym węźle:

| $$g$$ | $$\eta$$ dla dwóch gatunków | $$\eta / (2\eta_1)$$ | przerwa energetyczna |
|---|---|---|---|
| 0 | 0,441 | 1,000 | 2,0 |
| 0,3 | 0,441 | 1,000 | 1,4 |
| 1,0 | 0,690 | 1,56 | 0 (zamyka się) |
| 2,0 | 0,753 | 1,71 | ≈ 0 |

- Dla $$g = 0$$: dokładnie $$2\eta_1$$. **Niezależne pola dodają splątanie.**
- Dla $$g = 0{,}3$$: też dokładnie $$2\eta_1$$. Lokalne sprzężenie w jednym
  węźle to tylko zmiana bazy (obrót gatunków), a dopóki przerwa jest
  otwarta, stan podstawowy się nie zmienia. Splątania przez brzeg nie da się
  zmienić operacją lokalną.
- Dla $$g \ge 1$$ przerwa się **zamyka**, pojawia się **powierzchnia
  Fermiego** (metal). Wtedy „dopasowane $$\eta$$” traci sens:

| $$\ell$$ | 2 | 4 | 6 | 8 | 10 | 12 | 14 | 16 |
|---|---|---|---|---|---|---|---|---|
| $$S/\text{obwód}$$, $$g = 0{,}3$$ | 0,326 | 0,382 | 0,402 | 0,412 | 0,418 | 0,422 | 0,424 | 0,427 |
| $$S/\text{obwód}$$, $$g = 2$$ | 0,356 | 0,471 | 0,540 | 0,589 | 0,626 | 0,655 | 0,678 | 0,697 |

Dla $$g = 0{,}3$$ stosunek się nasyca (prawo pola). Dla $$g = 2$$ rośnie
bez końca, jak $$\ln\ell$$ — to znane **łamanie prawa pola**
$$S \sim \ell\ln\ell$$ przez powierzchnię Fermiego.

## 12.3. Wniosek: nie każda próżnia „produkuje” geometrię

> **Wniosek 12-A (🧪).** Wyprowadzenie Jacobsona wymaga prawa pola. Próżnia z
> powierzchnią Fermiego go nie spełnia, więc **nie może** być stanem, z
> którego wyłania się gładka geometria. W hipotezie H próżnia musi być albo
> z przerwą, albo „relatywistyczna” (bezmasowe wzbudzenia tylko w punktach,
> jak fotony i stożki Diraca — dla nich prawo pola zachodzi).

To ciekawe, bo jest to **warunek na fundamentalny stan**, który H musi
spełniać. Nasza prawdziwa próżnia go spełnia: Model Standardowy w próżni
nie ma powierzchni Fermiego.

## 12.4. Oszacowanie: czy Modelu Standardowego wystarczy na grawitację?

(🧪, rachunek rzędu wielkości, w stylu Sacharowa 1967.)

Jeśli $$G$$ pochodzi wyłącznie ze splątania pól materii, to

$$
\frac{1}{4\ell_P^2} = \sum_{\text{pola}} \eta_i \approx N\,\frac{c}{\varepsilon^2},
$$

gdzie $$\varepsilon$$ to odcięcie (najmniejsza długość), $$N$$ — liczba
stopni swobody, $$c$$ — typowy współczynnik na stopień swobody. Model
Standardowy ma $$N \approx 118$$ stopni swobody (28 bozonowych, 90
fermionowych). Dla pola skalarnego w 3D Srednicki dał $$c \approx 0{,}024$$;
nasze liczby z 2D (w innych jednostkach) sugerują, że fermiony mogą dawać
więcej, więc przyjmijmy przedział $$c \sim 0{,}02$$–$$0{,}3$$. Wtedy

$$
\frac{\varepsilon}{\ell_P} = \sqrt{4Nc} \approx 3 \text{ do } 12 .
$$

> **Wniosek 12-B (🧪).** Jeśli cała grawitacja pochodzi ze splątania pól
> Modelu Standardowego, to „ziarno” przestrzeni ma rozmiar **kilku do
> kilkunastu długości Plancka**. Nie wychodzi nic absurdalnego (np.
> $$10^{10}\ell_P$$ albo $$10^{-10}\ell_P$$) — hipoteza przechodzi ten test
> spójności rzędem wielkości.

> **⚠️ Zastrzeżenia.** (1) $$c$$ zależy od szczegółów odcięcia, więc to
> nie jest przewidywanie, tylko test spójności. (2) Pola cechowania mają
> dodatkowy, kontrowersyjny wkład brzegowy (tzw. człon kontaktowy Kabata,
> 1995), który może być ujemny. (3) Każde nowe ciężkie pole (np. z wielkiej
> unifikacji) dokłada się do sumy — wtedy $$\varepsilon/\ell_P$$ rośnie jak
> $$\sqrt{N}$$. To jest granica gatunków z 9.4.

## Co włożyliśmy, co dostaliśmy

> **Włożyliśmy:** sieciowe modele fermionów i bozonów, sprzężenie między
> gatunkami, liczbę stopni swobody SM.
>
> **Dostaliśmy:** addytywność splątania (więc $$1/G$$ to suma po polach),
> niezmienniczość $$\eta$$ względem lokalnych sprzężeń przy otwartej
> przerwie, warunek „próżnia bez powierzchni Fermiego” dla hipotezy H
> oraz test spójności: $$\varepsilon \sim$$ kilka–kilkanaście $$\ell_P$$.
