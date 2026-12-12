---
layout: default
title: "Rozdział 8: Grawitacja z termodynamiki splątania"
permalink: /rozdzialy/grawitacja-ze-splatania/
---

Rozdział 7 skończył się tropem: może grawitacji nie trzeba kwantować „od
zera”, bo nie jest fundamentalna — tylko wyłania się z kwantowej struktury
próżni, tak jak ciśnienie gazu wyłania się z ruchu cząsteczek. W tym
rozdziale pokażemy, że to nie jest tylko poetycka metafora: **równania
Einsteina da się wyprowadzić z termodynamiki splątania próżni**, przy
użyciu wyłącznie rzeczy, które już mamy (QFT z rozdziału 4 + pojęcie
geometrii).

To wyprowadzenie pochodzi od Teda Jacobsona (1995). Jest jednym z
najważniejszych wyników, które istnieją na tej ścieżce, i jest zaskakująco
mało znane wśród studentów.

W tym rozdziale $$c = k_B = 1$$, ale $$\hbar$$ zostawiamy jawnie, żeby było
widać, co jest kwantowe.

## 8.1. Próżnia jest splątana

Zacznijmy od czegoś prostego. Para spinów w stanie singletowym

$$
\lvert\Psi\rangle = \frac{1}{\sqrt2}\left(\lvert\uparrow\downarrow\rangle - \lvert\downarrow\uparrow\rangle\right)
$$

jest stanem czystym. Ale jeśli ktoś ma dostęp **tylko** do pierwszego spinu,
to widzi macierz gęstości $$\rho_A = \mathrm{Tr}_B\lvert\Psi\rangle\langle\Psi\rvert = \tfrac12\mathbb{1}$$ —
stan maksymalnie mieszany, z entropią $$S = -\mathrm{Tr}\,\rho_A\ln\rho_A = \ln 2$$.
Ta entropia nie bierze się z niewiedzy o całości (całość znamy dokładnie),
tylko ze **splątania**. To **entropia splątania**.

Próżnia kwantowej teorii pola jest takim stanem dla każdego podziału
przestrzeni na dwie części. Pole w punkcie $$\mathbf{x}$$ i pole w punkcie
$$\mathbf{y}$$ są skorelowane, nawet w próżni (funkcja korelacji
$$\langle 0\vert\phi(\mathbf{x})\phi(\mathbf{y})\vert 0\rangle \ne 0$$). Jeśli
podzielimy przestrzeń płaszczyzną, to stopnie swobody po lewej i po prawej
są splątane.

## 8.2. Prawo pola dla splątania

Ile wynosi entropia splątania obszaru $$V$$ z resztą przestrzeni? W próżni
korelacje są krótkozasięgowe, więc splątane są głównie mody **blisko brzegu**
$$\partial V$$. Liczba takich modów jest proporcjonalna do pola brzegu
podzielonego przez kwadrat najmniejszej długości $$\varepsilon$$, którą teoria
rozróżnia (odcięcie):

$$
S_{\text{splątania}} = \eta\,A, \qquad \eta \sim \frac{1}{\varepsilon^2} .
$$

(Dla jednego pola skalarnego w kuli o promieniu $$R$$ Srednicki 1993
obliczył numerycznie $$S \approx 0{,}30\,R^2/\varepsilon^2$$, czyli
$$S \approx 0{,}024\,A/\varepsilon^2$$; współczynnik zależy od szczegółów
odcięcia. Sami sprawdzamy to prawo numerycznie w rozdziale 9.)

**Pole, a nie objętość** — dokładnie jak entropia czarnej dziury
$$S_{BH} = A/4\ell_P^2$$ z rozdziału 7.3. Jeśli $$\varepsilon \sim \ell_P$$, to
nawet współczynnik się zgadza co do rzędu wielkości. To jest pierwsza
poważna wskazówka (Bombelli i in. 1986, Srednicki 1993), że **entropia
czarnej dziury to entropia splątania pól kwantowych przez horyzont**.

## 8.3. Efekt Unruha: splątanie wygląda jak temperatura

Weźmy obserwatora poruszającego się w próżni z **stałym przyspieszeniem**
$$a$$. Taki obserwator ma horyzont: istnieje obszar czasoprzestrzeni, z którego
światło nigdy go nie dogoni. Widzi więc tylko „prawą połowę” próżni
(tzw. klin Rindlera), a lewa jest dla niego niedostępna — jak drugi spin z
singletu.

