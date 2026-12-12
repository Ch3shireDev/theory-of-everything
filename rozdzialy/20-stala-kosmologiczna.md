---
layout: default
title: "Rozdział 20: Próba — stała kosmologiczna i de Sitter"
permalink: /rozdzialy/stala-kosmologiczna/
---

> **🧪 Próba.** Werdykt na końcu.

Rozdział 8 usunął **naiwny** problem stałej kosmologicznej (energia próżni
nie wchodzi do równań Jacobsona), ale zostawił $$\Lambda$$ jako dowolną
stałą całkowania. Czy da się przewidzieć jej **wartość**?

## 20.1. Liczby

(Skrypt
[`skrypty/kosmologia.py`](https://github.com/Ch3shireDev/theory-of-everything/blob/master/skrypty/kosmologia.py);
$$H_0 = 67{,}4$$ km/s/Mpc, $$\Omega_\Lambda = 0{,}685$$, zredukowana masa
Plancka $$M_P = 2{,}435\cdot 10^{18}$$ GeV.)

| Wielkość | Wartość |
|---|---|
| $$\rho_\Lambda$$ | $$2{,}5\cdot 10^{-47}\ \text{GeV}^4 = (2{,}24\ \text{meV})^4$$ |
| $$M_P^4/\rho_\Lambda$$ (naiwne przewidywanie / pomiar) | $$1{,}4\cdot 10^{120}$$ |
| $$M_P^2 H_0^2/\rho_\Lambda$$ | **0,49** |
| entropia horyzontu de Sittera | $$3{,}3\cdot 10^{122}$$ |

Trzeci wiersz to wskazówka: $$\rho_\Lambda \approx 2\,M_P^2 H_0^2$$. Gęstość
ciemnej energii to **geometryczna średnia** między skalą Plancka a skalą
horyzontu: $$\rho_\Lambda^{1/4} \sim \sqrt{M_P H_0}$$. Dlaczego?

## 20.2. Pomysł holograficzny (Cohen, Kaplan, Nelson 1999)

W H′ liczba stopni swobody jest ograniczona przez pole brzegu (rozdział 8),
a nie przez objętość. CKN zauważyli konsekwencję dla zwykłej QFT: jeśli w
pudełku o rozmiarze $$L$$ mamy pola z odcięciem $$\Lambda_{UV}$$, to energia
próżni $$L^3\Lambda_{UV}^4$$ nie może przekroczyć masy czarnej dziury tego
rozmiaru, $$\sim L M_P^2$$, bo inaczej sama zapadłaby się w czarną dziurę. Stąd

$$
\Lambda_{UV}^4 \lesssim \frac{M_P^2}{L^2}.
$$

Jeśli wysycimy to ograniczenie i za $$L$$ weźmiemy rozmiar horyzontu
$$\sim 1/H$$, dostajemy $$\rho_{\text{vac}} \sim M_P^2 H^2$$ — **dokładnie
obserwowany rząd wielkości**, bez dostrajania. To jest to, czego brakowało
rozdziałowi 8: wartość wynika z holograficznego ograniczenia liczby stopni
swobody, które jest centralną ideą H′.

## 20.3. Cena: ciemna energia zmienia się w czasie

Jeśli $$\rho_{\text{DE}} \sim M_P^2/L^2$$, a $$L$$ to horyzont, to
$$\rho_{\text{DE}}$$ **ewoluuje** razem z horyzontem. Najprostszy spójny model
(Li 2004, $$L$$ = horyzont zdarzeń, $$\rho = 3c^2M_P^2/L^2$$) daje równanie

$$
\frac{d\Omega}{d\ln a} = \Omega(1-\Omega)\left(1 + \frac{2\sqrt\Omega}{c}\right),
\qquad w = -\frac13 - \frac{2\sqrt\Omega}{3c}.
$$

W parametryzacji $$w(a) = w_0 + w_a(1-a)$$:

| $$c$$ | $$w_0$$ | $$w_a$$ |
|---|---|---|
| 0,8 | −1,02 | **+0,33** |
| 1,0 | −0,89 | **+0,23** |
| 1,2 | −0,79 | **+0,17** |

Znak $$w_a$$ jest **zawsze dodatni** (w przeszłości $$w$$ było bliżej
$$-1/3$$).

## 20.4. Konfrontacja z danymi

Mamy teraz dwa warianty H′ i dane, które je rozróżniają:

| Wariant | $$w_0$$ | $$w_a$$ | Wartość $$\Lambda$$ |
|---|---|---|---|
| (i) $$\Lambda$$ = stała całkowania (Jacobson, rozdz. 8) | −1 | 0 | niewyjaśniona |
| (ii) holograficzna ciemna energia (Li) | −0,8…−1,0 | **> 0** | wyjaśniona co do rzędu |
| Wskazówki DESI DR2 (2025) + CMB + supernowe | ok. −0,7…−0,8 | **ok. −0,5…−1** | — |

Według połączonych danych DESI z 2025 r. preferowane jest $$w_0 > -1$$ i
$$w_a < 0$$ (z istotnością ok. 3–4σ, zależnie od zestawu supernowych).
Wariant (i) jest od tego odsunięty o tyle; **wariant (ii) ma przeciwny
znak $$w_a$$** niż preferowany przez dane. (Pełnego dopasowania do danych nie
robiliśmy — to porównanie jakościowe.)

> **Wniosek 20-A.** Holograficzne ograniczenie **wyjaśnia rząd wielkości**
> $$\Lambda$$, ale jego najprostsza dynamiczna realizacja przewiduje ewolucję
> ciemnej energii w przeciwną stronę niż sugerują obecne dane. Jeśli dane się
> potwierdzą, potrzebny jest trzeci mechanizm (np. pole skalarne lub
> oddziaływanie ciemnej energii z ciemną materią), którego nasze zasady nie
> wyznaczają.

## 20.5. Holografia de Sittera

Rozdział 13 zostawił problem: holografia jest udowodniona dla przestrzeni
anty-de Sittera, a nasz Wszechświat jest (prawie) de Sitterem. Co wiemy:

- Entropia horyzontu de Sittera jest skończona ($$3\cdot 10^{122}$$), co
  pasuje do skończenie wymiarowej przestrzeni Hilberta (Banks, Fischler) —
  zgodne z H′.
- Istnieją propozycje: holografia statycznej łaty (Susskind i in.),
  dS/CFT (Strominger 2001), ostatnio modele z podwójnie skalowanym SYK.
  Żadna nie jest kompletna.
- Hipoteza z „bagna” teorii strun (Obied, Ooguri, Spodyneiko, Vafa 2018)
  mówi, że **stabilna** przestrzeń de Sittera może w ogóle nie istnieć w
  grawitacji kwantowej — ciemna energia musiałaby wtedy ewoluować. To
  pasuje do wskazówek DESI, choć nie wyznacza znaku $$w_a$$.

Nie mamy tu własnego wyniku.

## 20.6. Werdykt

> **🟡 / ❌.** Rząd wielkości $$\Lambda$$ ($$\rho \sim M_P^2H_0^2$$) **wynika** z
> holograficznego ograniczenia stopni swobody — to jest prawdziwy zysk H′.
> Ale (1) najprostszy model dynamiczny ma przeciwny znak ewolucji niż
> wskazują dane, a (2) holografii de Sittera nie mamy. Najbliższe lata
> (DESI, Euclid, LSST) rozstrzygną, czy ciemna energia jest stała.
