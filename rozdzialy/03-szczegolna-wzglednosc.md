---
layout: default
title: "Rozdział 3: Szczególna teoria względności"
permalink: /rozdzialy/szczegolna-wzglednosc/
---

Rozdział 2 skończył się sprzecznością: równania Maxwella przewidują fale
biegnące z prędkością $$c = 1/\sqrt{\varepsilon_0\mu_0}$$, a ta prędkość
nie zależy od ruchu obserwatora. Transformacje Galileusza, których użyliśmy
w rozdziale 1, na to nie pozwalają.

Mamy wybór: albo równania Maxwella są prawdziwe tylko w jednym
uprzywilejowanym układzie („eter”), albo trzeba zmienić transformacje między
układami. Doświadczenie (Michelson–Morley i setki późniejszych testów)
rozstrzyga: eteru nie ma. Zmieniamy więc transformacje, a P4 (zasadę
względności) zostawiamy.

## 3.1. Co musi spełniać nowa transformacja

Szukamy przekształcenia $$(t, x) \to (t', x')$$ między dwoma układami
inercjalnymi, z których drugi porusza się z prędkością $$v$$ wzdłuż $$x$$.
Wymagania:

1. **Liniowość.** Jednorodność czasu i przestrzeni (P4): ruch jednostajny
   ma przechodzić w ruch jednostajny, a żaden punkt nie jest wyróżniony.
2. **Zasada względności.** Przejście odwrotne (od $$S'$$ do $$S$$) wygląda
   tak samo, tylko z $$-v$$.
3. **Stałość $$c$$.** Błysk światła biegnący z prędkością $$c$$ w $$S$$
   biegnie z prędkością $$c$$ także w $$S'$$ (wynik rozdziału 2).

## 3.2. Wyprowadzenie transformacji Lorentza

Z liniowości i tego, że początek układu $$S'$$ ($$x'=0$$) porusza się jak
$$x = vt$$:

$$
x' = \gamma\,(x - vt)
$$

dla jakiegoś współczynnika $$\gamma(v)$$. Z zasady względności przejście
odwrotne ma ten sam współczynnik (izotropia: $$\gamma(-v) = \gamma(v)$$):

$$
x = \gamma\,(x' + vt').
$$

Teraz błysk światła wysłany z początku w chwili $$t = t' = 0$$. W $$S$$:
$$x = ct$$. W $$S'$$ (stałość $$c$$): $$x' = ct'$$. Wstawiamy:

$$
ct' = \gamma\,(c - v)\,t, \qquad ct = \gamma\,(c + v)\,t' .
$$

Mnożymy stronami: $$c^2 tt' = \gamma^2 (c^2 - v^2)\,tt'$$, więc

$$
\boxed{\; \gamma = \frac{1}{\sqrt{1 - v^2/c^2}} \;}
$$

Wyznaczając $$t'$$ z dwóch równań na $$x$$ i $$x'$$, dostajemy

$$
\boxed{\; t' = \gamma\left(t - \frac{v x}{c^2}\right), \qquad x' = \gamma\,(x - vt) \;}
$$

To są **transformacje Lorentza**. Dla $$v \ll c$$ mamy $$\gamma \approx 1$$
i $$vx/c^2 \approx 0$$ — wraca Galileusz. Czyli Galileusz nie był „błędny”,
tylko był przybliżeniem dla małych prędkości.

**Ciekawostka strukturalna.** Można pokazać (Ignatowski 1910), że *same*
wymagania 1–2 plus przyczynowość dają tylko dwie możliwości: Galileusza
albo Lorentza z *jakąś* prędkością graniczną $$c$$. Elektromagnetyzm mówi
nam jedynie, *która* to możliwość i ile wynosi $$c$$.

## 3.3. Czasoprzestrzeń i niezmiennik

Wielkość

$$
s^2 = c^2t^2 - x^2 - y^2 - z^2
$$

