---
layout: default
title: "Rozdział 7: Gdzie to się psuje"
permalink: /rozdzialy/gdzie-sie-psuje/
---

Po sześciu rozdziałach mamy wszystko, co widać w laboratorium i na niebie:
Model Standardowy (kwantowy) i ogólną teorię względności (klasyczną).
Ten rozdział jest inwentaryzacją: **co nie pasuje**. Na końcu zbieramy
wskazówki („tropy”), od których zaczną się poszukiwania w rozdziałach 8–9.

## 7.1. Skala Plancka

Z trzech stałych $$\hbar$$, $$c$$, $$G$$ da się złożyć dokładnie jedną masę,
jedną długość i jeden czas:

$$
M_P = \sqrt{\frac{\hbar c}{G}} \approx 2{,}2\cdot 10^{-8}\ \text{kg} \approx 1{,}2\cdot 10^{19}\ \text{GeV},
\qquad
\ell_P = \sqrt{\frac{\hbar G}{c^3}} \approx 1{,}6\cdot 10^{-35}\ \text{m} .
$$

To skala, na której efekty kwantowe i grawitacyjne są równie ważne: cząstka
o masie $$M_P$$ ma długość fali Comptona ($$\hbar/Mc$$) równą swojemu
promieniowi Schwarzschilda ($$2GM/c^2$$), z dokładnością do czynnika 2.
Najsilniejszy akcelerator (LHC, $$\sim 10^4$$ GeV) jest $$10^{15}$$ razy
poniżej.

## 7.2. Problem 1: grawitacji nie da się skwantować „tak samo”

Spróbujmy zrobić z grawitacją to, co z elektromagnetyzmem w rozdziale 4:
rozłożyć metrykę na płaskie tło i małe zaburzenie,
$$g_{\mu\nu} = \eta_{\mu\nu} + \kappa\,h_{\mu\nu}$$, $$\kappa = \sqrt{32\pi G}$$,
i skwantować $$h_{\mu\nu}$$. Kwant to **grawiton** (spin 2, bezmasowy).

Kłopot widać z analizy wymiarowej z rozdziału 4.6. W jednostkach naturalnych
$$[G] = [\text{masa}]^{-2}$$. Stała sprzężenia ma ujemny wymiar — grawitacja to
dokładnie taki „stłumiony” człon, o którym mówiliśmy. Efektywna siła
oddziaływania przy energii $$E$$ to $$G E^2 \sim (E/M_P)^2$$:

- przy niskich energiach jest śmiesznie mała (dlatego grawitacja jest tak
  słaba w świecie cząstek),
- przy $$E \sim M_P$$ dochodzi do 1 i rachunek zaburzeń się sypie.

Technicznie: na każdym kolejnym rzędzie rachunku pojawiają się nowe
nieskończoności, które wymagają nowych, niezależnych parametrów. Teoria jest
**nierenormalizowalna** (dla czystej grawitacji pokazane w rzędzie dwupętlowym:
Goroff i Sagnotti, 1986). Potrzebowalibyśmy nieskończenie wielu pomiarów,
żeby cokolwiek przewidzieć przy energiach Plancka.

> **✅ Ważne doprecyzowanie.** To *nie* znaczy, że „kwantowa grawitacja nie
> istnieje”. Przy energiach $$E \ll M_P$$ grawitacja kwantowa jako **teoria
> efektywna** działa świetnie i daje konkretne przewidywania, np. kwantową
> poprawkę do potencjału Newtona (Donoghue 1994; Bjerrum-Bohr, Donoghue, Holstein 2003):
>
> $$
> V(r) = -\frac{GMm}{r}\left[1 + 3\,\frac{G(M+m)}{rc^2} + \frac{41}{10\pi}\,\frac{G\hbar}{r^2c^3}\right].
> $$
>
> Problemem jest tylko to, co się dzieje **powyżej** $$M_P$$ — teoria
> efektywna nie wie, czym się „kończy”. To dokładnie jak z teorią Fermiego
> oddziaływań słabych, która psuła się przy 100 GeV, bo nie wiedziała o
> bozonach $$W$$ i $$Z$$.

