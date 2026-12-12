---
layout: default
title: "Rozdział 13: Problem Lorentza i rewizja hipotezy"
permalink: /rozdzialy/problem-lorentza/
---

> **Status:** analiza rzędu wielkości (nasza) oparta na znanych wynikach
> (Chadha–Nielsen 1983, Collins i in. 2004). **Wynik negatywny dla
> pierwotnej wersji H** i rewizja hipotezy — 🧪.

Rozdziały 10–12 wypadły dla hipotezy H dobrze. Ten rozdział jest o
największej przeszkodzie z listy 9.4, a rozdział 11 pokazał ją z nowej
strony: **wspólna geometria istnieje tylko wtedy, gdy wszystkie wzbudzenia
mają tę samą prędkość graniczną**. Jeśli elektrony mają $$v_e$$, a fotony
$$v_\gamma$$, to każde z nich widzi swój własny profil temperatury Unruha i
równania Jacobsona dają dwie różne metryki.

## 13.1. Jak dokładnie prędkości muszą być równe?

Eksperymenty mierzą względną różnicę $$\delta = (v_e - v_\gamma)/c$$ (i
podobne dla innych par cząstek). Gdyby elektrony mogły być szybsze od
światła, promieniowałyby w próżni (próżniowe promieniowanie Czerenkowa);
gdyby były wolniejsze, fotony wysokiej energii rozpadałyby się na pary.
Obserwacje elektronów i fotonów o energiach TeV (np. z Mgławicy Kraba)
ograniczają $$\lvert\delta\rvert$$ do poziomu **ok. $$10^{-15}$$ lub lepiej**, a w
niektórych sektorach (testy zegarów atomowych, neutrina) jeszcze mocniej.

Na sieci natomiast prędkość każdego wzbudzenia wynika z jego własnych
parametrów mikroskopowych (w rozdziale 11: $$v = 2t$$). Bez specjalnego
mechanizmu $$\delta \sim 1$$. Potrzebujemy więc mechanizmu, który zbija
$$\delta$$ o **15 rzędów wielkości**.

## 13.2. Czy oddziaływania same wyrównają prędkości?

Jest znany mechanizm (Chadha i Nielsen 1983): jeśli pola oddziałują, to
poprawki kwantowe „przeciągają” prędkości do wspólnej wartości. W
przybliżeniu jednopętlowym, dla sprzężenia bezwymiarowego $$g$$:

$$
\frac{d\delta}{d\ln\mu} = A\,g^2\,\delta ,
$$

gdzie $$A > 0$$ to liczba rzędu $$1/(4\pi)$$–$$1$$ zależna od teorii. Idąc od
skali odcięcia $$\Lambda$$ w dół do skali $$\mu$$, przy (w przybliżeniu) stałym
$$g$$:

$$
\delta(\mu) = \delta(\Lambda)\left(\frac{\mu}{\Lambda}\right)^{A g^2}
= \delta(\Lambda)\,e^{-A g^2\ln(\Lambda/\mu)} .
$$

To **potęgowe**, a nie wykładnicze tłumienie. Od skali Plancka do skali TeV
jest $$\ln(10^{19}/10^{3}) \approx 37$$ e-krotności. Ile daje tłumienie:

| $$A g^2$$ | przykład | tłumienie $$\delta(\text{TeV})/\delta(M_P)$$ |
|---|---|---|
| 0,001 | elektromagnetyzm ($$\alpha/4\pi$$) | 0,96 |
| 0,01 | | 0,69 |
| 0,1 | oddziaływania silne przy wysokich energiach | 0,025 |
| 0,5 | | $$10^{-8}$$ |
| 1 | silne sprzężenie przez całą drogę | $$10^{-16}$$ |

Żeby dostać $$10^{-15}$$, potrzeba $$A g^2 \approx 1$$ **przez całe 16 rzędów
wielkości energii**. Model Standardowy jest słabo sprzężony prawie wszędzie
(poza QCD poniżej 1 GeV), więc:

> **Wniosek 13-A (wynik negatywny).** Zwykła sieć z niezależnymi
> prędkościami wzbudzeń i słabymi oddziaływaniami **nie daje** symetrii
> Lorentza z wymaganą dokładnością. Pierwotna wersja H („świat = regularna
> sieć kubitów”) jest w tej postaci **wykluczona przez obserwacje**.

Co gorsza, Collins, Perez, Sudarsky, Urrutia i Vucetich (2004) pokazali
odwrotny efekt: łamanie Lorentza na skali Plancka przez pętle kwantowe
przenosi się na niskie energie **bez tłumienia** $$E/M_P$$. Nie można liczyć
na to, że „na pewno będzie małe, bo Planck jest daleko”.

