---
layout: default
title: "Rozdział 6: Ogólna teoria względności"
permalink: /rozdzialy/ogolna-wzglednosc/
---

Zostało jedno oddziaływanie: grawitacja. Prawo Newtona
$$\mathbf{F} = -GMm\,\hat{\mathbf{r}}/r^2$$ działa natychmiast na dowolną
odległość, więc łamie szczególną teorię względności (rozdział 3) — nic nie
może biec szybciej niż $$c$$.

Pokażemy, że grawitacja wychodzi z **tego samego pomysłu** co pozostałe
oddziaływania: lokalności symetrii (P5). Tylko tym razem lokalna ma być
symetria samej czasoprzestrzeni.

## 6.1. Zasada równoważności

Fakt doświadczalny: wszystkie ciała spadają tak samo, niezależnie od masy i
składu (Galileusz, Eötvös, dziś sprawdzone z dokładnością $$10^{-15}$$ przez
satelitę MICROSCOPE). Masa „grawitacyjna” (ile ciało przyciąga) jest równa
masie „bezwładnej” (jak trudno je rozpędzić).

Konsekwencja (Einstein, 1907): w swobodnie spadającej windzie grawitacji
**w ogóle nie widać** — wszystko w niej unosi się razem. Czyli:

> **W każdym punkcie czasoprzestrzeni można wybrać lokalny układ
> odniesienia (swobodnie spadający), w którym obowiązuje szczególna teoria
> względności.**

Ale tylko lokalnie. Dwie windy spadające po dwóch stronach Ziemi spadają
w różnych kierunkach — nie da się ich połączyć jednym globalnym układem
inercjalnym. Grawitacja to właśnie **to, co mówi, jak lokalne układy
inercjalne w różnych punktach mają się do siebie**.

## 6.2. Analogia z rozdziałem 2

Porównajmy:

| | Elektromagnetyzm | Grawitacja |
|---|---|---|
| Co wybieramy lokalnie? | fazę funkcji falowej | układ odniesienia (współrzędne) |
| Problem | $$\partial_\mu\psi$$ nie transformuje się porządnie | $$\partial_\mu V^\nu$$ nie transformuje się porządnie |
| Nowe pole („koneksja”) | $$A_\mu$$ | $$\Gamma^\lambda_{\mu\nu}$$ (symbole Christoffela) |
| Pochodna kowariantna | $$D_\mu = \partial_\mu + iqA_\mu$$ | $$\nabla_\mu V^\nu = \partial_\mu V^\nu + \Gamma^\nu_{\mu\lambda}V^\lambda$$ |
| Krzywizna = komutator | $$[D_\mu, D_\nu] = iqF_{\mu\nu}$$ | $$[\nabla_\mu, \nabla_\nu]V^\rho = R^\rho{}_{\sigma\mu\nu}V^\sigma$$ |
| Tożsamość Bianchiego | brak monopoli, Faraday | $$\nabla^\mu G_{\mu\nu} = 0$$ |
| Co zachowane | ładunek | energia i pęd |

W dowolnych współrzędnych $$x^\mu$$ „odległość” między bliskimi punktami
zapisujemy przez **metrykę** $$g_{\mu\nu}(x)$$:

$$
ds^2 = g_{\mu\nu}(x)\,dx^\mu dx^\nu .
$$

W szczególnej teorii względności $$g_{\mu\nu} = \eta_{\mu\nu}$$ wszędzie.
Zasada równoważności mówi, że w każdym punkcie można wybrać współrzędne,
w których $$g_{\mu\nu} = \eta_{\mu\nu}$$ i pierwsze pochodne $$g$$ znikają.
Drugich pochodnych nie da się usunąć — to one niosą prawdziwą grawitację
(siły pływowe) i to one tworzą **krzywiznę** $$R^\rho{}_{\sigma\mu\nu}$$.

