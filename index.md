---
layout: default
title: "Wstęp"
---

# Teoria Wszystkiego — eksperyment

Fizyka fundamentalna to dziś kilka osobnych „pięter”: mechanika kwantowa,
elektromagnetyzm, Model Standardowy, szczególna i ogólna teoria względności.
Każde z nich zwykle poznaje się na osobnym wykładzie, z osobnymi postulatami.

Ten projekt to **eksperyment**: spróbujemy pokazać, że prawie wszystko da się
wyprowadzić z **kilku wspólnych zasad**, w jednej linii rozumowania — a potem
zobaczyć, gdzie dokładnie ta linia się urywa (bo w pewnym miejscu się urwie:
nikt nie ma dziś działającej kwantowej teorii grawitacji).

> **Uczciwie na starcie.** Rozdziały 0–8 to znana, opublikowana fizyka,
> tylko ułożona tak, żeby jedno wynikało z drugiego. Rozdziały 9–13 to
> właściwe poszukiwania: nasza hipoteza robocza (oznaczona **🧪**) i
> eksperymenty numeryczne, które ją testują — łącznie z jednym wynikiem
> negatywnym. Rozdział 14 to bilans po części II, a rozdziały 15–21 to próby
> rozwiązania otwartych problemów. **Krótka wersja wyników: zacznij od
> [rozdziału 22]({{ '/rozdzialy/nowy-bilans/' | relative_url }}).**

## Główna myśl w jednym akapicie

Wybieramy dwie rzeczy: (1) świat jest **kwantowy** — stany dodają się jak
wektory, a prawdopodobieństwo to kwadrat modułu amplitudy; (2) prawa fizyki
mają **symetrie**, a niektóre symetrie są **lokalne** (można je wybrać
niezależnie w każdym punkcie). Okazuje się, że z samego żądania lokalności
symetrii wynikają siły: z najprostszej symetrii (zmiana fazy funkcji falowej)
wychodzi cały elektromagnetyzm. Z bardziej skomplikowanych symetrii wychodzą
oddziaływania słabe i silne, a z lokalnej symetrii samej czasoprzestrzeni —
grawitacja.

## Mapa

