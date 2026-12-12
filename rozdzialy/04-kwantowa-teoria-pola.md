---
layout: default
title: "Rozdział 4: Kwantowa teoria pola"
permalink: /rozdzialy/kwantowa-teoria-pola/
---

Rozdział 3 zostawił nas z problemem: mechanika kwantowa jednej cząstki nie
chce być niezmiennicza względem Lorentza. Równanie Kleina–Gordona ma ujemne
energie i ujemne „prawdopodobieństwa”. Ten rozdział pokazuje, jak z tego
wyjść — i że wyjście daje nam za darmo spin, antycząstki i zakaz Pauliego.

Od tego miejsca używamy **jednostek naturalnych**: $$\hbar = c = 1$$.
Wtedy energia, pęd i masa mają ten sam wymiar, a długość i czas — wymiar
odwrotności masy. Na końcu zawsze można przywrócić $$\hbar$$ i $$c$$ z analizy
wymiarowej.

## 4.1. Wyjście z problemu: liczba cząstek nie jest stała

Skąd się biorą kłopoty? Z $$E = mc^2$$: jeśli energia zamienia się na masę,
to przy dostatecznie dużej energii **mogą powstawać nowe cząstki**.
Pojedyncza funkcja falowa $$\psi(\mathbf{x})$$ opisuje dokładnie jedną cząstkę,
więc nie ma szans tego opisać. Teoria relatywistyczna z P1–P2 musi więc
dopuszczać stany z dowolną liczbą cząstek.

Rozwiązanie: traktujemy $$\psi(x)$$ (albo $$\phi(x)$$) nie jako funkcję
falową, tylko jako **pole** — fizyczny obiekt rozpięty w całej przestrzeni,
taki jak pole elektromagnetyczne z rozdziału 2. I to pole kwantujemy
zgodnie z P1–P3.

Jak? Rozkładamy pole na mody Fouriera $$e^{i(\mathbf{k}\cdot\mathbf{x} - \omega t)}$$.
Równanie Kleina–Gordona mówi, że każdy mod drga z częstością
$$\omega_\mathbf{k} = \sqrt{\mathbf{k}^2 + m^2}$$ — czyli **każdy mod to
oscylator harmoniczny**. Oscylator kwantowy (rozdział 1) ma poziomy
$$\omega_\mathbf{k}(n_\mathbf{k} + \tfrac12)$$. Liczba $$n_\mathbf{k}$$ to
**liczba cząstek o pędzie $$\mathbf{k}$$**.

Cząstka to kwant wzbudzenia pola. Elektron to kwant pola elektronowego,
foton — pola elektromagnetycznego. Wszystkie elektrony we Wszechświecie są
identyczne, bo są wzbudzeniami tego samego pola.

**Co z ujemnymi energiami?** Każde $$\omega_\mathbf{k}$$ jest dodatnie, więc
energia oscylatora też. Rozwiązania z $$e^{+i\omega t}$$ nie opisują cząstek
o ujemnej energii, tylko **antycząstki** o dodatniej energii (z przeciwnym
ładunkiem). Dla pola zespolonego $$\phi$$ są dwa niezależne rodzaje
oscylatorów: cząstki i antycząstki.

**Co z prawdopodobieństwem?** Wielkość, która była „ujemnym
prawdopodobieństwem”, jest po prostu **ładunkiem**: (liczba cząstek) −
(liczba antycząstek). Ładunek może być ujemny i nie ma w tym nic złego.
P2 dotyczy teraz stanów pola (z wieloma cząstkami), a nie funkcji falowej
jednej cząstki.

> **⚠️ Uproszczenie.** Pominęliśmy procedurę kwantowania kanonicznego
> (relacje komutacyjne dla pól) i nieskończoną energię próżni
> $$\sum_\mathbf{k}\omega_\mathbf{k}/2$$. Ta druga wróci w rozdziale 7 jako
> jeden z największych problemów fizyki.

## 4.2. Równanie Diraca — spin z symetrii

Klein–Gordon to dobre równanie dla cząstek bez spinu. Ale Dirac zadał w
1928 inne pytanie: czy da się napisać relatywistyczne równanie **pierwszego
rzędu** w czasie (jak Schrödinger)? Skoro czas i przestrzeń są równoprawne,
musiałoby być pierwszego rzędu także w przestrzeni:

$$
(i\gamma^\mu\partial_\mu - m)\,\psi = 0
$$

dla jakichś współczynników $$\gamma^0, \dots, \gamma^3$$. Warunek: każde
rozwiązanie musi spełniać $$E^2 = p^2 + m^2$$, czyli Kleina–Gordona.
Zadziałajmy na równanie operatorem $$(i\gamma^\nu\partial_\nu + m)$$:

