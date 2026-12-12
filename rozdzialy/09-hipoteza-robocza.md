---
layout: default
title: "Rozdział 9: Hipoteza robocza"
permalink: /rozdzialy/hipoteza-robocza/
---

> **🧪 Cały ten rozdział to hipoteza projektu.** Poszczególne składniki
> (oznaczone odnośnikami) są opublikowaną fizyką, ale ich **połączenie w
> jedną tezę**, wnioski i plan to nasza propozycja. Może być błędna. Ten
> rozdział będzie się zmieniał wraz z postępami poszukiwań.

## 9.1. Teza

Zbierzmy tropy z rozdziału 7 i wynik z rozdziału 8 w jedno zdanie:

> **Hipoteza H.** Fundamentalny jest wyłącznie **stan kwantowy** (P1–P3) na
> ogromnej, ale skończonej liczbie lokalnych stopni swobody (np. kubitów),
> z lokalną dynamiką. Wszystko inne jest **zjawiskiem kolektywnym**:
>
> 1. **czasoprzestrzeń i grawitacja** — termodynamika splątania tych
>    stopni swobody (rozdział 8; Jacobson 1995, 2016),
> 2. **pola cechowania i fermiony** — kolektywne wzbudzenia, tak jak fonony
>    w krysztale (Levin i Wen 2005 pokazali modele kubitów, w których
>    fotony i elektrony powstają jako wzbudzenia tzw. kondensatu sieci strun),
> 3. **lokalne symetrie (P5)** nie są postulatem, tylko **nadmiarowością
>    opisu** wzbudzeń kolektywnych — dlatego muszą być lokalne.

Gdyby H była prawdziwa, lista postulatów z rozdziału 0 skurczyłaby się do
P1–P3 plus „lokalna struktura stopni swobody”. P4–P6 byłyby wynikami
(P6 — w sensie z rozdziału 4.6: przy energiach $$\ll$$ skali sieci widać tylko
człony renormalizowalne).

## 9.2. Co H wyjaśnia od razu

| Zagadka (rozdz. 7) | Co mówi H |
|---|---|
| Grawitacja nierenormalizowalna | Oczywiście — to teoria efektywna, jak hydrodynamika. Nie kwantuje się jej „od zera”. |
| Entropia czarnej dziury ∝ pole | To entropia splątania przez horyzont; prawo pola wynika z lokalności (8.2). |
| Wartość $$G$$ | $$G = 1/(4\hbar\eta)$$ — miara gęstości splątania (8.5). Jest *obliczalna* z mikromodelu. |
| Paradoks informacji | Fundamentalna jest unitarna ewolucja stanu; geometria jest przybliżeniem statystycznym. |
| Energia próżni $$10^{120}$$ | Energia próżni nie wchodzi do równań Einsteina; $$\Lambda$$ to stała całkowania (8.6). |
| Dlaczego P5 (lokalność symetrii) | Bo symetrie cechowania to nadmiarowość opisu wzbudzeń kolektywnych. |

## 9.3. Eksperyment 1: czy prawo pola naprawdę zachodzi?

