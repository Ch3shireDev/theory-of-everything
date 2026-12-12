---
layout: default
title: "Rozdział 17: Próba — masy neutrin i przewaga materii"
permalink: /rozdzialy/neutrina/
---

> **🧪 Próba.** Werdykt na końcu.

Dwa problemy z rozdziału 7.6: **neutrina mają masę** (Model Standardowy
tego nie przewiduje) i **materii jest więcej niż antymaterii**. Pokażemy,
że jeden dodatek — prawe neutrina, przewidziane już w rozdziale 9.5 przez
anomalię $$\mathbb{Z}_{16}$$ — rozwiązuje oba.

## 17.1. Prawe neutrino otwiera nową symetrię lokalną

Pytanie: jakie **dodatkowe** lokalne symetrie $$U(1)'$$ (z ładunkami $$z$$
takimi samymi w każdej generacji) są dopuszczalne, tzn. wolne od anomalii
i zgodne z członami Yukawy SM? Warunki: $$[SU(3)]^2 z$$, $$[SU(2)]^2 z$$,
grawitacja$$\,\cdot z$$, $$z^3$$, $$Y^2 z$$, $$Y z^2$$ oraz $$z$$-niezmienniczość
członów Yukawy. Rozwiązanie symboliczne (skrypt
[`skrypty/dodatkowe_u1.py`](https://github.com/Ch3shireDev/theory-of-everything/blob/master/skrypty/dodatkowe_u1.py)):

| Zawartość | Dopuszczalne ładunki $$z$$ |
|---|---|
| generacja SM bez $$\nu^c$$ | tylko $$z \propto Y$$ — **żadnej nowej symetrii** |
| generacja SM z $$\nu^c$$ | $$z = \alpha\,Y + \beta\,(B - L)$$ — **dokładnie jedna nowa: $$B - L$$** |

(Sprawdzenie: dla $$B - L$$ wychodzi $$z_Q = \tfrac13$$, $$z_{u^c} = z_{d^c} = -\tfrac13$$,
$$z_L = -1$$, $$z_{e^c} = z_{\nu^c} = +1$$, $$z_H = 0$$.)

Czyli liczba barionowa minus leptonowa — w SM tylko przypadkowa symetria
globalna — może być **symetrią lokalną** (w duchu P5) wtedy i tylko wtedy,
gdy istnieją prawe neutrina. Dwa niezależne argumenty (anomalia $$\mathbb{Z}_{16}$$
i lokalność $$B-L$$) wskazują na to samo pole.

## 17.2. Mechanizm huśtawki: dlaczego neutrina są tak lekkie

$$\nu^c$$ jest singletem wszystkich grup SM, więc może mieć **masę Majorany**
$$M$$ niezwiązaną z Higgsem. Jeśli $$B-L$$ jest lokalna, $$M$$ powstaje, gdy
$$B-L$$ zostaje spontanicznie złamana przez pole $$\Phi$$ o ładunku
$$B - L = 2$$: $$M = y_N\langle\Phi\rangle$$. Razem z członem Yukawy
$$y\,L H \nu^c$$ (masa Diraca $$m_D = yv/\sqrt2$$) daje to macierz mas
$$\begin{pmatrix}0 & m_D\\ m_D & M\end{pmatrix}$$ o wartościach własnych

$$
m_\nu \approx \frac{m_D^2}{M} = \frac{y^2 v^2}{2M}, \qquad m_N \approx M .
$$

Im cięższe prawe neutrino, tym lżejsze lewe — „huśtawka”. Dla
$$m_\nu \approx 0{,}05$$ eV (z oscylacji atmosferycznych) i $$v = 246$$ GeV:

| Yukawa $$y$$ | jak u… | wymagane $$M$$ |
|---|---|---|
| 1 | kwarka top | $$6\cdot 10^{14}$$ GeV |
| 0,01 | taonu | $$6\cdot 10^{10}$$ GeV |
| $$3\cdot 10^{-6}$$ | elektronu | $$5\cdot 10^{3}$$ GeV |

Dla Yukawy „naturalnej” ($$y \sim 1$$) skala $$M \sim 10^{14}$$–$$10^{15}$$ GeV
leży blisko skali wielkiej unifikacji z rozdziału 7.5. **Maleńkie masy
neutrin to okno na fizykę przy ~$$10^{15}$$ GeV.**

## 17.3. Leptogeneza: skąd przewaga materii

(Fukugita i Yanagida 1986.) We wczesnym Wszechświecie ciężkie $$N$$ rozpadają
się na $$L + H$$ i $$\bar L + H^*$$. Jeśli Yukawy $$y$$ mają fazy łamiące CP, te
dwa kanały mają nieco różne prawdopodobieństwa — powstaje nadwyżka
leptonów. Procesy sfaleronowe Modelu Standardowego (nieperturbacyjne,
zachowują $$B - L$$, łamią $$B + L$$) przerabiają ją częściowo na nadwyżkę
barionów. Rzędy wielkości:

$$
\eta_B \sim 10^{-2}\,\varepsilon_{CP}\,\kappa ,
$$

gdzie $$\varepsilon_{CP}$$ — asymetria w jednym rozpadzie, $$\kappa \sim 0{,}01$$–$$0{,}1$$ —
wydajność. Obserwowane $$\eta_B \approx 6\cdot 10^{-10}$$ wymaga
$$\varepsilon_{CP} \sim 10^{-7}$$–$$10^{-6}$$, co jest naturalne dla
$$M_1 \gtrsim 10^{9}$$ GeV (ograniczenie Davidson–Ibarra). Pasuje do
okna z 17.2.

## 17.4. Co przewiduje ta próba

| Przewidywanie | Test |
|---|---|
| Neutrina są cząstkami **Majorany** (własnymi antycząstkami) | podwójny rozpad beta bez neutrin ($$0\nu\beta\beta$$): LEGEND, nEXO, KamLAND-Zen |
| Suma mas neutrin $$\gtrsim 0{,}06$$ eV | kosmologia (DESI, Euclid, CMB-S4) |
| Istnieje bozon $$Z'$$ lokalnej $$B-L$$ | LHC (rezonans w dwóch leptonach), jeśli skala $$B-L$$ jest niska; przy $$10^{14}$$ GeV niewidoczny |
| Fazy CP w sektorze neutrin | DUNE, Hyper-Kamiokande |

## 17.5. Werdykt

> **✅ (w ramach znanej fizyki).** Prawe neutrina + lokalna $$B-L$$ to
> rozszerzenie **wymuszone przez nasze zasady** (anomalia $$\mathbb{Z}_{16}$$,
> P5 dla $$B - L$$), które wyjaśnia małość mas neutrin i daje działający
> mechanizm przewagi materii. To nie jest nasz pomysł — to standardowy
> scenariusz — ale w naszej linii rozumowania **wynika** z zasad, a nie jest
> dodany ręcznie. Nieznane pozostają: skala $$M$$ i wartości Yukaw.