$$
(i\gamma^\nu\partial_\nu + m)(i\gamma^\mu\partial_\mu - m)\psi
= -\left(\gamma^\nu\gamma^\mu\,\partial_\nu\partial_\mu + m^2\right)\psi = 0 .
$$

Ponieważ $$\partial_\nu\partial_\mu$$ jest symetryczne, liczy się tylko
symetryczna część $$\gamma^\nu\gamma^\mu$$:
$$\gamma^\nu\gamma^\mu\partial_\nu\partial_\mu = \tfrac12\{\gamma^\nu,\gamma^\mu\}\partial_\nu\partial_\mu$$.
Żeby to było $$\partial^2 = \eta^{\mu\nu}\partial_\mu\partial_\nu$$
(Klein–Gordon), potrzebujemy

$$
\boxed{\; \{\gamma^\mu, \gamma^\nu\} = \gamma^\mu\gamma^\nu + \gamma^\nu\gamma^\mu = 2\eta^{\mu\nu} \;}
$$

Liczby tego nie spełnią ($$\gamma^0\gamma^1 = -\gamma^1\gamma^0$$, a
$$(\gamma^0)^2 = 1$$). To muszą być **macierze**, i można pokazać, że
najmniejsze możliwe mają wymiar $$4\times 4$$. Więc $$\psi$$ ma 4 składowe.

Co one znaczą? Okazuje się, że przy obrotach $$\psi$$ transformuje się tak,
że obrót o $$360^\circ$$ zmienia znak $$\psi$$. To cząstka o **spinie 1/2**.
Cztery składowe = 2 stany spinu × (cząstka + antycząstka). Spin nie został
nigdzie włożony — wyszedł z żądania „pierwszy rząd + Lorentz”.

Gęstość $$\psi^\dagger\psi$$ jest dodatnia (bo to suma kwadratów modułów),
co było oryginalną motywacją Diraca.

### Moment magnetyczny elektronu: $$g = 2$$

Gdy wstawimy pochodną kowariantną z rozdziału 2/3
($$\partial_\mu \to D_\mu = \partial_\mu + iqA_\mu$$, dla elektronu $$q = -e$$) i weźmiemy granicę
nierelatywistyczną, dostajemy równanie Schrödingera z dodatkowym członem
$$-\frac{e}{2m}\,g\,\mathbf{S}\cdot\mathbf{B}$$, gdzie $$g = 2$$. Dokładnie tyle
wynosi czynnik żyromagnetyczny elektronu (z poprawką $$\approx 0{,}1\%$$,
którą liczy elektrodynamika kwantowa — to jedna z najdokładniej sprawdzonych
przewidywań w historii nauki, zgodność na 12 cyfrach).

## 4.3. Chiralność: lewe i prawe

Cztery składowe Diraca rozpadają się na dwie części po dwie, które przy
transformacjach Lorentza nigdy się nie mieszają: **lewoskrętną**
$$\psi_L$$ i **prawoskrętną** $$\psi_R$$ (spinory Weyla). Masa jest jedynym
członem, który je łączy:

$$
m\bar\psi\psi = m\left(\bar\psi_L\psi_R + \bar\psi_R\psi_L\right),
\qquad \bar\psi = \psi^\dagger\gamma^0 .
$$

Dla cząstki bezmasowej lewa i prawa część są zupełnie niezależnymi polami.
To pozornie techniczny szczegół okaże się kluczowy w rozdziale 5:
przyroda traktuje lewe i prawe cząstki **różnie**.

## 4.4. Spin i statystyka

W kwantowej teorii pola zachodzi twierdzenie (Pauli 1940): żeby energia
była ograniczona z dołu, a pomiary w punktach odległych przestrzennie nie
wpływały na siebie (przyczynowość),

- pola o spinie całkowitym (0, 1, 2…) muszą mieć **komutatory** — to bozony,
- pola o spinie połówkowym (1/2, 3/2…) muszą mieć **antykomutatory** — to fermiony.

Antykomutator oznacza, że dwa fermiony nie mogą być w tym samym stanie —
**zakaz Pauliego**. Z niego wynika budowa układu okresowego, stabilność
materii i cała chemia. Kolejna rzecz, która wcześniej była postulatem,
a tu wychodzi z P1–P4.

## 4.5. Elektrodynamika kwantowa (QED)

Mamy wszystkie klocki. Działanie elektronów i fotonów to:

$$
\mathcal{L}_{\text{QED}} = \bar\psi\left(i\gamma^\mu D_\mu - m\right)\psi - \frac14 F_{\mu\nu}F^{\mu\nu},
\qquad D_\mu = \partial_\mu - ieA_\mu .
$$

