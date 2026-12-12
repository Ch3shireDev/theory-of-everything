---
layout: default
title: "Rozdział 2: Elektromagnetyzm"
permalink: /rozdzialy/elektromagnetyzm/
---

To jest pierwszy rozdział, w którym dzieje się coś naprawdę ciekawego.
Weźmiemy mechanikę kwantową z rozdziału 1, dodamy **jeden** postulat
(P5 — lokalność symetrii) i zobaczymy, że wypada z tego cały
elektromagnetyzm: potencjały, pola $$\mathbf{E}$$ i $$\mathbf{B}$$, siła
Lorentza, równania Maxwella i fale świetlne.

## 2.1. Symetria, której nie widać: globalna faza

Z P2 wiemy, że $$\psi$$ i $$e^{i\alpha}\psi$$ (dla stałego $$\alpha$$) dają te
same prawdopodobieństwa. Równanie Schrödingera też się nie zmienia: stały
czynnik $$e^{i\alpha}$$ wychodzi przed pochodne i się skraca. To jest
**globalna symetria fazowa**, oznaczana $$U(1)$$ (grupa liczb zespolonych
o module 1).

Z lekcji z rozdziału 1 (symetria ⇔ prawo zachowania) powinna jej odpowiadać
jakaś zachowana wielkość. I jest: to całkowite prawdopodobieństwo
$$\int\lvert\psi\rvert^2\,d^3x$$, które spełnia równanie ciągłości
$$\partial_t\rho + \nabla\cdot\mathbf{j} = 0$$ (sekcja 1.5).

Jeśli każda cząstka niesie ładunek $$q$$, to $$q\lvert\psi\rvert^2$$ jest
gęstością ładunku, a równanie ciągłości mówi, że **ładunek jest zachowany**.

## 2.2. Żądamy lokalności (P5)

Teraz krok kluczowy. Zamiast stałego $$\alpha$$ weźmy fazę, która zależy od
miejsca i czasu. Dla wygody zapiszmy ją jako $$\alpha = q\chi(\mathbf{x},t)/\hbar$$
(to tylko przeskalowanie — czynnik $$q/\hbar$$ za chwilę się przyda):

$$
\psi(\mathbf{x},t) \;\longrightarrow\; \psi'(\mathbf{x},t) = e^{iq\chi(\mathbf{x},t)/\hbar}\,\psi(\mathbf{x},t).
$$

Prawdopodobieństwa się nie zmieniają: $$\lvert\psi'\rvert^2 = \lvert\psi\rvert^2$$
w każdym punkcie. Ale równanie Schrödingera **przestaje** być spełnione,
bo pochodne trafiają w fazę:

$$
\nabla\psi' = e^{iq\chi/\hbar}\left(\nabla\psi + \frac{iq}{\hbar}(\nabla\chi)\,\psi\right).
$$

Pojawia się dodatkowy człon $$\frac{iq}{\hbar}(\nabla\chi)\psi$$, który psuje
wszystko. Podobnie z pochodną po czasie.

Mamy dwie możliwości: zrezygnować z P5 albo **naprawić pochodną**.
Wybieramy to drugie.

## 2.3. Pochodna kowariantna — pojawiają się potencjały

Pomysł: zamiast zwykłej pochodnej $$\nabla$$ używajmy „poprawionej”
pochodnej, w której jest nowe pole $$\mathbf{A}(\mathbf{x},t)$$, a to pole
też zmienia się przy zmianie fazy — dokładnie tak, żeby zjeść niechciany
człon. Definiujemy

$$
\mathbf{D} = \nabla - \frac{iq}{\hbar}\mathbf{A},
\qquad
D_t = \frac{\partial}{\partial t} + \frac{iq}{\hbar}\phi ,
$$

gdzie $$\mathbf{A}$$ (pole wektorowe) i $$\phi$$ (pole skalarne) to nowe
pola. Żądamy, żeby przy zmianie fazy zmieniały się tak:

$$
\mathbf{A} \to \mathbf{A}' = \mathbf{A} + \nabla\chi,
\qquad
\phi \to \phi' = \phi - \frac{\partial\chi}{\partial t}.
$$