jest taka sama we wszystkich układach (sprawdź, wstawiając transformacje).
To tak jak długość wektora przy obrotach — tylko z jednym znakiem minus.
Dlatego wygodnie jest myśleć o **czterowymiarowej czasoprzestrzeni** z
„odległością” $$s^2$$. Zapisujemy:

$$
x^\mu = (ct, x, y, z), \qquad
s^2 = \eta_{\mu\nu}x^\mu x^\nu, \qquad
\eta_{\mu\nu} = \mathrm{diag}(1, -1, -1, -1).
$$

(Sumujemy po powtarzających się indeksach, $$\mu,\nu = 0,1,2,3$$.)
Transformacje Lorentza to dokładnie te przekształcenia liniowe
$$x'^\mu = \Lambda^\mu{}_\nu x^\nu$$, które zachowują $$\eta$$:
$$\Lambda^T\eta\Lambda = \eta$$. Razem z przesunięciami tworzą
**grupę Poincarégo** — to jest poprawiona wersja P4.

Wektor z dolnym indeksem: $$x_\mu = \eta_{\mu\nu}x^\nu = (ct, -\mathbf{x})$$.
Pochodna: $$\partial_\mu = \partial/\partial x^\mu = (\tfrac{1}{c}\partial_t, \nabla)$$.

## 3.4. Pęd i energia: $$E = mc^2$$

Czas własny cząstki (czas na jej zegarku): $$d\tau = ds/c = dt/\gamma$$.
Czteroprędkość $$u^\mu = dx^\mu/d\tau = \gamma(c, \mathbf{v})$$ ma stałą
„długość” $$u_\mu u^\mu = c^2$$. Czteropęd definiujemy jako

$$
p^\mu = m u^\mu = \left(\frac{E}{c}, \mathbf{p}\right), \qquad
E = \gamma m c^2, \qquad \mathbf{p} = \gamma m\mathbf{v}.
$$

Dlaczego $$p^0 c$$ to energia? Bo w rozdziale 1 energia była generatorem
przesunięć w czasie, a pęd — w przestrzeni. Teraz czas i przestrzeń są
składowymi jednego wektora, więc ich generatory też muszą tworzyć jeden
wektor. Niezmiennik daje

$$
\boxed{\; E^2 = (pc)^2 + (mc^2)^2 \;}
$$

Dla cząstki w spoczynku $$E = mc^2$$. Dla małych prędkości:
$$E \approx mc^2 + \frac{p^2}{2m} + \dots$$ — czyli hamiltonian z rozdziału 1
plus stała (której wtedy nie umieliśmy ustalić).

## 3.5. Elektromagnetyzm w czterech wymiarach

Teraz nagroda: równania Maxwella w nowym języku wyglądają prosto.
Potencjały składają się w czterowektor, a ładunek i prąd też:

$$
A^\mu = \left(\frac{\phi}{c}, \mathbf{A}\right), \qquad
J^\mu = (c\rho, \mathbf{J}).
$$

Pochodna kowariantna z rozdziału 2 zapisuje się jako jedno wyrażenie:

$$
D_\mu = \partial_\mu + \frac{iq}{\hbar}A_\mu ,
$$

a transformacja cechowania jako $$A_\mu \to A_\mu - \partial_\mu\chi$$
(znaki wynikają z $$A_\mu = \eta_{\mu\nu}A^\nu = (\phi/c, -\mathbf{A})$$;
sprawdź, że daje to dokładnie wzory z rozdziału 2).

Komutator pochodnych kowariantnych to **tensor pola**:

$$
[D_\mu, D_\nu] = \frac{iq}{\hbar}F_{\mu\nu}, \qquad
F_{\mu\nu} = \partial_\mu A_\nu - \partial_\nu A_\mu .
$$

Jego składowe to $$\mathbf{E}$$ i $$\mathbf{B}$$: $$F_{0i} = E_i/c$$,
$$F_{12} = -B_z$$ itd. (cyklicznie). Pola elektryczne i magnetyczne to
**jeden obiekt** widziany z różnych stron — w innym układzie odniesienia
część $$\mathbf{E}$$ staje się $$\mathbf{B}$$ i odwrotnie.