| Rozdział | Co wyprowadzamy | Z czego | Status |
|---|---|---|---|
| [0. Zasady gry]({{ '/rozdzialy/zasady/' | relative_url }}) | lista postulatów | — | ✅ gotowy |
| [1. Mechanika kwantowa]({{ '/rozdzialy/mechanika-kwantowa/' | relative_url }}) | równanie Schrödingera, pęd, komutator, granica klasyczna | stany + symetrie czasu, przestrzeni, Galileusza | ✅ gotowy |
| [2. Elektromagnetyzm]({{ '/rozdzialy/elektromagnetyzm/' | relative_url }}) | potencjały, pola E i B, siła Lorentza, równania Maxwella, światło | lokalna symetria fazy | ✅ gotowy |
| [3. Szczególna teoria względności]({{ '/rozdzialy/szczegolna-wzglednosc/' | relative_url }}) | transformacje Lorentza, $$E=mc^2$$, $$F_{\mu\nu}$$ | stała prędkość światła z rozdz. 2 | ✅ gotowy |
| [4. Kwantowa teoria pola]({{ '/rozdzialy/kwantowa-teoria-pola/' | relative_url }}) | cząstki jako kwanty pól, spin, antycząstki, zakaz Pauliego, QED | rozdz. 1 + 3 | ✅ gotowy |
| [5. Model Standardowy]({{ '/rozdzialy/model-standardowy/' | relative_url }}) | gluony, bozony W i Z, mechanizm Higgsa, anomalie | lokalne symetrie SU(3)×SU(2)×U(1) | ✅ gotowy |
| [6. Ogólna teoria względności]({{ '/rozdzialy/ogolna-wzglednosc/' | relative_url }}) | metryka, geodezyjne, równania Einsteina | lokalna symetria czasoprzestrzeni | ✅ gotowy |
| [7. Gdzie to się psuje]({{ '/rozdzialy/gdzie-sie-psuje/' | relative_url }}) | kwantowa grawitacja, $$\Lambda$$, unifikacja stałych, tropy | rozdz. 1–6 + obserwacje | ✅ gotowy |
| [8. Grawitacja ze splątania]({{ '/rozdzialy/grawitacja-ze-splatania/' | relative_url }}) | równania Einsteina z termodynamiki splątania | QFT + $$\delta Q = T\,\delta S$$ | ✅ gotowy |
| [9. Hipoteza robocza]({{ '/rozdzialy/hipoteza-robocza/' | relative_url }}) | 🧪 teza H, prawo pola (numerycznie), przewidywania, dziennik | rozdz. 1–8 | 🧪 |
| [10. Skąd taka materia?]({{ '/rozdzialy/skan-anomalii/' | relative_url }}) | jedna generacja SM i $$N_c = 3$$ z braku anomalii + minimalności | skan komputerowy | 🧪 ✅ |
| [11. Temperatura Unruha na sieci]({{ '/rozdzialy/hamiltonian-splatania/' | relative_url }}) | hamiltonian splątania = BW z dokładnością < 1% | obliczenia numeryczne | 🧪 ✅ |
| [12. Ile splątania daje każde pole?]({{ '/rozdzialy/gatunki/' | relative_url }}) | addytywność, warunek „bez powierzchni Fermiego”, rozmiar ziarna przestrzeni | obliczenia numeryczne | 🧪 ✅ |
| [13. Problem Lorentza]({{ '/rozdzialy/problem-lorentza/' | relative_url }}) | wykluczenie naiwnej wersji H, hipoteza H′ | ograniczenia obserwacyjne | 🧪 ❌→H′ |
| [14. Stan teorii]({{ '/rozdzialy/stan-teorii/' | relative_url }}) | bilans: postulaty, wyniki, przewidywania, czego brakuje | wszystko | — |
| **Część III: próby rozwiązania** | | | |
| [15. Dlaczego SU(3)×SU(2)×U(1)?]({{ '/rozdzialy/wybor-grupy/' | relative_url }}) | grupa SM jako minimalna spośród 14 grup | skan symboliczny | 🟡 |
| [16. Dlaczego trzy generacje?]({{ '/rozdzialy/liczba-generacji/' | relative_url }}) | 3 = minimum z łamaniem CP | liczenie faz | 🟡 |
| [17. Neutrina i przewaga materii]({{ '/rozdzialy/neutrina/' | relative_url }}) | $$\nu_R$$, lokalne $$B-L$$, huśtawka, leptogeneza | anomalie (obliczone) | ✅ |
| [18. Problem hierarchii]({{ '/rozdzialy/hierarchia/' | relative_url }}) | masy z transmutacji, ograniczenie $$10^7$$ GeV | konforemność | 🟡 |
| [19. Silny CP i ciemna materia]({{ '/rozdzialy/ciemna-materia/' | relative_url }}) | aksjon vs neutrino keV; napięcie z rozdz. 18 | rachunki | 🟡 |
| [20. Stała kosmologiczna]({{ '/rozdzialy/stala-kosmologiczna/' | relative_url }}) | $$\rho_\Lambda \sim M_P^2H_0^2$$, konfrontacja z DESI | holografia | 🟡/❌ |
| [21. Parametry]({{ '/rozdzialy/parametry/' | relative_url }}) | pułapka numerologii (Koide) | — | ❌ |
| [22. Nowy bilans]({{ '/rozdzialy/nowy-bilans/' | relative_url }}) | model minimalny H′, 8 przewidywań | wszystko | — |

## Jak czytać

- Zakładamy wiedzę z pierwszych lat studiów: analiza, algebra liniowa,
  mechanika klasyczna (lagranżjan, hamiltonian), podstawy elektrodynamiki.
- Rachunki są rozpisane krok po kroku. Jeśli jakiś krok jest niejasny,
  to błąd tekstu, nie czytelnika.
- Każdy rozdział kończy się ramką **„Co włożyliśmy, co dostaliśmy”** —
  to najważniejsza część, bo pokazuje, co jest założeniem, a co wynikiem.
- Do kolejnych rozdziałów przechodzisz przyciskami na dole strony.
