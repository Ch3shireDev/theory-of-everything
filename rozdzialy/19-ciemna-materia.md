---
layout: default
title: "Rozdział 19: Próba — silny problem CP i ciemna materia"
permalink: /rozdzialy/ciemna-materia/
---

> **🧪 Próba.** Werdykt na końcu.

Dwa problemy, które mogą mieć jedno rozwiązanie.

**Silny problem CP.** W QCD dozwolony jest człon
$$\theta\,\frac{g_s^2}{32\pi^2}G\tilde G$$, łamiący CP. Elektryczny moment
dipolowy neutronu ogranicza $$\lvert\theta\rvert < 10^{-10}$$. Parametr, który
mógłby być dowolny z przedziału $$[0, 2\pi)$$, jest zerem z dokładnością
$$10^{-10}$$ — to wygląda na dostrojenie.

**Ciemna materia.** Ok. 27% energii Wszechświata (5× więcej niż zwykłej
materii), widoczna tylko grawitacyjnie. Żadna cząstka SM się nie nadaje.

## 19.1. Opcja A: aksjon

(Peccei–Quinn 1977, Weinberg i Wilczek 1978.) Zamieniamy stałą $$\theta$$ na
**pole** $$a(x)/f_a$$. Efekty QCD wytwarzają dla niego potencjał z minimum
dokładnie w $$\theta_{\text{eff}} = 0$$ — CP zachowane **dynamicznie**, jak
kulka, która sama stacza się na dno. Kwant tego pola to **aksjon**, bardzo
lekki: $$m_a \approx 5{,}7\ \mu\text{eV}\cdot(10^{12}\ \text{GeV}/f_a)$$.

Bonus: we wczesnym Wszechświecie pole startuje z przypadkowego kąta
$$\theta_i$$ i zaczyna oscylować, gdy temperatura spadnie do ok. 1 GeV. Te
oscylacje to zimny gaz aksjonów — **idealny kandydat na ciemną materię**.
Żądając, żeby aksjony dawały całą ciemną materię ($$\Omega h^2 = 0{,}12$$),
dostajemy (skrypt
[`skrypty/aksjon.py`](https://github.com/Ch3shireDev/theory-of-everything/blob/master/skrypty/aksjon.py),
wzory przybliżone, dokładność ~2×):

| kąt początkowy $$\theta_i$$ | $$f_a$$ [GeV] | $$m_a$$ [μeV] |
|---|---|---|
| 0,5 | $$3{,}0\cdot 10^{12}$$ | 1,9 |
| 1,0 | $$9{,}0\cdot 10^{11}$$ | **6,3** |
| 2,0 | $$2{,}7\cdot 10^{11}$$ | 21 |
| 2,5 | $$1{,}9\cdot 10^{11}$$ | 31 |

Dla „typowego” $$\theta_i \sim 1$$: **$$m_a$$ rzędu kilku–kilkudziesięciu μeV**.
(Jeśli symetria PQ łamie się po inflacji, dochodzą aksjony ze strun
kosmicznych i przewidywanie przesuwa się w stronę ~25–500 μeV; ta liczba
jest dziś niepewna.) To zakres eksperymentów haloskopowych (ADMX, HAYSTAC,
MADMAX, ALPHA), które przeczesują go właśnie teraz.

**Problem dla nas:** $$f_a \sim 10^{11}$$–$$10^{12}$$ GeV to skala **znacznie
powyżej** ograniczenia $$\sim 10^7$$ GeV z rozdziału 18. W wariancie DFSZ
Higgs jest bezpośrednio sprzężony z polem PQ i dostaje poprawkę
$$\sim \lambda f_a^2$$. W wariancie KSVZ pośredniczą ciężkie kwarki o masie
$$\sim f_a$$, które przez pętle z gluonami też podnoszą $$m_H$$. Da się to
obejść tylko z ekstremalnie słabym sprzężeniem — co jest „technicznie
naturalne” najwyżej w części wariantów.

## 19.2. Opcja B: lekkie prawe neutrino

(Asaka–Shaposhnikov 2005, „νMSM”.) Prawe neutrina z rozdziału 17 już mamy.
Jeśli najlżejsze ma masę **kilku–kilkudziesięciu keV** i bardzo słabe
mieszanie z lewymi, jest stabilne dłużej niż wiek Wszechświata i może być
ciemną materią. Dwa pozostałe, ciężkie i prawie zdegenerowane, robią
leptogenezę rezonansową — **dokładnie wariant wymuszony w rozdziale 18**.

- **Zaleta:** zero nowych pól; wszystko na niskich skalach, zgodne z brakiem
  pustyni.
- **Wady:** (1) silny problem CP zostaje nierozwiązany; (2) wąski obszar
  parametrów, ściskany przez obserwacje rentgenowskie (rozpad $$N \to \nu\gamma$$
  daje linię X) i strukturę małych galaktyk.

## 19.3. Opcja C: CP jako symetria fundamentalna

Jeśli CP jest dokładną symetrią fundamentalnej teorii, łamaną spontanicznie
(mechanizm Nelsona–Barra, 1984), to $$\theta = 0$$ na starcie, a łamanie CP w
CKM pojawia się później tak, że $$\theta$$ pozostaje małe. W duchu H′
(dokładne symetrie na poziomie fundamentalnym) to naturalne. Wymaga jednak
dodatkowych ciężkich kwarków wektorowych i ma własne problemy z dokładnością
($$\theta$$ odtwarza się w pętlach).

## 19.4. Co z tego wynika

Nasze zasady **ciągną w dwie strony**:

- „rozwiąż silny problem CP dynamicznie” → aksjon → wysoka skala $$f_a$$,
- „brak hierarchii bez dostrajania” (rozdz. 18) → brak wysokich skal.

> **Wniosek 19-A (🧪).** Spójna wersja H′ z rozdziałem 18 to opcja **B+C**:
> ciemna materia = lekkie prawe neutrino (keV), $$\theta = 0$$ z
> fundamentalnej symetrii CP. Wersja z aksjonem wymaga osłabienia rozdziału
> 18. **Doświadczenie rozstrzygnie:** odkrycie aksjonu o masie μeV
> wykluczy wariant „bez wysokich skal”; linia X przy $$E = m_N/2$$ ~ keV
> wesprze opcję B.

## 19.5. Werdykt

> **🟡 Częściowo.** Mamy trzy znane mechanizmy, każdy rozwiązujący część
> problemu, i **nową informację**: w ramach naszych zasad aksjon jest w
> napięciu z rozwiązaniem problemu hierarchii z rozdziału 18. Nie potrafimy
> wybrać jednoznacznie; podajemy testy, które to zrobią.
