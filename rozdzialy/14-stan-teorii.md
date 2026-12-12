---
layout: default
title: "Rozdział 14: Stan teorii — bilans"
permalink: /rozdzialy/stan-teorii/
---

> **Aktualizacja:** to jest bilans po części II. Po próbach rozwiązania
> otwartych problemów (rozdziały 15–21) aktualny bilans jest w
> [rozdziale 22]({{ '/rozdzialy/nowy-bilans/' | relative_url }}). W
> szczególności przewidywanie „ciemna energia jest dokładnie stała” ma teraz
> dwa warianty (rozdział 20).

Czas na uczciwe podsumowanie. Czy mamy „teorię wszystkiego”? **Nie.** Mamy
coś skromniejszego, ale konkretnego: jedną linię rozumowania, która z
kilku zasad odtwarza całą znaną fizykę fundamentalną poza grawitacją
kwantową, oraz sprawdzalną hipotezę na brakujący kawałek — z listą testów,
które mogą ją obalić.

## 14.1. Ostateczna lista postulatów (wersja H′)

| | Postulat | Skąd wiemy, że go potrzeba |
|---|---|---|
| P1 | Stany to wektory (superpozycja) | interferencja |
| P2 | Reguła Borna | statystyka pomiarów |
| P3 | Symetrie są unitarne | twierdzenie Wignera |
| P4 | Symetria Poincarégo — **dokładna** | rozdz. 3 i 13 (emergentny Lorentz nie działa) |
| P5 | Lokalność | rozdz. 2, 5, 6; w H′ także podstawa prawa pola |
| P6′ | Spójność kwantowa (brak anomalii) + minimalność | rozdz. 10 |
| P7 | Grawitacja = termodynamika splątania ($$\delta Q = T\,\delta S$$ na horyzontach) | rozdz. 8 — **🧪 hipoteza** |

Pierwotne P6 („najprostsza dynamika”) przestało być postulatem: w rozdziale
4.6 okazało się skutkiem patrzenia z daleka od skali odcięcia.

## 14.2. Co zostało wyprowadzone

| Wynik | Z czego | Rozdział |
|---|---|---|
| Równanie Schrödingera, $$[x,p]=i\hbar$$, $$H = p^2/2m$$ | P1–P4 | 1 |
| Zasada najmniejszego działania | P1–P2 (granica $$\hbar\to 0$$) | 1 |
| Potencjały, $$\mathbf{E}$$, $$\mathbf{B}$$, siła Lorentza, równania Maxwella | P5 dla fazy | 2 |
| Zachowanie ładunku jako warunek spójności | P1–P5 | 2 |
| Transformacje Lorentza, $$E = mc^2$$ | P4 + stała prędkość fal EM | 3 |
| Antycząstki, spin 1/2, zakaz Pauliego, $$g = 2$$ | P1–P4 relatywistycznie | 4 |
| Gluony, $$W$$, $$Z$$, uwięzienie, asymptotyczna swoboda | P5 dla $$SU(N)$$ | 5 |
| Masy przez mechanizm Higgsa | P5 + spontaniczne łamanie | 5 |
| **Jedna generacja SM, ładunki $$\tfrac23, -\tfrac13, -1, 0$$** | P6′ | 10 |
| **$$N_c = 3$$** (najmniejsza działająca liczba kolorów) | P6′ (anomalia Wittena) | 10 |
| Ogólna teoria względności (wersja klasyczna) | P5 dla czasoprzestrzeni | 6 |
| **Równania Einsteina ze splątania; $$\Lambda$$ jako stała całkowania** | P7 + QFT | 8 |
| Prawo pola, BW/Unruh, addytywność $$\eta$$ — sprawdzone numerycznie | QFT na sieci | 9, 11, 12 |

## 14.3. Bilans otwartych problemów

| Problem (rozdz. 7) | Status w H′ |
|---|---|
| Nierenormalizowalność grawitacji | ✅ rozwiązany pojęciowo: grawitacja to teoria efektywna (równanie stanu) |
| Entropia czarnych dziur ∝ pole | ✅ entropia splątania (prawo pola, sprawdzone) |
| Paradoks informacji | ✅ jakościowo: unitarność fundamentalna, geometria statystyczna |
| Energia próżni $$10^{120}$$ | 🟡 naiwny problem znika ($$\Lambda$$ = stała całkowania), ale wartość $$\Lambda$$ nie jest wyjaśniona |
| Kwantyzacja ładunku, zawartość materii | 🟡 jedna generacja i $$N_c = 3$$ wyprowadzone; grupa elektrosłaba założona |
| Liczba generacji (3) | ❌ niewyjaśniona (anomalie pozwalają na dowolną liczbę) |
| 19+ parametrów (masy, mieszania) | ❌ niewyjaśnione |
| Problem hierarchii | ❌ |
| Ciemna materia | ❌ |
| Asymetria materia–antymateria | ❌ |
| Silny problem CP | ❌ |
| Holografia dla $$\Lambda > 0$$ | ❌ nowy problem wprowadzony przez H′ |