## 7.3. Problem 2: czarne dziury mają entropię proporcjonalną do pola

Hawking (1974), łącząc QFT z rozdziału 4 i zakrzywioną czasoprzestrzeń z
rozdziału 6, pokazał, że czarna dziura promieniuje jak ciało doskonale czarne
o temperaturze

$$
T_H = \frac{\hbar c^3}{8\pi G M k_B} .
$$

Z termodynamiki ($$dE = T\,dS$$, $$E = Mc^2$$) wynika jej entropia
(Bekenstein–Hawking):

$$
\boxed{\; S_{BH} = \frac{k_B\,A}{4\,\ell_P^2} \;}
$$

gdzie $$A$$ to pole powierzchni horyzontu. Dwie zagadki:

1. **Pole, nie objętość.** W każdym zwykłym układzie entropia (liczba
   stanów) rośnie z objętością. Tu — z polem. To sugeruje, że liczba
   stopni swobody w obszarze przestrzeni jest ograniczona przez pole jego
   brzegu (**zasada holograficzna**, 't Hooft, Susskind).
2. **Paradoks informacji.** Promieniowanie Hawkinga jest termiczne. Jeśli
   czarna dziura wyparuje całkowicie, stan czysty przeszedłby w mieszany —
   to łamie unitarność (P2/P3, rozdział 1). Coś musi ustąpić.

## 7.4. Problem 3: energia próżni (stała kosmologiczna)

W rozdziale 4 każdy mod pola dał energię zerową $$\hbar\omega/2$$. Suma po
modach do skali odcięcia $$M$$ daje gęstość energii próżni rzędu $$M^4$$
(w jednostkach naturalnych). Grawitacja „widzi” każdą energię, więc ta
gęstość działa jak $$\Lambda$$. Porównanie:

- przewidywanie dla $$M = M_P$$: $$\rho_{\text{vac}} \sim (10^{19}\ \text{GeV})^4$$,
- pomiar (przyspieszanie ekspansji): $$\rho_\Lambda \approx (2{,}3\cdot 10^{-3}\ \text{eV})^4$$.

Rozbieżność $$\sim 10^{120}$$. Nawet przy odcięciu na skali LHC to $$10^{55}$$.
To najgorsze przewidywanie w historii fizyki.

## 7.5. Problem 4: czy oddziaływania się łączą?

W rozdziale 4.7 zobaczyliśmy, że stałe sprzężenia zależą od energii. Jeśli
$$SU(3)\times SU(2)\times U(1)$$ jest resztką jednej większej symetrii (tzw.
wielka unifikacja, GUT — np. $$SU(5)$$ albo $$SO(10)$$), to wszystkie trzy
stałe powinny się spotkać w jednym punkcie. Policzmy to (skrypt:
[`skrypty/biegnace_stale.py`](https://github.com/Ch3shireDev/theory-of-everything/blob/master/skrypty/biegnace_stale.py)):

![Bieg odwrotności trzech stałych sprzężenia w Modelu Standardowym i w MSSM]({{ '/assets/img/biegnace-stale.svg' | relative_url }})

Wartości startowe przy $$M_Z$$: $$1/\alpha_1 = 59{,}0$$, $$1/\alpha_2 = 29{,}6$$,
$$1/\alpha_3 = 8{,}5$$ ($$\alpha_1$$ w normalizacji GUT). Punkty przecięcia par
(rachunek jednopętlowy):

| Para | Model Standardowy | MSSM |
|---|---|---|
| $$\alpha_1 = \alpha_2$$ | $$1{,}0\cdot 10^{13}$$ GeV | $$1{,}0\cdot 10^{16}$$ GeV |
| $$\alpha_1 = \alpha_3$$ | $$2{,}4\cdot 10^{14}$$ GeV | $$1{,}5\cdot 10^{16}$$ GeV |
| $$\alpha_2 = \alpha_3$$ | $$9{,}7\cdot 10^{16}$$ GeV | $$2{,}5\cdot 10^{16}$$ GeV |

W samym Modelu Standardowym linie **prawie** się spotykają, ale nie w
jednym punkcie (trójkąt rozpięty na 4 rzędy wielkości). Po dodaniu
supersymetrii (MSSM) spotykają się w okolicy $$2\cdot 10^{16}$$ GeV z
dokładnością kilku procent. Ale supersymetrii **nie znaleziono** w LHC
do skali kilku TeV, a najprostsze GUT-y przewidują rozpad protonu, którego
też nie widać ($$\tau_p > 10^{34}$$ lat).

> **Wniosek uczciwy:** „prawie-spotkanie” w SM to wskazówka, ale nie dowód.
> Może to przypadek, a może brakuje nowych cząstek gdzieś po drodze.

## 7.6. Problem 5: rzeczy, których nie ma w żadnej teorii

- **Ciemna materia** — ok. 27% energii Wszechświata, widoczna tylko
  grawitacyjnie. Żadna cząstka SM się nie nadaje.
- **Ciemna energia** — ok. 68%, wygląda jak $$\Lambda$$ (patrz 7.4).
- **Masy neutrin** — są niezerowe (oscylacje), SM ich nie przewiduje.
- **Asymetria materia–antymateria** — SM daje jej za mało o wiele rzędów.
- **Problem hierarchii** — dlaczego $$m_H = 125$$ GeV, a nie $$\sim M_P$$,
  skoro poprawki kwantowe do masy skalara są rzędu skali odcięcia?
- **Silny problem CP** — dlaczego $$\theta_{\text{QCD}} < 10^{-10}$$?
- **Dlaczego 3 generacje, dlaczego takie grupy, skąd ~26 parametrów?**

## 7.7. Tropy — co mówią te problemy

Zbierzmy to, co wygląda na wskazówki od przyrody. Te punkty będą punktem
wyjścia dla rozdziałów 8 i 9.

1. **Grawitacja to „człon stłumiony”**, czyli prawdopodobnie *efektywny opis*
   czegoś głębszego — tak jak teoria Fermiego była efektywnym opisem
   wymiany bozonów $$W$$.
2. **Entropia czarnej dziury ∝ pole.** Stopnie swobody grawitacji „siedzą
   na brzegu”. Coś, co skaluje się z polem brzegu, a nie z objętością, to
   w QFT… **entropia splątania** (rozdział 8).
3. **Czarne dziury mają temperaturę i entropię.** Równania geometrii są
   jakoś związane z termodynamiką.
4. **Energia próżni nie grawituje tak, jak naiwnie powinna.** Może
   grawitacja „nie widzi” stałego przesunięcia energii?
5. **Brak anomalii wiąże kwarki z leptonami** (rozdział 5.7), a stałe
   sprzężenia prawie się łączą — może jest jeden warunek spójności, który
   wybiera zawartość materii.
6. **Unitarność (P2–P3) musi przetrwać** — paradoks informacji mówi, że to
   geometria, a nie mechanika kwantowa, ma ustąpić.

Tropy 1–4 i 6 wskazują w jednym kierunku: **czasoprzestrzeń i grawitacja
mogą nie być fundamentalne, tylko wyłaniać się z kwantowej struktury
splątania**. To sprawdzamy w rozdziale 8.

## Co włożyliśmy, co dostaliśmy

> **Włożyliśmy:** wszystko z rozdziałów 1–6 i dane obserwacyjne.
>
> **Dostaliśmy:** listę problemów, z których każdy jest prawdziwy i
> niezależnie potwierdzony, oraz sześć tropów. Żadnego rozwiązania.

> **✅ Ustalona fizyka** (problemy są uznane w literaturze).
> Interpretacja tropów w sekcji 7.7 to już nasz wybór kierunku.