## 13.3. Jakie są wyjścia?

| Opcja | Pomysł | Zalety | Wady |
|---|---|---|---|
| (a) **Silne oddziaływanie** | sektor silnie sprzężony w pobliżu punktu stałego daje szybsze zbieganie (Bednik, Pujolàs, Sibiryakov 2013) | zostaje sieć | wymaga specjalnego sektora; nie wiemy, czy wystarcza |
| (b) **Supersymetria** | supersymetria zabrania najgroźniejszych członów łamiących Lorentza (Groot Nibbelink, Pospelov 2005) | znany mechanizm | supersymetrii nie widać w LHC |
| (c) **Losowa ziarnistość** | punkty rozrzucone losowo (proces Poissona) nie wyróżniają żadnego układu — twierdzenie Bombelli, Henson, Sorkin 2009 (zbiory przyczynowe) | Lorentz dokładny mimo dyskretności | trudna, nielokalna dynamika |
| (d) **Lorentz od początku, przestrzeń holograficzna** | fundamentalny jest układ kwantowy z dokładną symetrią (np. konforemną), a grawitacja i dodatkowy wymiar wyłaniają się holograficznie (AdS/CFT, 8.7) | jedyny przypadek, gdzie emergentna grawitacja **na pewno działa** i jest unitarna | działa dla AdS, a nasz Wszechświat to raczej de Sitter ($$\Lambda > 0$$) |

## 13.4. Rewizja: hipoteza H′

Wybieramy opcję (d) jako główną linię, bo jest jedyną, w której cały
łańcuch „splątanie → geometria → grawitacja” jest **udowodniony** w
przynajmniej jednej klasie przykładów, i bo nie wymaga cudów z
prędkościami.

> **Hipoteza H′ (🧪).** Fundamentalny jest stan kwantowy (P1–P3) układu z
> **dokładną** symetrią czasoprzestrzenną (Lorentza lub konforemną) i
> lokalnością. Grawitacja i (co najmniej część) geometrii wyłaniają się z
> jego splątania (rozdział 8). Zawartość materii jest wyznaczona przez
> spójność kwantową (brak anomalii) i minimalność (rozdział 10).

Co się zmieniło względem H:

- **Wypada:** „świat to regularna sieć kubitów”. Ziarnistość (rozdział 12:
  $$\varepsilon \sim$$ kilka $$\ell_P$$) nie może być regularną siecią z
  wyróżnionym układem.
- **Zostaje:** prawo pola (rozdz. 9.3), BW i temperatura Unruha (rozdz. 11)
  — sprawdziliśmy je na sieci, ale wynikają też z ciągłej QFT z Lorentzem,
  gdzie są twierdzeniami.
- **Zostaje:** wnioski o materii (rozdz. 10) i addytywność splątania
  (rozdz. 12) — nie zależą od sieci.
- **Nowy problem:** holografia dla $$\Lambda > 0$$. Jest to czynnie badany
  kierunek (holografia de Sittera, „dS/CFT”, statyczne łaty), bez
  rozstrzygnięcia.

## 13.5. Ciekawostka: dlaczego to „dobry” wynik negatywny

W rozdziale 3 symetria Lorentza była **wyprowadzona** z elektromagnetyzmu
(stała prędkość fal). W H′ jest **założona** na poziomie fundamentalnym.
Wygląda to jak krok wstecz, ale jest uczciwsze: rozdział 3 też ją założył,
tylko w ukryciu — elektromagnetyzm w rozdziale 2 dostał postulat
„najprostszej dynamiki”, który przy żądaniu niezmienniczości obrotów nie
wyznaczał stosunku $$\varepsilon_0/\mu_0$$. To, że wszystkie pola mają *tę
samą* prędkość graniczną, jest faktem doświadczalnym, którego żadna znana
emergentna konstrukcja (poza (b)–(d)) nie wyjaśnia. H′ po prostu przyznaje,
że jest to symetria fundamentalna.

## Co włożyliśmy, co dostaliśmy

> **Włożyliśmy:** ograniczenia doświadczalne na łamanie Lorentza, jednopętlowy
> bieg różnicy prędkości, wynik z rozdziału 11 (geometria wymaga wspólnej
> prędkości).
>
> **Dostaliśmy:** **wykluczenie** naiwnej wersji H (regularna sieć) i
> rewizję do H′: dokładna symetria Lorentza/konforemna na poziomie
> fundamentalnym + emergentna (holograficzna) grawitacja. Nowy otwarty
> problem: holografia dla $$\Lambda > 0$$.