(W jednostkach naturalnych z $$\varepsilon_0 = 1$$ ładunek jest bezwymiarowy.)
To wszystko. Ta jedna linijka opisuje całą chemię, optykę i elektronikę
(z dokładnością do jąder atomowych). Siłę oddziaływania mierzy
**stała struktury subtelnej**

$$
\alpha = \frac{e^2}{4\pi\varepsilon_0\hbar c} \approx \frac{1}{137} .
$$

## 4.6. Co znaczy „najprostsza” (P6 doprecyzowane)

W jednostkach naturalnych działanie $$S = \int d^4x\,\mathcal{L}$$ jest
bezwymiarowe, a $$d^4x$$ ma wymiar $$[\text{masa}]^{-4}$$. Więc $$\mathcal{L}$$ ma
wymiar $$[\text{masa}]^4$$. Z członów kinetycznych odczytujemy wymiary pól:

| Pole | Człon kinetyczny | Wymiar pola |
|---|---|---|
| skalar $$\phi$$ | $$\partial_\mu\phi\,\partial^\mu\phi$$ | 1 |
| fermion $$\psi$$ | $$\bar\psi\gamma^\mu\partial_\mu\psi$$ | 3/2 |
| pole cechowania $$A_\mu$$ | $$F_{\mu\nu}F^{\mu\nu}$$ | 1 |

Każdy człon w $$\mathcal{L}$$ o wymiarze $$d$$ musi być pomnożony przez stałą o
wymiarze $$4 - d$$. Jeśli $$d > 4$$, ta stała to $$1/M^{d-4}$$ dla jakiejś skali
masy $$M$$. Przy energiach $$E \ll M$$ taki człon jest stłumiony przez
$$(E/M)^{d-4}$$ — **praktycznie niewidoczny**.

To jest precyzyjna wersja P6: przy niskich energiach widać tylko człony
o wymiarze $$\le 4$$. Teorie złożone tylko z takich członów nazywamy
**renormalizowalnymi** — da się w nich policzyć wszystko z dowolną
dokładnością przy skończonej liczbie parametrów. Nie musimy więc wierzyć
w „prostotę przyrody”: prostota jest **skutkiem** tego, że patrzymy z
daleka od skali $$M$$ nowej fizyki.

> **Ważne na później.** Ta sama analiza zastosowana do grawitacji
> (rozdział 7) pokaże, że stała Newtona $$G$$ ma wymiar $$[\text{masa}]^{-2}$$ —
> czyli grawitacja jest właśnie takim „stłumionym” członem. To jest
> techniczny rdzeń problemu kwantowej grawitacji.

## 4.7. Biegnące stałe sprzężenia

Ostatnia rzecz, której potrzebujemy. W QFT próżnia nie jest pusta: wokół
elektronu ciągle pojawiają się i znikają pary wirtualne
elektron–pozyton, które ekranują jego ładunek (jak dielektryk). Im bliżej
podejdziemy (czyli im większa energia zderzenia $$\mu$$), tym mniej ekranowania
widzimy. Dlatego $$\alpha$$ **zależy od skali**: $$\alpha(0) \approx 1/137$$,
ale $$\alpha(m_Z) \approx 1/128$$. W przybliżeniu jednopętlowym

$$
\frac{1}{\alpha(\mu)} = \frac{1}{\alpha(\mu_0)} - \frac{b}{2\pi}\ln\frac{\mu}{\mu_0},
$$

gdzie liczba $$b$$ zależy od tego, jakie cząstki biorą udział w ekranowaniu.
W rozdziale 7 użyjemy tego wzoru, żeby sprawdzić, czy oddziaływania się
łączą przy wysokich energiach.

## Co włożyliśmy, co dostaliśmy

> **Włożyliśmy:**
> - P1–P4 w wersji relatywistycznej (rozdz. 3), P5–P6,
> - żądanie, żeby energia była ograniczona z dołu i żeby obowiązywała przyczynowość.
>
> **Dostaliśmy:**
> - cząstki jako kwanty pól, tworzenie i anihilację cząstek,
> - antycząstki,
> - spin 1/2 i równanie Diraca, $$g = 2$$,
> - chiralność (lewe i prawe fermiony),
> - zakaz Pauliego (twierdzenie o spinie i statystyce),
> - QED jako jedną linijkę,
> - precyzyjną wersję P6 (renormalizowalność, analiza wymiarowa),
> - biegnące stałe sprzężenia.

> **✅ Ustalona fizyka.** Dirac 1928, Pauli 1940, Feynman–Schwinger–Tomonaga
> 1948, Wilson 1971 (P6 jako efekt skali).

## Otwarte sprawy

- Energia próżni $$\sum\omega_\mathbf{k}/2$$ — nieskończona (rozdział 7).
- Czy symetria fazowa U(1) to jedyna lokalna symetria wewnętrzna? Nie —
  rozdział 5.