Działanie pola z rozdziału 2:

$$
\frac{\varepsilon_0}{2}\mathbf{E}^2 - \frac{1}{2\mu_0}\mathbf{B}^2
= -\frac{1}{4\mu_0}F_{\mu\nu}F^{\mu\nu} .
$$

To jest jedyny (poza $$F\tilde F \propto \mathbf{E}\cdot\mathbf{B}$$)
skalar Lorentza kwadratowy w $$F$$. W rozdziale 2 stosunek
$$\varepsilon_0/\mu_0$$ był dowolny; teraz niezmienniczość Lorentza **wymusza**
$$\varepsilon_0\mu_0 = 1/c^2$$. Wolny parametr zniknął.

Wszystkie cztery równania Maxwella:

$$
\boxed{\; \partial_\mu F^{\mu\nu} = \mu_0 J^\nu, \qquad
\partial_\lambda F_{\mu\nu} + \partial_\mu F_{\nu\lambda} + \partial_\nu F_{\lambda\mu} = 0 \;}
$$

Pierwsze to Gauss + Ampère–Maxwell, drugie (tożsamość Bianchiego) to brak
monopoli + Faraday. Zachowanie ładunku: $$\partial_\nu J^\nu = 0$$ wynika z
antysymetrii $$F$$, bo $$\partial_\nu\partial_\mu F^{\mu\nu} = 0$$.

## 3.6. A co z mechaniką kwantową?

Tu zaczyna się kłopot. Równanie Schrödingera ma pierwszą pochodną po czasie
i drugą po przestrzeni — czas i przestrzeń są traktowane różnie, więc nie
może być niezmiennicze względem Lorentza. Trzeba je zastąpić.

Najprostszy pomysł: wziąć $$E^2 = p^2c^2 + m^2c^4$$ i wstawić
$$E \to i\hbar\partial_t$$, $$\mathbf{p} \to -i\hbar\nabla$$:

$$
\left(\frac{1}{c^2}\frac{\partial^2}{\partial t^2} - \nabla^2 + \frac{m^2c^2}{\hbar^2}\right)\psi = 0 .
$$

To **równanie Kleina–Gordona**. Jest niezmiennicze, ale ma dwa problemy:

1. Ma rozwiązania z ujemną energią $$E = -\sqrt{p^2c^2 + m^2c^4}$$, i nic nie
   zabrania cząstce spadać do coraz niższych energii.
2. Wielkość zachowana (odpowiednik $$\lvert\psi\rvert^2$$) nie jest dodatnia,
   więc nie może być gęstością prawdopodobieństwa — łamie P2.

Rozwiązanie tych problemów to **kwantowa teoria pola** — rozdział 4.

## Co włożyliśmy, co dostaliśmy

> **Włożyliśmy:**
> - wynik rozdziału 2 (stała prędkość fal EM),
> - P4 (zasada względności) — zostawiony bez zmian, zmieniona tylko jego realizacja,
> - eksperymentalny brak eteru.
>
> **Dostaliśmy:**
> - transformacje Lorentza, czasoprzestrzeń Minkowskiego, grupę Poincarégo,
> - $$E^2 = p^2c^2 + m^2c^4$$ i $$E = mc^2$$,
> - mechanikę z rozdziału 1 jako granicę $$v \ll c$$,
> - elektromagnetyzm w postaci $$F_{\mu\nu}$$, z $$\varepsilon_0\mu_0 = 1/c^2$$ wymuszonym przez symetrię,
> - **nowy konflikt**: mechanika kwantowa jednej cząstki nie da się pogodzić z Lorentzem.

> **✅ Ustalona fizyka.** Einstein 1905, Minkowski 1908.

## Otwarte sprawy

- Ujemne energie i ujemne „prawdopodobieństwa” — rozdział 4.
- Grawitacja Newtona (natychmiastowe działanie na odległość) też łamie
  Lorentza. To będzie motor rozdziału 6.
