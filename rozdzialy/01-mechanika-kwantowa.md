---
layout: default
title: "Rozdział 1: Mechanika kwantowa"
permalink: /rozdzialy/mechanika-kwantowa/
---

Cel rozdziału: z postulatów P1–P4 wyprowadzić równanie Schrödingera,
postać operatora pędu, komutator $$[x,p]=i\hbar$$, hamiltonian cząstki
swobodnej i granicę klasyczną. Nie wkładamy ręcznie żadnego z tych wzorów.

Plan jest taki: **każda symetria ciągła ma swój generator** (operator
hermitowski). Generator przesunięcia w czasie nazwiemy energią, generator
przesunięcia w przestrzeni — pędem. Cała mechanika kwantowa to
w zasadzie relacje między tymi generatorami.

## 1.1. Upływ czasu jest operatorem unitarnym

Weźmy stan $$\lvert\psi(0)\rangle$$ i pozwólmy mu ewoluować przez czas
$$t$$. Oznaczmy wynik $$\lvert\psi(t)\rangle = U(t)\lvert\psi(0)\rangle$$.

Co wiemy o $$U(t)$$?

1. **Liniowość** (P1): jeśli ewolucja ma szanować superpozycję, to
   $$U(a\psi_1 + b\psi_2) = aU\psi_1 + bU\psi_2$$.
2. **Zachowanie prawdopodobieństwa** (P2): całkowite prawdopodobieństwo
   musi pozostać równe 1, więc $$\langle\psi(t)\vert\psi(t)\rangle = \langle\psi(0)\vert\psi(0)\rangle$$
   dla każdego stanu. To oznacza $$U^\dagger U = 1$$, czyli $$U$$ jest unitarny.
3. **Jednorodność czasu** (P4): ewolucja o $$t_1$$, a potem o $$t_2$$
   to to samo co ewolucja o $$t_1+t_2$$ — prawa fizyki nie zależą od tego,
   kiedy zaczynamy zegar:

$$
U(t_1 + t_2) = U(t_2)\,U(t_1), \qquad U(0) = 1 .
$$

To jest tzw. jednoparametrowa grupa unitarna. Teraz kluczowy krok.

## 1.2. Generator czasu i równanie Schrödingera

Weźmy bardzo mały czas $$\varepsilon$$. Ponieważ $$U(0)=1$$, a ewolucja jest
ciągła, możemy napisać rozwinięcie

$$
U(\varepsilon) = 1 - \frac{i}{\hbar}\,\varepsilon\, H + O(\varepsilon^2),
$$

gdzie $$H$$ to *jakiś* operator (czynnik $$-i/\hbar$$ to na razie tylko
umowa — za chwilę wyjaśnimy, po co). Warunek unitarności do pierwszego rzędu
w $$\varepsilon$$:

$$
U^\dagger U = \left(1 + \tfrac{i}{\hbar}\varepsilon H^\dagger\right)\left(1 - \tfrac{i}{\hbar}\varepsilon H\right)
= 1 + \tfrac{i}{\hbar}\varepsilon\,(H^\dagger - H) + O(\varepsilon^2) = 1 .
$$

Zatem $$H^\dagger = H$$ — **generator jest hermitowski**. To właśnie dlatego
wyciągnęliśmy $$i$$: bez niego $$H$$ byłby antyhermitowski. Hermitowskie
operatory mają rzeczywiste wartości własne, więc $$H$$ może być wielkością
mierzalną.

Teraz pochodna stanu po czasie:

$$
\frac{d}{dt}\lvert\psi(t)\rangle
= \lim_{\varepsilon\to 0}\frac{U(\varepsilon) - 1}{\varepsilon}\lvert\psi(t)\rangle
= -\frac{i}{\hbar} H \lvert\psi(t)\rangle .
$$

Mnożąc przez $$i\hbar$$:

$$
\boxed{\; i\hbar\,\frac{d}{dt}\lvert\psi(t)\rangle = H\,\lvert\psi(t)\rangle \;}
$$

To jest **równanie Schrödingera**. Wyszło z trzech rzeczy: liniowości,
zachowania prawdopodobieństwa i jednorodności czasu. Rozwiązanie formalne to
$$U(t) = e^{-iHt/\hbar}$$ (twierdzenie Stone'a mówi, że *każda* ciągła
jednoparametrowa grupa unitarna ma taką postać).

**Po co $$\hbar$$?** Wykładnik musi być bezwymiarowy. Jeśli chcemy, żeby $$H$$
miał wymiar energii (a zaraz zobaczymy, że chcemy), to potrzebujemy stałej o
wymiarze energia × czas. To jest $$\hbar$$. Jej wartość jest kwestią
doświadczenia — teoria mówi tylko, że *jakaś* taka stała musi istnieć.