Rozdział 8 opierał się na tym, że entropia splątania próżni skaluje się z
**polem brzegu**, a nie z objętością. Sprawdziliśmy to sami na najprostszym
modelu „sieci stopni swobody”: swobodne fermiony na sieci kwadratowej
$$40\times 40$$, z naprzemiennym potencjałem $$\pm m$$ (który otwiera przerwę
energetyczną — analog masy). Obszar to kwadrat $$\ell\times\ell$$. Entropię
liczymy dokładnie metodą macierzy korelacji (Peschel 2003). Skrypt:
[`skrypty/prawo_pola.py`](https://github.com/Ch3shireDev/theory-of-everything/blob/master/skrypty/prawo_pola.py).

![Entropia splątania w funkcji obwodu obszaru dla trzech wartości masy m]({{ '/assets/img/prawo-pola.svg' | relative_url }})

Dopasowanie $$S = \eta\cdot(\text{obwód}) + \text{const}$$:

| $$m$$ | $$\eta$$ (na stałą sieci) | $$R^2$$ dopasowania liniowego |
|---|---|---|
| 0,5 | 0,312 | 0,99997 |
| 1,0 | 0,221 | 0,999999 |
| 2,0 | 0,133 | 1,000000 |

**Test rozstrzygający: pole czy objętość?** Porównaliśmy obszary o **tym
samym obwodzie**, ale różnej powierzchni ($$m = 1$$):

| Obszar | Obwód | Powierzchnia | $$S$$ |
|---|---|---|---|
| $$8\times 8$$ | 32 | 64 | 6,588 |
| $$4\times 12$$ | 32 | 48 | 6,577 |
| $$16\times 16$$ | 64 | 256 | 13,652 |
| $$4\times 28$$ | 64 | 112 | 13,615 |

Powierzchnia zmienia się ponad dwukrotnie, a entropia o mniej niż 0,3%.
**Entropia splątania liczy brzeg, nie wnętrze.** (W 2D „pole brzegu” to
obwód.)

**Wnioski z eksperymentu 1:**

1. ✅ Przesłanka z rozdziału 8 zachodzi w najprostszym modelu lokalnym.
2. Współczynnik $$\eta$$ **nie jest uniwersalny** — zależy od $$m$$, czyli od
   mikroskopowych szczegółów. W hipotezie H to znaczy, że $$G$$ jest
   własnością „materiału”, z którego zrobiona jest przestrzeń, tak jak
   prędkość dźwięku jest własnością kryształu.
3. Gdyby ta sieć była Wszechświatem, z $$\eta = 1/(4\ell_P^2)$$ dostalibyśmy
   $$\ell_P = 1/(2\sqrt{\eta}) \approx 1{,}06$$ stałej sieci (dla $$m = 1$$).
   Długość Plancka wychodzi **rzędu odstępu sieci** — dokładnie tak, jak
   powinno być, jeśli $$\ell_P$$ to skala „ziarnistości” stopni swobody.

> **⚠️ Ograniczenie.** Ten model nie ma dynamicznej geometrii — sprawdza
> tylko jedną przesłankę rozumowania Jacobsona, nie całość.

## 9.4. Przeszkody — twierdzenia, które H musi obejść

Uczciwie: istnieją twierdzenia, które wyglądają, jakby zabijały H. Każda
wersja H musi pokazać, jak je omija.

**1. Niezmienniczość Lorentza.** Sieć wyróżnia układ odniesienia, a
Lorentz jest sprawdzony ekstremalnie dokładnie: z czasów przelotu fotonów
z rozbłysków gamma (satelita Fermi) wiadomo, że liniowe zaburzenie relacji
dyspersji musi być stłumione skalą **powyżej** $$M_P$$. Co gorsza, poprawki
kwantowe przenoszą łamanie Lorentza ze skali Plancka do niskich energii
(Collins i in. 2004). *Co H musi mieć:* mechanizm, który chroni symetrię
Lorentza (np. sieć bez wyróżnionego układu — losowa, jak w teorii zbiorów
przyczynowych, albo symetria, która emerguje dokładnie w punkcie krytycznym).
**To największy otwarty problem H.**

**2. Twierdzenie Weinberga–Wittena (1980).** Bezmasowa cząstka o spinie 2
nie może być złożona z innych cząstek w teorii, która ma zachowany,
lorentzowsko kowariantny tensor energii-pędu. Czyli grawiton nie może być
„zwykłym” wzbudzeniem kolektywnym w istniejącej czasoprzestrzeni.
*Jak H to omija:* w H nie ma z góry czasoprzestrzeni — grawiton nie jest
wzbudzeniem *w* przestrzeni, tylko wzbudzeniem *samej* przestrzeni. To ta
sama furtka, przez którą przechodzi holografia (8.7).

**3. Twierdzenie Nielsena–Ninomiyi (1981).** Na sieci nie da się w prosty
sposób otrzymać fermionów chiralnych — zawsze pojawiają się w parach lewy +
prawy. A Model Standardowy jest chiralny (rozdział 5.4). *Jak H może to
obejść:* patrz 9.5 — i to jest najciekawszy trop.

**4. Problem gatunków.** Każde pole wnosi swój wkład do $$\eta$$, więc
$$1/G \propto N_{\text{pól}}$$. Wtedy geometria jest wiarygodna tylko poniżej
skali $$M_P/\sqrt{N}$$ (granica Dvalego). *Konsekwencja dla H:* to jest
**przewidywanie** — im więcej rodzajów pól, tym niżej zaczyna się
„ziarnistość” przestrzeni.

## 9.5. Trop z anomalii: Model Standardowy musi dać się zbudować z kubitów

Tu łączą się dwa wątki projektu: anomalie z rozdziału 5.7 i
przeszkoda Nielsena–Ninomiyi z 9.4.

Znany wynik z ostatniej dekady (Wen 2013; Wang i Wen 2018–2022, tzw.
*symmetric mass generation*): **teorię fermionów chiralnych da się
zrealizować na sieci lokalnych stopni swobody wtedy (i, według hipotezy,
tylko wtedy), gdy wszystkie jej anomalie się znoszą** — łącznie z
subtelnymi, „globalnymi” anomaliami, których nie widać w prostych sumach z
rozdziału 5.7. Niechciani lustrzani partnerzy mogą wtedy uzyskać dużą masę
przez oddziaływania, nie łamiąc symetrii.

W hipotezie H wszechświat **jest** układem lokalnych stopni swobody. Więc:

> **Wniosek H-1.** Zawartość materii nie jest dowolna: musi być wolna od
> *wszystkich* anomalii, także globalnych. To wyjaśnia, dlaczego kwarki i
> leptony występują razem (5.7) — inaczej Wszechświata nie dałoby się
> „zbudować z kubitów”.

I teraz konkret. García-Etxebarria i Montero (2019) policzyli subtelną
anomalię dla Modelu Standardowego z dodatkową dyskretną symetrią
związaną z liczbą $$B - L$$ (barionową minus leptonową). Warunek brzmi:
liczba fermionów Weyla w generacji musi być **podzielna przez 16**.
Tabela z 5.6 ma ich 15 (6 + 3 + 3 + 2 + 1). Szesnasty to dokładnie
**prawoskrętne neutrino** $$\nu^c$$ — a ono jest potrzebne do wyjaśnienia mas
neutrin (rozdział 7.6). Z $$\nu^c$$ jedna generacja to dokładnie jeden spinor
$$\mathbf{16}$$ grupy $$SO(10)$$.

> **Wniosek H-2 (🧪 przewidywanie).** Jeśli H jest prawdziwa i ta dyskretna
> symetria jest częścią mikromodelu, to prawoskrętne neutrina istnieją (albo
> inne nowe cząstki znoszące tę anomalię).

## 9.6. Skąd wartość $$\Lambda$$? Skończona liczba stopni swobody

W rozdziale 8 $$\Lambda$$ została stałą całkowania. Czy H mówi coś o jej
wartości? Wszechświat z $$\Lambda > 0$$ ma horyzont kosmologiczny o entropii
(Gibbons–Hawking)

$$
S_{dS} = \frac{3\pi}{G\hbar\Lambda} = \frac{3\pi}{\Lambda\,\ell_P^2} .
$$

Dla zmierzonego $$\Lambda \approx 1{,}1\cdot 10^{-52}\ \text{m}^{-2}$$ i
$$\ell_P^2 \approx 2{,}6\cdot 10^{-70}\ \text{m}^2$$ wychodzi
$$S_{dS} \approx 3\cdot 10^{122}$$ (w jednostkach $$k_B$$).

W H stopni swobody jest skończenie wiele. Jeśli (jak proponowali Banks i
Fischler) entropia horyzontu to **cała** pojemność informacyjna
Wszechświata, $$S_{dS} = \ln\dim\mathcal{H}$$, to

$$
\Lambda = \frac{3\pi}{\ell_P^2\,\ln\dim\mathcal{H}}
\quad\Rightarrow\quad
N_{\text{kubitów}} = \frac{S_{dS}}{\ln 2} \approx 5\cdot 10^{122} .
$$

> **Wniosek H-3 (🧪).** Mała wartość $$\Lambda$$ nie wymaga dostrajania
> $$10^{120}$$ — oznacza po prostu, że Wszechświat ma ok. $$10^{122}$$ kubitów.
> **Uczciwie:** to przenosi pytanie („dlaczego tyle kubitów?”), ale go nie
> rozwiązuje. Zyskujemy tylko tyle, że liczba $$10^{122}$$ przestaje być
> „dostrojeniem”, a staje się rozmiarem układu.

## 9.7. Przewidywania i testy

| Przewidywanie H | Czy testowalne? | Status |
|---|---|---|
| Grawitacja splata masy (eksperymenty typu Bose–Marletto–Vedral) | tak, w ciągu ~10–20 lat | H przewiduje **tak** (jak każda kwantowa teoria efektywna). Wynik negatywny obaliłby H. |
| Prawoskrętne neutrina (H-2) | pośrednio: podwójny rozpad beta bez neutrin, kosmologia | otwarte |
| Brak „cząstki-grawitonu” jako pola fundamentalnego w skali Plancka | nie bezpośrednio | — |
| Łamanie Lorentza stłumione mocniej niż $$E/M_P$$ | tak (astrofizyka) | H **musi** to spełnić — ograniczenie, nie sukces |
| Granica gatunków $$M_P/\sqrt{N}$$ | pośrednio | otwarte |
| Brak dostrojenia $$\Lambda$$ (H-3) | nie | interpretacja |

## 9.8. Dziennik poszukiwań

| Data | Krok | Wynik |
|---|---|---|
| 2026-12-12 | Sformułowanie hipotezy H | ten rozdział |
| 2026-12-12 | Eksperyment 1: prawo pola dla swobodnych fermionów 2D | ✅ potwierdzone; $$\eta$$ nieuniwersalne; $$\ell_P \sim$$ stała sieci |
| 2026-12-12 | Eksperyment 2: skan anomalii ([rozdz. 10]({{ '/rozdzialy/skan-anomalii/' | relative_url }})) | ✅ generacja SM = jedyny minimalny chiralny zbiór; $$N_c = 3$$ |
| 2026-12-12 | Eksperyment 3: hamiltonian splątania ([rozdz. 11]({{ '/rozdzialy/hamiltonian-splatania/' | relative_url }})) | ✅ BW/Unruh na sieci z dokładnością < 1% |
| 2026-12-12 | Eksperyment 4: gatunki pól ([rozdz. 12]({{ '/rozdzialy/gatunki/' | relative_url }})) | ✅ addytywność; powierzchnia Fermiego łamie prawo pola; $$\varepsilon \sim$$ 3–12 $$\ell_P$$ |
| 2026-12-12 | Analiza: problem Lorentza ([rozdz. 13]({{ '/rozdzialy/problem-lorentza/' | relative_url }})) | ❌ naiwna wersja H wykluczona → **rewizja do H′** |
| 2026-12-12 | Korekta rozdz. 10 (chiralność dubletów pseudorzeczywistych) | ⚠️ wynik utrzymany po dodaniu warunku mas przez Higgsa |
| 2026-12-12 | Próby rozwiązania problemów otwartych ([rozdz. 15–21]({{ '/rozdzialy/wybor-grupy/' | relative_url }})) | grupa SM minimalna 🟡; $$\nu_R$$ + $$B-L$$ ✅; hierarchia, CP, DM 🟡; parametry ❌ |
| 2026-12-12 | Model minimalny H′ ([rozdz. 22]({{ '/rozdzialy/nowy-bilans/' | relative_url }})) | 8 przewidywań; najbliższy test: DESI |

## 9.9. Plan dalszych prac

> **Aktualizacja:** zadania 1, 2 (w wersji: test BW), 4 i 5 (częściowo)
> zostały wykonane w rozdziałach 10–13; zadanie 3 zastąpiła analiza w
> rozdziale 13, która doprowadziła do rewizji hipotezy (H → H′). Aktualny
> stan i nowa lista zadań: [rozdział 14]({{ '/rozdzialy/stan-teorii/' | relative_url }}).

Pierwotna lista zadań:

1. **Gatunki.** Policzyć $$\eta$$ dla $$N$$ niezależnych pól w modelu z 9.3 i
   sprawdzić $$\eta \propto N$$; potem dodać oddziaływania między nimi i zobaczyć,
   czy addytywność się psuje.
2. **Pierwsza zasada splątania.** Sprawdzić numerycznie na sieci, czy dla
   małych zaburzeń stanu zachodzi $$\delta S = \delta\langle H_{\text{mod}}\rangle$$
   (to jest krok, z którego w holografii wynikają linearyzowane równania
   Einsteina).
3. **Emergentny foton.** Zbudować najprostszy model kubitów z emergentnym
   polem $$U(1)$$ (np. kwantowy model rotorów / „lód kwantowy”) i sprawdzić,
   czy prędkość „światła” jest wspólna dla wszystkich wzbudzeń — to jest
   test problemu Lorentza z 9.4.
4. **Skan anomalii.** Programowo przeszukać małe zbiory fermionów chiralnych
   z grupą $$SU(3)\times SU(2)\times U(1)$$ wolne od anomalii i sprawdzić, czy
   generacja SM (z $$\nu^c$$) jest najmniejszym nietrywialnym rozwiązaniem.
5. **Dlaczego ta grupa?** Szukać warunku, który wybiera
   $$SU(3)\times SU(2)\times U(1)$$ spośród grup dopuszczalnych przez H.
   To jest pytanie, na które dziś nie mamy żadnej odpowiedzi.

## Co włożyliśmy, co dostaliśmy

> **Włożyliśmy:**
> - wszystko z rozdziałów 1–8,
> - hipotezę H (połączenie znanych wyników w jedną tezę),
> - własny eksperyment numeryczny.
>
> **Dostaliśmy:**
> - spójną tezę, która tłumaczy 6 z 6 tropów z rozdziału 7.7 przynajmniej jakościowo,
> - numeryczne potwierdzenie przesłanki o prawie pola,
> - dwa przewidywania (H-2: prawe neutrina, granica gatunków) i jeden test obalający (splątanie grawitacyjne),
> - wyraźną listę przeszkód, z których największa to **niezmienniczość Lorentza**.
>
> **Czego nie mamy:** mikromodelu. Bez niego H jest programem badań, a nie teorią.