**Sprawdźmy, że to działa** (dla części przestrzennej):

$$
\begin{aligned}
\mathbf{D}'\psi' &= \left(\nabla - \frac{iq}{\hbar}\mathbf{A} - \frac{iq}{\hbar}\nabla\chi\right)\left(e^{iq\chi/\hbar}\psi\right) \\
&= e^{iq\chi/\hbar}\left(\nabla\psi + \frac{iq}{\hbar}(\nabla\chi)\psi - \frac{iq}{\hbar}\mathbf{A}\psi - \frac{iq}{\hbar}(\nabla\chi)\psi\right) \\
&= e^{iq\chi/\hbar}\,\mathbf{D}\psi .
\end{aligned}
$$

Niechciane człony się skróciły. Tak samo dla czasu:

$$
D_t'\psi' = e^{iq\chi/\hbar}\left(\partial_t\psi + \frac{iq}{\hbar}(\partial_t\chi)\psi + \frac{iq}{\hbar}\phi\,\psi - \frac{iq}{\hbar}(\partial_t\chi)\psi\right) = e^{iq\chi/\hbar}\,D_t\psi .
$$

Pochodna kowariantna $$D\psi$$ zmienia się „tak jak $$\psi$$” — tylko o fazę.
Słowo „kowariantna” znaczy właśnie to.

> **To jest najważniejsza myśl całego projektu.** Żeby symetria mogła być
> lokalna, potrzebne jest nowe pole, które „przenosi informację o fazie”
> z punktu do punktu. Matematycy nazywają je *koneksją*, fizycy
> *polem cechowania*. Za chwilę okaże się, że $$\phi$$ i $$\mathbf{A}$$ to
> dokładnie potencjał elektryczny i potencjał wektorowy.

## 2.4. Równanie Schrödingera z cechowaniem

Bierzemy równanie Schrödingera cząstki swobodnej i wymieniamy wszystkie
pochodne na kowariantne:

$$
i\hbar\,D_t\psi = -\frac{\hbar^2}{2m}\,\mathbf{D}^2\psi .
$$

Rozpisujmy. Lewa strona: $$i\hbar D_t\psi = i\hbar\,\partial_t\psi - q\phi\,\psi$$.
Prawa strona: zauważmy, że $$-i\hbar\mathbf{D} = -i\hbar\nabla - q\mathbf{A} = \mathbf{p} - q\mathbf{A}$$,
więc $$-\hbar^2\mathbf{D}^2 = (\mathbf{p} - q\mathbf{A})^2$$. Razem:

$$
\boxed{\; i\hbar\,\frac{\partial\psi}{\partial t} = \left[\frac{(\mathbf{p} - q\mathbf{A})^2}{2m} + q\phi\right]\psi \;}
$$

To jest **dokładnie** hamiltonian cząstki naładowanej w polu
elektromagnetycznym, który zna się z mechaniki klasycznej (tzw. minimalne
sprzężenie). Nie włożyliśmy go — wyszedł z żądania lokalnej symetrii.
Potencjał $$V$$ z rozdziału 1 dostał konkretną postać $$q\phi$$.

## 2.5. Co jest fizyczne? Pola E i B

Pola $$\mathbf{A}$$ i $$\phi$$ zmieniają się przy zmianie cechowania
(wyborze $$\chi$$), więc same nie są bezpośrednio mierzalne. Szukamy
kombinacji, które się **nie** zmieniają.

Elegancki sposób: policzmy, czy pochodne kowariantne komutują. Zwykłe
pochodne komutują ($$\partial_x\partial_y = \partial_y\partial_x$$), ale
kowariantne niekoniecznie:

$$
[D_x, D_y]\,\psi = -\frac{iq}{\hbar}\left(\partial_x A_y - \partial_y A_x\right)\psi = -\frac{iq}{\hbar}\,B_z\,\psi,
$$

$$
[D_t, D_x]\,\psi = \frac{iq}{\hbar}\left(-\partial_t A_x - \partial_x\phi\right)\psi = \frac{iq}{\hbar}\,E_x\,\psi .
$$

