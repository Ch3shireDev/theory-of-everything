---
layout: default
title: "Rozdział 18: Próba — problem hierarchii"
permalink: /rozdzialy/hierarchia/
---

> **🧪 Próba.** Werdykt na końcu.

**Problem.** Masa bozonu Higgsa (125 GeV) jest $$10^{17}$$ razy mniejsza
od skali Plancka. W QFT masa skalara „lubi” być rzędu najcięższej skali, z
którą się sprzęga: poprawki kwantowe $$\delta m_H^2 \sim g^2\Lambda^2/(16\pi^2)$$.
Żeby wyszło 125 GeV, trzeba by dostroić parametry z dokładnością $$10^{-34}$$.

## 18.1. Przyroda już umie robić hierarchie: transmutacja wymiarowa

Proton jest $$10^{19}$$ razy lżejszy od masy Plancka i **nikt nie uważa
tego za problem**. Dlaczego? Bo skala QCD nie jest parametrem, tylko
powstaje z biegu stałej sprzężenia (rozdział 4.7). Sprzężenie rośnie w
stronę niskich energii i staje się silne przy

$$
\Lambda_{\text{QCD}} = \mu\,\exp\left(-\frac{2\pi}{b_0\,\alpha_s(\mu)}\right).
$$

Liczby (skrypt
[`skrypty/hierarchia.py`](https://github.com/Ch3shireDev/theory-of-everything/blob/master/skrypty/hierarchia.py),
jedna pętla):

| $$1/\alpha_s(M_P)$$ | $$\Lambda/M_P$$ |
|---|---|
| 40 | $$2{,}6\cdot 10^{-16}$$ |
| 45 | $$2{,}9\cdot 10^{-18}$$ |
| **52,5** (wartość z biegu od $$M_Z$$) | $$\mathbf{3{,}5\cdot 10^{-21}}$$ |
| 60 | $$4{,}1\cdot 10^{-24}$$ |

Sprzężenie rzędu $$1/50$$ — liczba zupełnie „zwyczajna” — daje hierarchię
$$10^{-21}$$ **bez żadnego dostrajania**. (Z $$\alpha_s(M_Z) = 0{,}118$$ i jedną
pętlą wychodzi $$\Lambda_{\text{QCD}} \approx 90$$ MeV, wobec ok. 200–300 MeV
z dokładniejszych rachunków — zgodność co do rzędu.)

## 18.2. Pomysł: Higgs też z transmutacji

Problem hierarchii istnieje tylko wtedy, gdy masa Higgsa jest
**parametrem wejściowym**. Hipoteza H′ (rozdział 13) mówi, że fundamentalna
teoria może mieć **dokładną symetrię konforemną** — a wtedy nie ma w niej
żadnych mas. Każda masa musi powstać tak jak $$\Lambda_{\text{QCD}}$$.

(Bardeen 1995): w teorii klasycznie konforemnej „kwadratowe rozbieżności”
$$\Lambda^2$$ są artefaktem regularyzacji — nie ma fizycznej skali $$\Lambda$$,
której mogłyby być proporcjonalne. Zostają tylko poprawki od **rzeczywiście
istniejących** ciężkich cząstek.

Mechanizm (Coleman–Weinberg): pole skalarne bez członu masowego dostaje
kwantowy potencjał

$$
V_{\text{eff}}(\phi) = \frac{\beta_\lambda}{4}\,\phi^4\left(\ln\frac{\phi^2}{\langle\phi\rangle^2} - \frac12\right),
$$

którego minimum $$\langle\phi\rangle$$ powstaje przez transmutację — jest
wykładniczo mniejsze od skali, przy której zadano sprzężenia.

W samym Modelu Standardowym to nie działa (kwark top jest za ciężki —
$$\beta_\lambda < 0$$). Ale rozdział 17 dał nam **lokalną $$B - L$$ z polem
$$\Phi$$**. To jest dokładnie znany „klasycznie konforemny model $$B - L$$”
(Iso, Okada, Orikasa 2009):

1. $$\Phi$$ łamie $$B - L$$ przez Colemana–Weinberga przy skali
   $$v_{B-L}$$, wykładniczo niższej od $$M_P$$,
2. sprzężenie $$\lambda_p\,\lvert H\rvert^2\lvert\Phi\rvert^2$$ przenosi tę skalę
   na Higgsa: $$m_H^2 \sim \lambda_p\,v_{B-L}^2$$,
3. $$\Phi$$ daje też masy prawym neutrinom: $$M = y_N v_{B-L}$$.

Jedna transmutacja → masa Higgsa, masy $$N$$, masa $$Z'$$.

## 18.3. Cena: nie wolno mieć bardzo ciężkich cząstek

Jeśli wszystkie masy pochodzą z transmutacji, to jedyne poprawki do
$$m_H^2$$ pochodzą od ciężkich cząstek sprzężonych z Higgsem. Najgroźniejsze
są prawe neutrina: $$\delta m_H^2 \sim y^2 M^2/(4\pi^2)$$. Z huśtawką
$$y^2 = 2m_\nu M/v^2$$ i żądaniem $$\delta m_H^2 \lesssim m_H^2$$:

$$
M \lesssim \left(\frac{4\pi^2 v^2 m_H^2}{2 m_\nu}\right)^{1/3} \approx 7\cdot 10^{6}\ \text{GeV}
$$

(ograniczenie Vissaniego 1998). Wnioski:

- **Nie ma „pustyni” aż do $$10^{15}$$ GeV.** Żadna wielka unifikacja przy
  $$10^{16}$$ GeV z cząstkami sprzężonymi z Higgsem. To zgadza się z
  rozdziałem 7.5: w samym SM stałe sprzężenia się **nie** spotykają.
- Leptogeneza musi zachodzić przy $$M \lesssim 10^7$$ GeV, czyli poniżej
  progu Davidson–Ibarra ($$10^9$$ GeV) — to możliwe tylko w wariancie
  **rezonansowym** (dwa prawie zdegenerowane $$N$$; Pilaftsis 1997).
- Skala $$B - L$$ jest **niska**: $$Z'$$ i $$N$$ mogą być w zasięgu
  akceleratorów.

## 18.4. Grawitacja

W H′ grawitacja jest emergentna, a $$G$$ pochodzi ze splątania pól
(rozdział 12) — sama nie wprowadza cząstki o masie $$M_P$$ sprzężonej z
Higgsem. Ale odcięcie $$\varepsilon \sim$$ kilka $$\ell_P$$ istnieje, i
nie wiemy, jak fizyka przy tym odcięciu sprzęga się z Higgsem. Jeśli
mikroskopowa teoria jest konforemna (H′), argument Bardeena przechodzi;
jeśli nie — problem wraca.

## 18.5. Werdykt

> **🟡 Częściowo.** Problem hierarchii **znika**, jeśli (a) fundamentalna
> teoria jest konforemna (spójne z H′), a (b) wszystkie masy powstają
> przez transmutację wymiarową — mechanizm, który przyroda już stosuje dla
> protonu. Model realizujący to już mamy z rozdziału 17 (konforemne $$B - L$$).
> **Cena i przewidywanie:** brak nowych cząstek sprzężonych z Higgsem
> powyżej ok. $$10^7$$ GeV, niska skala $$B - L$$, leptogeneza rezonansowa,
> brak wielkiej unifikacji przy $$10^{16}$$ GeV. **Nie rozwiązane:** jak
> zachowuje się fizyka przy odcięciu grawitacyjnym.