Twierdzenie Bisognano–Wichmanna (1975) mówi, jak dokładnie wygląda próżnia
ograniczona do prawej połowy:

$$
\rho_R = \frac{1}{Z}\exp\left(-\frac{2\pi}{\hbar}K\right),
$$

gdzie $$K$$ to generator boostów (rozdział 3). Dla przyspieszonego
obserwatora jego własny czas $$\tau$$ jest związany z parametrem boostu przez
$$\eta_{\text{boost}} = a\tau$$, więc jego hamiltonian to $$H = aK$$. Podstawiając:

$$
\rho_R = \frac{1}{Z}\exp\left(-\frac{H}{T_U}\right),
\qquad
\boxed{\; T_U = \frac{\hbar a}{2\pi} \;}
$$

To jest **rozkład termiczny**. Przyspieszony obserwator widzi próżnię jako
gorący gaz cząstek o temperaturze Unruha $$T_U$$. Ciepło nie bierze się
znikąd — to splątanie próżni przez horyzont, widziane od jednej strony.
(Dla $$a = 9{,}8\ \text{m/s}^2$$: $$T_U \approx 4\cdot 10^{-20}$$ K — dlatego tego
nie czujemy.)

## 8.4. Narzędzie geometryczne: równanie Raychaudhuriego

Potrzebujemy jeszcze jednego faktu z geometrii. Weźmy wiązkę promieni
światła (geodezyjnych zerowych) o wektorze stycznym $$k^a = dx^a/d\lambda$$.
Niech $$\theta$$ oznacza **ekspansję** wiązki: względne tempo zmiany jej
przekroju, $$\theta = \frac{1}{\delta A}\frac{d\,\delta A}{d\lambda}$$.
Krzywizna skupia wiązkę (grawitacja przyciąga). Dokładnie mówi o tym
równanie Raychaudhuriego:

$$
\frac{d\theta}{d\lambda} = -\frac12\theta^2 - \sigma^2 - R_{ab}k^a k^b ,
$$

gdzie $$\sigma$$ to ścinanie wiązki. To czysta geometria — tożsamość, nie
dynamika.

## 8.5. Wyprowadzenie równań Einsteina

Teraz składamy klocki. Strategia: zakładamy, że **dla każdego lokalnego
horyzontu** zachodzi zwykła termodynamika, $$\delta Q = T\,\delta S$$, gdzie:

- $$T = T_U$$ — temperatura Unruha (8.3),
- $$S = \eta A$$ — entropia splątania przez horyzont (8.2),
- $$\delta Q$$ — energia materii przepływająca przez horyzont.

Nic więcej. W szczególności **nie zakładamy** równań Einsteina.

**Krok 1. Lokalny horyzont.** Wybierzmy dowolny punkt $$p$$ i dowolny
kierunek świetlny $$k^a$$ w $$p$$. Zgodnie z zasadą równoważności blisko $$p$$
czasoprzestrzeń jest prawie płaska, więc możemy zbudować przyspieszonego
obserwatora, dla którego wiązka promieni przechodzących przez $$p$$ w
kierunku $$k^a$$ jest horyzontem. Wybieramy wiązkę tak, że w $$p$$:
$$\theta = 0$$ i $$\sigma = 0$$ (horyzont jest tam „chwilowo w równowadze”).
Parametr afiniczny $$\lambda$$ wybieramy tak, że $$\lambda = 0$$ w $$p$$, a
$$\lambda < 0$$ wcześniej.

**Krok 2. Ciepło.** Energia, którą obserwator przypisuje materii
przechodzącej przez horyzont, liczy się względem jego generatora czasu —
boostu. Blisko horyzontu wektor boostu to $$\chi^a \approx -\kappa\lambda\,k^a$$,
gdzie $$\kappa$$ to przyspieszenie (tzw. grawitacja powierzchniowa). Element
horyzontu to $$d\Sigma^b = k^b\,d\lambda\,dA$$. Zatem

$$
\delta Q = \int T_{ab}\,\chi^a\,d\Sigma^b = -\kappa\int\lambda\,T_{ab}k^a k^b\,d\lambda\,dA .
$$