(Rachunek: rozpisz oba iloczyny, człony z drugimi pochodnymi $$\psi$$ i z
iloczynami pól się skracają, zostają tylko pochodne pól.) Ponieważ
$$D\psi$$ zmienia się tylko o fazę, komutator też — więc współczynniki
po prawej stronie są **niezmiennicze**. Nazywamy je:

$$
\boxed{\; \mathbf{B} = \nabla\times\mathbf{A},
\qquad
\mathbf{E} = -\nabla\phi - \frac{\partial\mathbf{A}}{\partial t} \;}
$$

Łatwo sprawdzić bezpośrednio: $$\nabla\times\nabla\chi = 0$$, a w
$$\mathbf{E}$$ człony $$\nabla\partial_t\chi$$ się skracają.

**Interpretacja geometryczna.** Komutator pochodnych kowariantnych mierzy,
o ile zmienia się faza, gdy obejdziemy małą pętlę. Dla pętli w płaszczyźnie
$$xy$$ funkcja falowa wraca z dodatkową fazą

$$
\Delta\alpha = \frac{q}{\hbar}\oint\mathbf{A}\cdot d\mathbf{l} = \frac{q}{\hbar}\,\Phi_B ,
$$

gdzie $$\Phi_B$$ to strumień pola magnetycznego przez pętlę. To jest
**efekt Aharonova–Bohma**, potwierdzony eksperymentalnie: elektrony
obchodzące solenoid czują strumień magnetyczny, nawet jeśli w miejscu,
przez które przechodzą, $$\mathbf{B} = 0$$. Pole $$\mathbf{B}$$ to
„krzywizna” przestrzeni faz.

## 2.6. Siła Lorentza

Czy $$\mathbf{E}$$ i $$\mathbf{B}$$ naprawdę działają na cząstkę jak pola
elektryczne i magnetyczne? Sprawdźmy, licząc przyspieszenie (twierdzenie
Ehrenfesta, jak w 1.6).

Prędkość to $$\mathbf{v} = \frac{i}{\hbar}[H, \mathbf{x}] = (\mathbf{p} - q\mathbf{A})/m$$.
Uwaga: to **nie** jest $$\mathbf{p}/m$$! Składowe prędkości nie komutują:

$$
[v_i, v_j] = \frac{i\hbar q}{m^2}\,\varepsilon_{ijk}B_k .
$$

Hamiltonian to $$H = \frac{m}{2}\mathbf{v}^2 + q\phi$$. Licząc
$$m\frac{d\mathbf{v}}{dt} = m\left(\frac{i}{\hbar}[H,\mathbf{v}] + \frac{\partial\mathbf{v}}{\partial t}\right)$$
(gdzie $$\partial_t\mathbf{v} = -\frac{q}{m}\partial_t\mathbf{A}$$) i używając
powyższego komutatora, dostajemy:

$$
\boxed{\; m\,\frac{d\mathbf{v}}{dt} = q\,\mathbf{E} + \frac{q}{2}\left(\mathbf{v}\times\mathbf{B} - \mathbf{B}\times\mathbf{v}\right) \;}
$$

Symetryzacja w drugim członie jest potrzebna, bo $$\mathbf{v}$$ i
$$\mathbf{B}(\mathbf{x})$$ są operatorami, które nie komutują. W granicy
klasycznej obie wersje są równe i dostajemy znaną **siłę Lorentza**
$$\mathbf{F} = q(\mathbf{E} + \mathbf{v}\times\mathbf{B})$$.

## 2.7. Połowa równań Maxwella — za darmo

Z samych definicji $$\mathbf{E}$$ i $$\mathbf{B}$$ przez potencjały wynikają
dwa równania, bez żadnej dodatkowej fizyki:

$$
\nabla\cdot\mathbf{B} = \nabla\cdot(\nabla\times\mathbf{A}) = 0,
$$

$$
\nabla\times\mathbf{E} = -\nabla\times\nabla\phi - \frac{\partial}{\partial t}\nabla\times\mathbf{A} = -\frac{\partial\mathbf{B}}{\partial t}.
$$