**Dlaczego $$H$$ to energia?** Bo jest zachowany. Wartość oczekiwana dowolnego
operatora $$A$$ (niezależnego jawnie od czasu) zmienia się tak:

$$
\frac{d}{dt}\langle A\rangle = \frac{i}{\hbar}\langle [H, A] \rangle .
$$

(Wystarczy zróżniczkować $$\langle\psi\vert A\vert\psi\rangle$$ i użyć
równania Schrödingera oraz jego sprzężenia.) Dla $$A = H$$ komutator jest zerem,
więc $$\langle H\rangle$$ jest stałe w czasie. Wielkość zachowana dzięki
jednorodności czasu to — z twierdzenia Noether w mechanice klasycznej —
właśnie energia.

> **Ogólna lekcja.** Jeśli operator $$G$$ komutuje z $$H$$, to $$\langle G\rangle$$
> jest zachowane. To kwantowa wersja twierdzenia Noether: symetria ⇔ prawo
> zachowania. Będziemy z tego korzystać na każdym kroku.

## 1.3. Generator przesunięć — pęd

Teraz to samo dla przestrzeni. Niech $$T(a)$$ przesuwa układ o $$a$$ wzdłuż
osi $$x$$. Jednorodność przestrzeni (P4) i P3 dają dokładnie tę samą strukturę
co dla czasu: $$T(a)$$ jest unitarny, $$T(a+b) = T(a)T(b)$$, więc

$$
T(a) = e^{-i a p/\hbar}
$$

dla pewnego hermitowskiego operatora $$p$$. **Definiujemy pęd jako generator
przesunięć.** (Znak minus to konwencja, dobrana tak, żeby $$p$$ wyszedł
„w dobrą stronę”.)

Jak $$p$$ działa na funkcję falową $$\psi(x) = \langle x\vert\psi\rangle$$?
Przesunięcie układu o $$a$$ w prawo oznacza, że nowa funkcja w punkcie $$x$$
ma wartość, którą stara miała w punkcie $$x-a$$:

$$
\big(T(a)\psi\big)(x) = \psi(x - a) = \psi(x) - a\,\frac{d\psi}{dx} + \dots
$$

Z drugiej strony, dla małego $$a$$: $$T(a)\psi = \psi - \frac{i a}{\hbar} p\,\psi + \dots$$
Porównując wyrazy liniowe w $$a$$:

$$
\boxed{\; p = -i\hbar\,\frac{d}{dx} \;}
$$

W trzech wymiarach $$\mathbf{p} = -i\hbar\nabla$$.

### Komutator $$[x,p]$$

Operator położenia $$x$$ mnoży funkcję przez $$x$$. Policzmy, jak $$x$$ i $$p$$
nie komutują, działając na dowolną funkcję $$\psi$$:

$$
[x, p]\,\psi = x\left(-i\hbar\,\frac{d\psi}{dx}\right) - \left(-i\hbar\,\frac{d}{dx}\right)(x\psi)
= -i\hbar\, x\psi' + i\hbar\,(\psi + x\psi') = i\hbar\,\psi .
$$

$$
\boxed{\; [x, p] = i\hbar \;}
$$