Koneksja jest wyznaczona przez metrykę (jeśli żądamy, żeby długości nie
zmieniały się przy przenoszeniu równoległym):

$$
\Gamma^\lambda_{\mu\nu} = \frac12 g^{\lambda\sigma}\left(\partial_\mu g_{\sigma\nu} + \partial_\nu g_{\sigma\mu} - \partial_\sigma g_{\mu\nu}\right).
$$

Więc pole grawitacyjne to **metryka** $$g_{\mu\nu}$$ — sama geometria.

## 6.3. Ruch: ciała poruszają się po geodezyjnych

W swobodnie spadającej windzie ciało porusza się po linii prostej. W
dowolnych współrzędnych „linia prosta” to **geodezyjna**:

$$
\frac{d^2x^\lambda}{d\tau^2} + \Gamma^\lambda_{\mu\nu}\,\frac{dx^\mu}{d\tau}\frac{dx^\nu}{d\tau} = 0 .
$$

Masa ciała w tym równaniu nie występuje — zasada równoważności jest
wbudowana.

**Granica Newtona.** Weźmy słabe, statyczne pole i małe prędkości.
Wtedy dominuje $$dx^0/d\tau \approx c$$, a metryka to
$$g_{00} \approx 1 + 2\Phi/c^2$$, $$g_{ij} \approx -\delta_{ij}$$.
Z wzoru na $$\Gamma$$: $$\Gamma^i_{00} \approx -\frac12 g^{ii}\partial_i g_{00} = \frac{1}{c^2}\partial_i\Phi$$.
Równanie geodezyjnej:

$$
\frac{d^2x^i}{dt^2} \approx -c^2\,\Gamma^i_{00} = -\partial_i\Phi .
$$

To jest Newton z potencjałem $$\Phi$$. Grawitacja to „krzywizna czasu”:
zegary niżej w potencjale chodzą wolniej (o czynnik $$\sqrt{g_{00}}$$), i to
wystarcza, żeby jabłko spadało. (GPS musi to uwzględniać — inaczej myliłby
się o ok. 10 km dziennie.)

## 6.4. Dynamika: równania Einsteina

Teraz jak w 2.8: pole ma mieć własne równania. P6: najprostsze działanie
niezmiennicze względem dowolnej zmiany współrzędnych. Element objętości
musi być $$\sqrt{-g}\,d^4x$$ ($$g = \det g_{\mu\nu}$$), a skalary zbudowane z
krzywizny z najmniejszą liczbą pochodnych to: stała i **skalar Ricciego**
$$R = g^{\mu\nu}R^\lambda{}_{\mu\lambda\nu}$$ (dwie pochodne metryki). Więc

$$
S = \frac{c^3}{16\pi G}\int d^4x\,\sqrt{-g}\,\left(R - 2\Lambda\right) + S_{\text{materia}} .
$$

To **działanie Einsteina–Hilberta**. Dwie stałe: $$G$$ (Newtona) i $$\Lambda$$
(kosmologiczna). Wariacja po $$g^{\mu\nu}$$ (z użyciem
$$\delta\sqrt{-g} = -\tfrac12\sqrt{-g}\,g_{\mu\nu}\delta g^{\mu\nu}$$ i tego,
że $$g^{\mu\nu}\delta R_{\mu\nu}$$ jest pełną pochodną) daje

$$
\boxed{\; G_{\mu\nu} + \Lambda g_{\mu\nu} = \frac{8\pi G}{c^4}\,T_{\mu\nu},
\qquad G_{\mu\nu} = R_{\mu\nu} - \frac12 R\,g_{\mu\nu} \;}
$$

gdzie tensor energii-pędu materii to
$$T_{\mu\nu} = \frac{2}{\sqrt{-g}}\frac{\delta S_{\text{materia}}}{\delta g^{\mu\nu}}$$
(odpowiednik prądu $$J^\mu$$ z rozdziału 2).