$$
\boxed{\; \nabla\cdot\mathbf{B} = 0, \qquad \nabla\times\mathbf{E} = -\frac{\partial\mathbf{B}}{\partial t} \;}
$$

Brak monopoli magnetycznych i prawo Faradaya to **tożsamości
geometryczne** (tzw. tożsamości Bianchiego). Nie mówią nic o tym, jak pole
jest wytwarzane — tylko o tym, że pochodzi z potencjałów.

## 2.8. Druga połowa — pole ma własną dynamikę

Do tej pory $$\mathbf{A}$$ i $$\phi$$ były zadanym tłem. Ale skoro są polami,
to powinny mieć własne równania ruchu. Zapiszemy je przez działanie (P6).
Działanie całego układu ma dwie części:

$$
S = S_{\text{materia}}[\psi, \mathbf{A}, \phi] + S_{\text{pole}}[\mathbf{A}, \phi].
$$

**Jaka może być $$S_{\text{pole}}$$?** Wymagania:

1. **Niezmienniczość cechowania** (P5) — więc zbudowana z $$\mathbf{E}$$ i
   $$\mathbf{B}$$, nie z gołych potencjałów.
2. **Niezmienniczość obrotowa** (P4) — więc skalary: $$\mathbf{E}^2$$,
   $$\mathbf{B}^2$$, $$\mathbf{E}\cdot\mathbf{B}$$.
3. **Najprostsza** (P6) — najniższa potęga pól, która daje nietrywialną
   dynamikę, czyli kwadratowa. Wtedy równania są liniowe i pola spełniają
   zasadę superpozycji.

Człon $$\mathbf{E}\cdot\mathbf{B}$$ okazuje się pełną pochodną (nie wpływa na
równania ruchu), więc zostaje:

$$
S_{\text{pole}} = \int dt\,d^3x\;\left(\frac{\varepsilon_0}{2}\mathbf{E}^2 - \frac{1}{2\mu_0}\mathbf{B}^2\right).
$$

Dwie stałe $$\varepsilon_0$$, $$\mu_0$$ są dodatnie, żeby energia pola
$$\frac{\varepsilon_0}{2}E^2 + \frac{1}{2\mu_0}B^2$$ była dodatnia.
Na tym etapie ich **stosunek jest dowolny** — to nowa stała przyrody.
Zapamiętajmy to.

**Część materii.** Działanie, z którego wynika równanie Schrödingera
z cechowaniem (2.4), to

$$
S_{\text{materia}} = \int dt\,d^3x\;\left(\frac{i\hbar}{2}\left(\psi^* D_t\psi - \psi\,(D_t\psi)^*\right) - \frac{\hbar^2}{2m}(\mathbf{D}\psi)^*\cdot(\mathbf{D}\psi)\right).
$$

Nie musimy go analizować w całości. Wystarczy wiedzieć, jak zależy od
$$\phi$$ i $$\mathbf{A}$$. Bezpośrednie zróżniczkowanie daje:

$$
\frac{\delta S_{\text{materia}}}{\delta\phi} = -q\lvert\psi\rvert^2 \equiv -\rho,
\qquad
\frac{\delta S_{\text{materia}}}{\delta\mathbf{A}} = \frac{q}{m}\,\mathrm{Re}\left(\psi^*(-i\hbar\nabla - q\mathbf{A})\psi\right) \equiv \mathbf{J}.
$$

To są gęstość ładunku i gęstość prądu — prąd prawdopodobieństwa z 1.5
pomnożony przez $$q$$, z poprawką $$\mathbf{p} \to \mathbf{p} - q\mathbf{A}$$.
Czyli materia „widzi” pole przez człon $$\int(-\rho\phi + \mathbf{J}\cdot\mathbf{A})$$.

### Wariacja po $$\phi$$ → prawo Gaussa

$$\phi$$ występuje w $$S_{\text{pole}}$$ tylko przez $$\mathbf{E} = -\nabla\phi - \partial_t\mathbf{A}$$.
Zmieniamy $$\phi \to \phi + \delta\phi$$:

$$
\delta S = \int\left(\varepsilon_0\,\mathbf{E}\cdot(-\nabla\delta\phi) - \rho\,\delta\phi\right)
= \int\left(\varepsilon_0\,\nabla\cdot\mathbf{E} - \rho\right)\delta\phi ,
$$

(całkowanie przez części, człony brzegowe znikają). Żądanie $$\delta S = 0$$
dla każdego $$\delta\phi$$ daje

$$
\boxed{\; \nabla\cdot\mathbf{E} = \frac{\rho}{\varepsilon_0} \;}
$$

### Wariacja po $$\mathbf{A}$$ → prawo Ampère'a–Maxwella

$$\mathbf{A}$$ występuje w trzech miejscach: w $$\mathbf{E}$$ (przez
$$-\partial_t\mathbf{A}$$), w $$\mathbf{B} = \nabla\times\mathbf{A}$$ i w
członie z prądem. Po kolei:

- Z $$\frac{\varepsilon_0}{2}E^2$$: $$\varepsilon_0\mathbf{E}\cdot(-\partial_t\delta\mathbf{A})$$,
  po całkowaniu przez części w czasie: $$+\varepsilon_0(\partial_t\mathbf{E})\cdot\delta\mathbf{A}$$.
- Z $$-\frac{1}{2\mu_0}B^2$$: $$-\frac{1}{\mu_0}\mathbf{B}\cdot(\nabla\times\delta\mathbf{A})$$.
  Z tożsamości $$\mathbf{B}\cdot(\nabla\times\delta\mathbf{A}) = \delta\mathbf{A}\cdot(\nabla\times\mathbf{B}) + \nabla\cdot(\delta\mathbf{A}\times\mathbf{B})$$
  i po odrzuceniu dywergencji: $$-\frac{1}{\mu_0}(\nabla\times\mathbf{B})\cdot\delta\mathbf{A}$$.
- Z materii: $$\mathbf{J}\cdot\delta\mathbf{A}$$.

Suma musi znikać:

$$
\boxed{\; \nabla\times\mathbf{B} = \mu_0\mathbf{J} + \mu_0\varepsilon_0\,\frac{\partial\mathbf{E}}{\partial t} \;}
$$

Mamy komplet **czterech równań Maxwella**, łącznie z prądem przesunięcia
Maxwella, który historycznie był „zgadnięty”.

## 2.9. Spójność: zachowanie ładunku jest konieczne

Jest jeszcze jedna piękna rzecz. Człon sprzężenia $$\int(-\rho\phi + \mathbf{J}\cdot\mathbf{A})$$
musi być niezmienniczy przy zmianie cechowania
$$\phi \to \phi - \partial_t\chi$$, $$\mathbf{A} \to \mathbf{A} + \nabla\chi$$.
Zmiana wynosi

$$
\int\left(\rho\,\partial_t\chi + \mathbf{J}\cdot\nabla\chi\right)
= -\int\chi\left(\partial_t\rho + \nabla\cdot\mathbf{J}\right)
$$

(znowu całkowanie przez części). To jest zero dla dowolnego $$\chi$$
**wtedy i tylko wtedy**, gdy ładunek jest zachowany. A to wiemy z
rozdziału 1 — równanie ciągłości wynika z równania Schrödingera.

Wszystko się zazębia: symetria fazowa daje zachowanie ładunku, a
zachowanie ładunku jest warunkiem spójności elektromagnetyzmu. Można to też
sprawdzić z samych równań Maxwella: dywergencja prawa Ampère'a–Maxwella
plus prawo Gaussa dają $$\partial_t\rho + \nabla\cdot\mathbf{J} = 0$$.

## 2.10. Światło — i pierwsza rysa

Weźmy próżnię ($$\rho = 0$$, $$\mathbf{J} = 0$$). Obliczmy rotację prawa
Faradaya i użyjmy tożsamości
$$\nabla\times(\nabla\times\mathbf{E}) = \nabla(\nabla\cdot\mathbf{E}) - \nabla^2\mathbf{E}$$:

$$
-\nabla^2\mathbf{E} = -\frac{\partial}{\partial t}\nabla\times\mathbf{B} = -\mu_0\varepsilon_0\,\frac{\partial^2\mathbf{E}}{\partial t^2}.
$$