(Ponieważ $$\lambda < 0$$, dla zwykłej materii $$\delta Q > 0$$.)

**Krok 3. Entropia.** Przepływ energii zakrzywia czasoprzestrzeń i zmienia
pole horyzontu. Z Raychaudhuriego, do pierwszego rzędu w $$\lambda$$ (człony
$$\theta^2$$ i $$\sigma^2$$ są drugiego rzędu, bo w $$p$$ obie wielkości znikają):

$$
\theta(\lambda) \approx -\lambda\,R_{ab}k^a k^b,
\qquad
\delta A = \int\theta\,d\lambda\,dA = -\int\lambda\,R_{ab}k^a k^b\,d\lambda\,dA .
$$

**Krok 4. Clausius.** $$\delta Q = T\,\delta S$$ z $$T = \hbar\kappa/2\pi$$ i
$$\delta S = \eta\,\delta A$$:

$$
-\kappa\int\lambda\,T_{ab}k^a k^b\,d\lambda\,dA
= \frac{\hbar\kappa}{2\pi}\,\eta\left(-\int\lambda\,R_{ab}k^a k^b\,d\lambda\,dA\right).
$$

$$\kappa$$ się skraca (!). Ponieważ to ma zachodzić dla każdego punktu i
każdego kawałka horyzontu, równe muszą być funkcje podcałkowe:

$$
T_{ab}k^a k^b = \frac{\hbar\eta}{2\pi}\,R_{ab}k^a k^b
\quad\text{dla każdego wektora zerowego } k^a .
$$

**Krok 5. Od „dla każdego $$k$$” do równania tensorowego.** Jeśli dwa
symetryczne tensory dają to samo na wszystkich wektorach zerowych, to
różnią się co najwyżej o wielokrotność metryki (bo $$g_{ab}k^ak^b = 0$$):

$$
\frac{2\pi}{\hbar\eta}\,T_{ab} = R_{ab} + f\,g_{ab}
$$

dla pewnej funkcji $$f$$. Teraz używamy zachowania energii
$$\nabla^a T_{ab} = 0$$ i tożsamości Bianchiego $$\nabla^a R_{ab} = \tfrac12\nabla_b R$$:

$$
0 = \tfrac12\nabla_b R + \nabla_b f
\quad\Rightarrow\quad
f = -\tfrac12 R + \Lambda ,
$$

gdzie $$\Lambda$$ to **stała całkowania**. Wynik:

$$
\boxed{\; R_{ab} - \frac12 R\,g_{ab} + \Lambda g_{ab} = \frac{2\pi}{\hbar\eta}\,T_{ab} \;}
$$

To są **równania Einsteina** (rozdział 6.4), ze stałą Newtona

$$
8\pi G = \frac{2\pi}{\hbar\eta}
\quad\Longleftrightarrow\quad
\eta = \frac{1}{4G\hbar} = \frac{1}{4\ell_P^2} .
$$

Wartość $$\eta$$ to dokładnie współczynnik Bekensteina–Hawkinga. Wszystko
jest spójne.

## 8.6. Co z tego wynika

**1. Równania Einsteina to równanie stanu.** Tak jak $$pV = NkT$$ nie jest
prawem fundamentalnym, tylko wynikiem statystyki cząsteczek, tak
$$G_{ab} = 8\pi G\,T_{ab}$$ może być wynikiem statystyki splątania. Jacobson:
*kwantowanie równań Einsteina może być tak samo chybione jak kwantowanie
równania falowego dźwięku, żeby zrozumieć atomy.*

**2. $$G$$ mierzy gęstość splątania.** $$1/G \propto \eta$$, czyli „ile
splątania przypada na jednostkę pola” w próżni. Grawitacja jest słaba, bo
próżnia jest bardzo silnie splątana. (Podobny pomysł miał Sacharow w 1967:
„grawitacja indukowana” — $$1/G$$ jako suma wkładów wszystkich pól
kwantowych.)

**3. Stała kosmologiczna to stała całkowania.** Spójrz na krok 4: energia
próżni ma postać $$T_{ab} = -\rho_{\text{vac}}\,g_{ab}$$, a
$$g_{ab}k^ak^b = 0$$. **Energia próżni w ogóle nie wchodzi do równania** z
kroku 4! $$\Lambda$$ pojawia się dopiero jako dowolna stała w kroku 5.
Naiwny problem $$10^{120}$$ z rozdziału 7.4 znika — zostaje pytanie, dlaczego
ta stała całkowania ma akurat taką wartość. (Ta sama własność występuje w tzw.
grawitacji unimodularnej.)