**Spójność** (jak w 2.9): z tożsamości Bianchiego $$\nabla^\mu G_{\mu\nu} = 0$$,
więc musi być $$\nabla^\mu T_{\mu\nu} = 0$$. Zachowanie energii i pędu jest
warunkiem spójności grawitacji, tak jak zachowanie ładunku było warunkiem
spójności elektromagnetyzmu.

**Granica Newtona.** Dla pyłu w spoczynku $$T_{00} \approx \rho c^2$$, a
ślad $$T \approx \rho c^2$$. Równania Einsteina zapisane jako
$$R_{\mu\nu} = \frac{8\pi G}{c^4}\left(T_{\mu\nu} - \tfrac12 T g_{\mu\nu}\right)$$
dają $$R_{00} \approx 4\pi G\rho/c^2$$, a dla słabego pola
$$R_{00} \approx \nabla^2\Phi/c^2$$. Więc

$$
\nabla^2\Phi = 4\pi G\rho
$$

— równanie Poissona, czyli prawo Newtona.

## 6.5. Co przewiduje (i co się sprawdziło)

- Precesja peryhelium Merkurego (43″ na stulecie) ✓
- Ugięcie światła przy Słońcu (2× więcej niż „Newton”) ✓
- Grawitacyjne spowolnienie czasu (Pound–Rebka, GPS) ✓
- Fale grawitacyjne — rozchodzą się z prędkością $$c$$ (LIGO 2015, Nobel 2017) ✓
- Czarne dziury (zdjęcie EHT 2019) ✓
- Rozszerzanie się Wszechświata; $$\Lambda > 0$$ — przyspieszanie (1998) ✓

## 6.6. Fermiony w zakrzywionej czasoprzestrzeni

Jeden szczegół, który przyda się w rozdziale 9. Spinory z rozdziału 4 są
zdefiniowane przez grupę Lorentza, nie przez dowolne zmiany współrzędnych.
Żeby je opisać w grawitacji, w każdym punkcie wprowadza się lokalny
układ inercjalny (**tetradę** $$e^a_\mu$$, $$g_{\mu\nu} = \eta_{ab}e^a_\mu e^b_\nu$$)
i żąda lokalnej symetrii Lorentza — dokładnie jak w rozdziale 5, z grupą
Lorentza zamiast $$SU(N)$$. Pole cechowania to tzw. koneksja spinowa
$$\omega_\mu{}^{ab}$$. Więc w tym sformułowaniu **grawitacja jest teorią
cechowania grupy Lorentza** (Utiyama 1956, Kibble 1961), z jedną różnicą:
dodatkowym polem $$e^a_\mu$$, które nie ma odpowiednika w Modelu Standardowym.

## Co włożyliśmy, co dostaliśmy

> **Włożyliśmy:**
> - zasadę równoważności (fakt doświadczalny),
> - P5 zastosowane do czasoprzestrzeni (lokalne układy inercjalne),
> - P6 (najprostsze działanie),
> - $$G$$ i $$\Lambda$$ — z doświadczenia.
>
> **Dostaliśmy:**
> - grawitację jako geometrię (metrykę i krzywiznę),
> - ruch po geodezyjnych, grawitację Newtona jako granicę,
> - równania Einsteina,
> - zachowanie energii-pędu jako warunek spójności,
> - fale grawitacyjne, czarne dziury, kosmologię.

> **✅ Ustalona fizyka.** Einstein 1915, Hilbert 1915.

## Otwarte sprawy

Mamy teraz pełny opis wszystkiego, co widzimy: Model Standardowy + ogólna
teoria względności. Ale te dwie teorie są zbudowane na różnych
fundamentach: jedna jest kwantowa (P1–P2), druga **klasyczna** — metryka
$$g_{\mu\nu}$$ to zwykłe pole, nie operator. Co się stanie, jeśli spróbujemy
je skwantować tak samo jak resztę? To temat rozdziału 7.