Czyli

$$
\nabla^2\mathbf{E} = \frac{1}{c^2}\frac{\partial^2\mathbf{E}}{\partial t^2},
\qquad
c = \frac{1}{\sqrt{\varepsilon_0\mu_0}} .
$$

To jest równanie falowe. Pole elektromagnetyczne rozchodzi się jako fala
z prędkością $$c$$. Gdy podstawimy zmierzone $$\varepsilon_0$$ i $$\mu_0$$,
wychodzi $$c \approx 3\cdot 10^8$$ m/s — prędkość światła. **Światło jest
falą elektromagnetyczną.** Ta „dowolna” stała z sekcji 2.8 to prędkość
światła.

**A teraz problem.** W równaniu falowym $$c$$ jest stałą — nie zależy od
tego, jak porusza się obserwator. Ale przy transformacji Galileusza
$$x' = x - vt$$ prędkości się dodają, więc fala biegnąca z prędkością $$c$$
w jednym układzie biegłaby z $$c - v$$ w innym. Równania Maxwella **nie są
niezmiennicze względem transformacji Galileusza**.

Mamy więc konflikt dwóch rzeczy, które wyprowadziliśmy z tych samych zasad:

- mechanika kwantowa z rozdziału 1 używała zasady względności Galileusza,
- elektromagnetyzm z rozdziału 2 jej nie spełnia.

Coś trzeba poprawić. Okaże się, że poprawić trzeba Galileusza, a nie
Maxwella — i to jest temat rozdziału 3 (szczególna teoria względności).

## 2.11. Fotony (zapowiedź)

Każdy mod fali (ustalony wektor falowy i polaryzacja) to matematycznie
oscylator harmoniczny. Jeśli pole jest kwantowe (a P1 mówi, że wszystko
jest kwantowe), to energia każdego modu może wynosić tylko
$$\hbar\omega(n + \tfrac12)$$. Kwant tej energii, $$\hbar\omega$$, to
**foton**. Szczegóły — w rozdziale o kwantowej teorii pola.

## Co włożyliśmy, co dostaliśmy

> **Włożyliśmy:**
> - wszystko z rozdziału 1,
> - P5: symetria fazowa ma być lokalna,
> - P6: dynamika pola ma być najprostsza możliwa (kwadratowa w polach),
> - wartości $$q$$, $$\varepsilon_0$$, $$\mu_0$$ — z doświadczenia.
>
> **Dostaliśmy:**
> - konieczność istnienia potencjałów $$\phi$$, $$\mathbf{A}$$ i ich transformację cechowania,
> - hamiltonian cząstki naładowanej $$(\mathbf{p} - q\mathbf{A})^2/2m + q\phi$$,
> - pola $$\mathbf{E}$$, $$\mathbf{B}$$ jako „krzywiznę” i efekt Aharonova–Bohma,
> - siłę Lorentza,
> - wszystkie cztery równania Maxwella (dwa jako tożsamości, dwa z działania),
> - zachowanie ładunku jako warunek spójności,
> - fale elektromagnetyczne poruszające się z prędkością $$c = 1/\sqrt{\varepsilon_0\mu_0}$$,
> - **sprzeczność z zasadą względności Galileusza** — motor następnego rozdziału.

> **✅ Ustalona fizyka.** Wszystko w tym rozdziale to standardowa fizyka
> (teoria cechowania U(1), Weyl 1929). Nowe jest tylko ułożenie.

## Otwarte sprawy

- **Dlaczego ładunek jest skwantowany?** Wszystkie znane ładunki to
  wielokrotności $$e/3$$. Nic w tym rozdziale tego nie wymusza. Możliwe
  wyjaśnienia: monopole magnetyczne (argument Diraca) albo wielka unifikacja.
  Wrócimy do tego.
- **Dlaczego akurat U(1)?** Faza to najprostsza symetria wewnętrzna. Co
  jeśli funkcja falowa ma kilka składowych i symetria je miesza? Wtedy
  dostaniemy oddziaływania słabe i silne — rozdział 5.
- **Sprzeczność z Galileuszem** — rozdział 3.