**4. Unitarność nie jest zagrożona.** Fundamentalny jest stan kwantowy i jego
splątanie; geometria jest opisem statystycznym. W paradoksie informacji to
geometria, a nie mechanika kwantowa, jest przybliżeniem. Zgodne z tym są
wyniki z 2019 r. (tzw. „wyspy”, krzywa Page'a wyprowadzona z całki po
geometriach), które pokazują unitarne parowanie czarnych dziur.

## 8.7. Co mówią nowsze wyniki

Pomysł z 1995 został rozwinięty w kilku niezależnych kierunkach:

- **Holografia (AdS/CFT, Maldacena 1997).** Pewne teorie kwantowej
  grawitacji w $$d+1$$ wymiarach są *dokładnie równoważne* zwykłym QFT (bez
  grawitacji) na brzegu w $$d$$ wymiarach.
- **Wzór Ryu–Takayanagiego (2006).** W holografii entropia splątania
  obszaru na brzegu = pole minimalnej powierzchni we wnętrzu / $$4G\hbar$$.
  Geometria wnętrza jest dosłownie zakodowana w splątaniu.
- **Van Raamsdonk (2010):** jeśli zmniejszamy splątanie między dwiema
  połowami układu na brzegu, przestrzeń we wnętrzu „rozrywa się” na dwie
  części. *Splątanie jest klejem czasoprzestrzeni.*
- **Faulkner i in. (2014):** z pierwszej zasady termodynamiki splątania
  ($$\delta S = \delta\langle H_{\text{mod}}\rangle$$) wyprowadzono
  linearyzowane równania Einsteina w holografii.
- **Jacobson (2016), „równowaga splątania”:** równania Einsteina wynikają z
  warunku, że splątanie próżni w małych kulach jest **maksymalne** przy
  ustalonej objętości.
- **ER = EPR (Maldacena, Susskind 2013):** hipoteza, że każda para
  splątanych cząstek jest połączona (mikroskopijnym) tunelem
  czasoprzestrzennym.

## Co włożyliśmy, co dostaliśmy

> **Włożyliśmy:**
> - QFT (rozdział 4) — z niej: splątanie próżni, prawo pola, efekt Unruha,
> - zasadę równoważności (lokalnie płaska czasoprzestrzeń, rozdział 6.1),
> - zachowanie energii $$\nabla^aT_{ab} = 0$$,
> - **założenie**: $$\delta Q = T\,\delta S$$ dla każdego lokalnego horyzontu, z $$S$$ = entropia splątania.
>
> **Dostaliśmy:**
> - równania Einsteina **bez** postulowania działania Einsteina–Hilberta,
> - $$G$$ wyrażone przez gęstość splątania próżni,
> - entropię Bekensteina–Hawkinga jako entropię splątania,
> - $$\Lambda$$ jako stałą całkowania, na którą energia próżni nie wpływa.

> **✅ Ustalona fizyka:** samo wyprowadzenie (Jacobson 1995) i wyniki z 8.7
> są opublikowane i dobrze sprawdzone.
>
> **⚠️ Kwestia otwarta:** czy to wyprowadzenie *wyjaśnia* grawitację, czy
> tylko pokazuje jej spójność z termodynamiką, jest przedmiotem dyskusji.
> Nie wiadomo też, czym są mikroskopowe stopnie swobody poniżej
> $$\ell_P$$, ani dlaczego $$\eta$$ jest uniwersalne dla wszystkich pól.

## Otwarte sprawy

- Skąd uniwersalność $$\eta$$? Każde pole kwantowe dokłada swoje splątanie,
  więc naiwnie $$1/G$$ zależy od liczby pól (tzw. problem gatunków).
- Wyprowadzenie zakłada istnienie geometrii (metryki), a potem wyznacza jej
  dynamikę. Czy samą metrykę też da się wyprowadzić ze splątania?
- Co z Modelem Standardowym? Ten rozdział dotyczył tylko grawitacji.

Te pytania to punkt startowy hipotezy roboczej w rozdziale 9.