## 14.4. Przewidywania i testy, które mogą H′ obalić

| # | Przewidywanie H′ | Test | Co by obaliło |
|---|---|---|---|
| 1 | **Ciemna energia to dokładnie stała**: $$w = -1$$, bez ewolucji w czasie (bo $$\Lambda$$ to stała całkowania) | przeglądy galaktyk (DESI, Euclid) | potwierdzona ewolucja ciemnej energii. **Uwaga:** dane DESI z lat 2024–2025 dają kilkusigmowe wskazówki na ewolucję. Jeśli się utrzymają, najprostsza wersja H′ wymaga dodatkowego pola. To jest **najbliższy realny test**. |
| 2 | Grawitacja splata masy | eksperymenty typu Bose–Marletto–Vedral | brak splątania przy wystarczającej czułości |
| 3 | Brak łamania Lorentza na **żadnym** poziomie | astrofizyka wysokich energii | wykrycie łamania (wspierałoby raczej wersję sieciową H) |
| 4 | Istnieją prawe neutrina (anomalia $$\mathbb{Z}_{16}$$) | rozpad $$0\nu\beta\beta$$, kosmologia | dowód, że neutrina to cząstki Diraca bez partnerów — trudne |
| 5 | Ziarno przestrzeni $$\varepsilon \sim$$ 3–12 $$\ell_P$$; granica gatunków | brak bezpośredniego | wiele nowych ciężkich pól ($$N \gg 100$$) bez zmiany skali grawitacji |

## 14.5. Mapa tego, czego brakuje do „teorii wszystkiego”

W kolejności od najbardziej obiecujących:

1. **Holografia de Sittera.** Bez niej H′ nie stosuje się do naszego
   Wszechświata. To jest dziś aktywny obszar badań.
2. **Wartość $$\Lambda$$.** W 9.6 pomysł Banksa: $$\Lambda \propto 1/(\ell_P^2 \ln\dim\mathcal{H})$$.
   Trzeba by wiedzieć, skąd $$\dim\mathcal{H} \approx e^{10^{122}}$$.
3. **Grupa elektrosłaba i liczba generacji.** Rozdział 10 wyprowadził
   zawartość jednej generacji przy ustalonej grupie. Następny krok: dopuścić
   inne grupy i sprawdzić, czy minimalność + brak anomalii + łamanie CP
   (potrzebne do asymetrii materii, wymaga ≥ 3 generacji) wybierają
   $$SU(3)\times SU(2)\times U(1)$$ z trzema generacjami.
4. **Parametry.** Masy i mieszania — tu H′ nie mówi nic. Możliwe, że są
   „pogodą” (zależą od stanu, a nie od praw), jak w krajobrazie teorii strun.
5. **Problem pomiaru.** P2 zostało postulatem od pierwszej do ostatniej
   strony. H′ (wszystko jest stanem kwantowym, łącznie z geometrią) jest
   naturalnie zgodna z interpretacją Everetta, ale tego nie rozstrzyga.

## 14.6. Podsumowanie w trzech zdaniach

1. Mechanika kwantowa, elektromagnetyzm, szczególna teoria względności,
   kwantowa teoria pola i Model Standardowy wynikają z **jednej idei**:
   stany kwantowe + symetrie + lokalność, a zawartość materii jednej
   generacji (z $$N_c = 3$$) — z **wymogu spójności kwantowej i minimalności**.
2. Grawitacja najpewniej **nie jest polem do skwantowania**, tylko
   termodynamiką splątania kwantowej próżni; sprawdziliśmy numerycznie
   dwie przesłanki tego wyprowadzenia i jego spójność rzędem wielkości.
3. Naiwna wersja „świat to sieć kubitów” **upada** na symetrii Lorentza;
   wersja poprawiona (H′) przewiduje m.in., że **ciemna energia jest
   dokładnie stała** — co obecne dane kosmologiczne właśnie zaczynają
   sprawdzać.

> **Uczciwie na koniec.** Żaden z wyników tego projektu nie jest nową
> fizyką w sensie publikacji: wszystkie składniki są znane, a nasze
> obliczenia odtwarzają znane rezultaty. Wartością projektu jest **jedna,
> spójna droga** przez całość, rachunki sprawdzone na własnych skryptach i
> jasna mapa tego, gdzie ta droga się kończy.