To nie jest postulat — to **wynik** tego, że pęd generuje przesunięcia,
a przesunięcia zmieniają położenie. Z tego komutatora wynika już zasada
nieoznaczoności $$\Delta x\,\Delta p \ge \hbar/2$$ (standardowy dowód z
nierówności Cauchy'ego–Schwarza).

## 1.4. Jaki jest hamiltonian? Zasada względności Galileusza

Do tej pory nie wiemy, *jaki* jest $$H$$. Ustalmy go dla jednej cząstki
swobodnej (bez sił).

**Krok 1. Jednorodność przestrzeni.** Cząstka swobodna nie wyróżnia żadnego
punktu, więc jej energia nie zależy od położenia: $$[H, p] = 0$$. Wtedy $$H$$
musi być funkcją samego pędu: $$H = f(\mathbf{p})$$.

**Krok 2. Izotropia.** Żaden kierunek nie jest wyróżniony, więc
$$f$$ zależy tylko od $$\mathbf{p}^2$$.

**Krok 3. Zasada względności (Galileusza).** Przejście do układu
poruszającego się z prędkością $$\mathbf{v}$$ (tzw. *boost*) to też symetria,
więc ma swój generator $$\mathbf{K}$$. Czego od niego chcemy?

- Boost zmienia pęd o stałą: $$\mathbf{p} \to \mathbf{p} + m\mathbf{v}$$.
  Zapisane przez generator: $$[K_i, p_j] = i\hbar\, m\,\delta_{ij}$$.
  **To jest definicja masy** $$m$$ — współczynnik mówiący, jak bardzo pęd
  zmienia się przy zmianie układu odniesienia.
- W chwili $$t=0$$ ten warunek spełnia $$\mathbf{K} = m\mathbf{x}$$
  (sprawdź z $$[x,p]=i\hbar$$).
- Ale w chwili $$t$$ boost musi też przesunąć cząstkę o $$\mathbf{v}t$$.
  Dlatego w obrazie Heisenberga generator boostu to
  $$\mathbf{K}(t) = m\mathbf{x} - t\,\mathbf{p}$$.

Boost jest symetrią, więc jego generator musi być zachowany (lekcja z 1.2,
z poprawką na jawną zależność od czasu):

$$
\frac{d\mathbf{K}}{dt} = \frac{i}{\hbar}[H, \mathbf{K}] + \frac{\partial \mathbf{K}}{\partial t}
= \frac{i}{\hbar}[H, m\mathbf{x}] - \mathbf{p} = 0 .
$$

Czyli $$[H, \mathbf{x}] = -\frac{i\hbar}{m}\,\mathbf{p}$$.

Dla $$H = f(\mathbf{p})$$ mamy ogólny wzór
$$[f(\mathbf{p}), x_j] = -i\hbar\,\partial f/\partial p_j$$
(to bezpośredni wniosek z $$[x,p]=i\hbar$$; sprawdź na $$f = p^2$$). Zatem

$$
\frac{\partial f}{\partial p_j} = \frac{p_j}{m}
\quad\Longrightarrow\quad
\boxed{\; H = \frac{\mathbf{p}^2}{2m} \;}
$$

(z dokładnością do stałej, którą możemy wyzerować). Energia kinetyczna
$$p^2/2m$$ **wynika z zasady względności Galileusza**. Nie trzeba jej
„zgadywać” z mechaniki klasycznej.

**Krok 4. Oddziaływania.** Najprostsza rzecz, którą można dodać do $$H$$,
nie psując warunku $$[H, \mathbf{x}] = -i\hbar\mathbf{p}/m$$, to funkcja
położenia $$V(\mathbf{x})$$ (bo komutuje z $$\mathbf{x}$$). Dostajemy
znane równanie:

$$
i\hbar\,\frac{\partial\psi}{\partial t} = -\frac{\hbar^2}{2m}\nabla^2\psi + V(\mathbf{x})\,\psi .
$$

> **⚠️ Uproszczenie.** Pominęliśmy subtelność: w mechanice kwantowej boosty
> Galileusza realizują się tylko „z dokładnością do fazy”
> ($$\psi \to e^{i m\mathbf{v}\cdot\mathbf{x}/\hbar}\psi$$), a masa pojawia się
> jako tzw. ładunek centralny grupy (twierdzenie Bargmanna). Wniosek się
> nie zmienia.

> **Uwaga na przyszłość.** Potencjał $$V$$ włożyliśmy tu ręcznie. W rozdziale 2
> zobaczymy, że przynajmniej część oddziaływań (elektromagnetyczne) **nie**
> musi być wkładana ręcznie — wynika z P5.

## 1.5. Równanie ciągłości — prawdopodobieństwo płynie

Gęstość prawdopodobieństwa to $$\rho = \lvert\psi\rvert^2 = \psi^*\psi$$.
Policzmy jej pochodną po czasie, używając równania Schrödingera i jego
sprzężenia zespolonego
($$-i\hbar\,\partial_t\psi^* = -\frac{\hbar^2}{2m}\nabla^2\psi^* + V\psi^*$$,
bo $$V$$ jest rzeczywisty):

$$
\frac{\partial\rho}{\partial t} = \psi^*\partial_t\psi + \psi\,\partial_t\psi^*
= \frac{i\hbar}{2m}\left(\psi^*\nabla^2\psi - \psi\nabla^2\psi^*\right).
$$

Człony z $$V$$ się skróciły. Wyrażenie w nawiasie to dywergencja:
$$\psi^*\nabla^2\psi - \psi\nabla^2\psi^* = \nabla\cdot(\psi^*\nabla\psi - \psi\nabla\psi^*)$$.
Definiując **prąd prawdopodobieństwa**

$$
\mathbf{j} = \frac{\hbar}{2mi}\left(\psi^*\nabla\psi - \psi\nabla\psi^*\right)
= \frac{\hbar}{m}\,\mathrm{Im}\left(\psi^*\nabla\psi\right),
$$

dostajemy

$$
\boxed{\; \frac{\partial\rho}{\partial t} + \nabla\cdot\mathbf{j} = 0 \;}
$$

Prawdopodobieństwo nie znika ani się nie pojawia — tylko przepływa. Ten wzór
będzie kluczowy w rozdziale 2: okaże się, że to **zachowanie ładunku
elektrycznego**, i że bez niego elektromagnetyzm byłby niespójny.

## 1.6. Skąd się bierze fizyka klasyczna?

### Twierdzenie Ehrenfesta

Użyjmy wzoru $$\frac{d}{dt}\langle A\rangle = \frac{i}{\hbar}\langle[H,A]\rangle$$
dla $$H = p^2/2m + V(x)$$:

$$
\frac{d\langle x\rangle}{dt} = \frac{\langle p\rangle}{m},
\qquad
\frac{d\langle p\rangle}{dt} = -\left\langle \frac{dV}{dx} \right\rangle .
$$

To są równania Newtona dla wartości średnich. Jeśli paczka falowa jest wąska
w porównaniu ze skalą zmian $$V$$, to $$\langle V'(x)\rangle \approx V'(\langle x\rangle)$$
i środek paczki porusza się dokładnie jak klasyczna cząstka.

### Faza funkcji falowej to działanie

Zapiszmy $$\psi = \sqrt{\rho}\;e^{iS/\hbar}$$, gdzie $$\rho$$ i $$S$$ są
rzeczywiste. Po wstawieniu do równania Schrödingera i rozdzieleniu części
rzeczywistej od urojonej dostajemy dwa równania. Część urojona to równanie
ciągłości z 1.5. Część rzeczywista:

$$
\frac{\partial S}{\partial t} + \frac{(\nabla S)^2}{2m} + V
= \frac{\hbar^2}{2m}\,\frac{\nabla^2\sqrt{\rho}}{\sqrt{\rho}} .
$$

Gdy prawa strona jest zaniedbywalna (granica $$\hbar \to 0$$, czyli skale
działania dużo większe od $$\hbar$$), to jest dokładnie **równanie
Hamiltona–Jacobiego** mechaniki klasycznej, a $$S$$ to klasyczne działanie.
Pęd cząstki to $$\nabla S$$.

### Całki po trajektoriach (tylko idea)

Feynman pokazał, że $$U(t)$$ można zapisać jako sumę po *wszystkich*
trajektoriach od punktu początkowego do końcowego, gdzie każda trajektoria
wnosi amplitudę $$e^{iS[\text{trajektoria}]/\hbar}$$. Gdy $$S \gg \hbar$$,
fazy trajektorii „dalekich od klasycznej” szybko oscylują i się znoszą;
przeżywają tylko te w pobliżu trajektorii, dla której $$\delta S = 0$$.

To znaczy, że **zasada najmniejszego działania nie jest osobnym
postulatem** — jest wnioskiem z mechaniki kwantowej (P6 częściowo wynika z P1–P2).

## Co włożyliśmy, co dostaliśmy

> **Włożyliśmy:**
> - P1 (superpozycja), P2 (reguła Borna), P3 (symetrie są unitarne),
> - P4 w wersji Galileusza (jednorodność czasu i przestrzeni, izotropia, boosty),
> - potencjał $$V(\mathbf{x})$$ — ręcznie,
> - wartość $$\hbar$$ i masy $$m$$ — z doświadczenia.
>
> **Dostaliśmy:**
> - równanie Schrödingera i hermitowskość hamiltonianu,
> - zachowanie energii (i ogólnie: symetria ⇔ prawo zachowania),
> - $$\mathbf{p} = -i\hbar\nabla$$ i $$[x,p] = i\hbar$$ (więc i zasadę nieoznaczoności),
> - $$H = p^2/2m$$ dla cząstki swobodnej,
> - równanie ciągłości dla prawdopodobieństwa,
> - mechanikę klasyczną jako granicę $$\hbar \to 0$$, w tym zasadę najmniejszego działania.

## Otwarte sprawy

- **Problem pomiaru** — nadal tylko reguła P2, bez mechanizmu.
- **Spin** — nie pojawił się, bo nie zajmowaliśmy się dokładnie obrotami.
  Naturalnie wyjdzie w rozdziale 4 (równanie Diraca).
- **Skąd $$V$$?** — częściowa odpowiedź w następnym rozdziale.
- **Galileusz jest tylko przybliżeniem** — w rozdziale 2 dostaniemy teorię,
  która się z nim kłóci.
