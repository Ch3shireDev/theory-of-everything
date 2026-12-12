---
layout: default
title: "Rozdział 5: Model Standardowy"
permalink: /rozdzialy/model-standardowy/
---

W rozdziale 2 zastosowaliśmy P5 do najprostszej symetrii — zmiany fazy
jednej liczby zespolonej. Dostaliśmy elektromagnetyzm. Ale pole może mieć
kilka składowych, a symetria może je **mieszać**. Ten sam trik
zastosowany do takich symetrii daje oddziaływania silne i słabe. Razem
z mechanizmem Higgsa to jest **Model Standardowy**.

## 5.1. Symetrie, które mieszają składowe

Niech pole ma $$N$$ składowych: $$\psi = (\psi_1, \dots, \psi_N)$$. Jeśli
prawa fizyki nie zmieniają się przy $$\psi \to U\psi$$, gdzie $$U$$ jest
dowolną macierzą unitarną $$N\times N$$ o wyznaczniku 1, mówimy o symetrii
$$SU(N)$$. Przykład z życia: dla $$N = 2$$ to jak obroty spinu —
„góra” i „dół” mogą się mieszać.

Każdą taką macierz można zapisać jako $$U = e^{i\theta^a T^a}$$, gdzie
$$T^a$$ to hermitowskie **generatory** (dla $$SU(2)$$ to macierze Pauliego
podzielone przez 2, dla $$SU(3)$$ — 8 macierzy Gell-Manna podzielonych przez 2).
Ważna różnica względem $$U(1)$$: generatory **nie komutują**:

$$
[T^a, T^b] = i f^{abc}\,T^c ,
$$

gdzie $$f^{abc}$$ to tzw. stałe struktury grupy. Takie grupy nazywamy
nieabelowymi.

## 5.2. Lokalna symetria nieabelowa (Yang–Mills)

Powtarzamy krok po kroku rozdział 2. Żądamy symetrii lokalnej
$$\psi(x) \to U(x)\psi(x)$$. Pochodna psuje symetrię, więc wprowadzamy
pochodną kowariantną z polem, które teraz jest **macierzą**:

$$
D_\mu = \partial_\mu - i g\,A_\mu, \qquad A_\mu = A_\mu^a T^a .
$$

Jest tyle pól $$A_\mu^a$$, ile generatorów: 3 dla $$SU(2)$$, 8 dla $$SU(3)$$.
Żeby $$D_\mu\psi \to U D_\mu\psi$$, pole musi się transformować tak:

$$
A_\mu \to U A_\mu U^{-1} - \frac{i}{g}(\partial_\mu U)\,U^{-1} .
$$

(Dla $$U = e^{i\theta}$$ z jedną liczbą to daje $$A_\mu \to A_\mu + \frac{1}{g}\partial_\mu\theta$$ —
dokładnie rozdział 2.) Sprawdzenie jest takie samo jak w 2.3, tylko trzeba
pilnować kolejności mnożenia macierzy.

**Tensor pola** — jak w rozdziale 3, z komutatora pochodnych kowariantnych:

$$
[D_\mu, D_\nu] = -ig\,F_{\mu\nu}, \qquad
F_{\mu\nu} = \partial_\mu A_\nu - \partial_\nu A_\mu - ig\,[A_\mu, A_\nu] .
$$

W składowych: $$F^a_{\mu\nu} = \partial_\mu A^a_\nu - \partial_\nu A^a_\mu + g f^{abc}A^b_\mu A^c_\nu$$.

Nowy jest **ostatni człon**. Dla $$U(1)$$ go nie było, bo liczby komutują.
Najprostsze działanie (P6) to

$$
\mathcal{L} = -\frac14 F^a_{\mu\nu}F^{a\,\mu\nu} .
$$

Ponieważ $$F$$ zawiera $$A^2$$, w $$\mathcal{L}$$ są człony $$A^3$$ i $$A^4$$:
**bozony cechowania oddziałują same ze sobą**. Fotony nie mają ładunku
elektrycznego, ale gluony mają ładunek „kolorowy”. Ta jedna różnica zmienia
fizykę całkowicie.

## 5.3. Oddziaływania silne: SU(3) kolor

Kwarki mają trzy „kolory” — to trzy składowe, które miesza symetria
$$SU(3)$$. Lokalność daje 8 **gluonów**. Teoria to **chromodynamika
kwantowa** (QCD):

$$
\mathcal{L}_{\text{QCD}} = \sum_{\text{kwarki}}\bar q\,(i\gamma^\mu D_\mu - m_q)\,q - \frac14 G^a_{\mu\nu}G^{a\,\mu\nu} .
$$

Ponieważ gluony same niosą kolor, „antyekranują” ładunek: w wzorze z 4.7
współczynnik $$b$$ ma przeciwny znak niż w QED. Skutki:

- **Asymptotyczna swoboda**: przy wysokich energiach (małych odległościach)
  sprzężenie słabnie, kwarki są prawie swobodne (Gross, Wilczek, Politzer;
  Nobel 2004).
- **Uwięzienie**: przy niskich energiach sprzężenie rośnie i kwarków nie da
  się rozdzielić. Widzimy tylko „białe” kombinacje: protony, neutrony, piony.

> **⚠️ Uproszczenie.** Uwięzienie nie jest udowodnione matematycznie
> (to jeden z problemów milenijnych Instytutu Claya), ale jest widoczne w
> symulacjach na sieciach i w każdym eksperymencie.

Prawie cała masa protonu (≈ 99%) to **energia pola gluonowego**, a nie masy
kwarków. Masa „zwykłej materii” bierze się z $$E = mc^2$$ zastosowanego do
energii uwięzienia.

## 5.4. Oddziaływania słabe: SU(2) tylko dla lewych

Doświadczenie (Wu, 1957): w rozpadzie beta biorą udział tylko
**lewoskrętne** cząstki (z rozdziału 4.3). Przyroda rozróżnia lewo i prawo.

Model: lewoskrętne fermiony tworzą dublety $$SU(2)$$, prawoskrętne są
singletami (nie czują tej symetrii):

$$
\ell_L = \begin{pmatrix}\nu_L \\ e_L\end{pmatrix}, \quad e_R;
\qquad
Q_L = \begin{pmatrix}u_L \\ d_L\end{pmatrix}, \quad u_R,\; d_R .
$$

Do tego jest jeszcze jedna symetria fazowa $$U(1)_Y$$ (hiperładunek
$$Y$$) — inna niż elektromagnetyczna. Grupa cechowania oddziaływań
elektrosłabych to $$SU(2)_L \times U(1)_Y$$: 3 + 1 = 4 bozony.

**Problem.** Bozony słabe $$W^\pm$$, $$Z$$ mają masy ≈ 80 i 91 GeV
(dlatego oddziaływania słabe mają tak krótki zasięg). Ale:

1. Człon masy bozonu $$m^2 A_\mu A^\mu$$ **nie jest** niezmienniczy przy
   $$A_\mu \to A_\mu + \partial_\mu\theta$$.
2. Człon masy fermionu $$m(\bar\psi_L\psi_R + \text{h.c.})$$ łączy dublet z
   singletem, więc też **nie jest** niezmienniczy względem $$SU(2)_L$$.

Lokalna symetria zakazuje mas — a masy istnieją. Trzeba coś zrobić.

## 5.5. Mechanizm Higgsa

Pomysł: symetria jest dokładna w **prawach**, ale **stan próżni** jej nie
szanuje (spontaniczne łamanie symetrii). Przykład z życia: ołówek postawiony
na czubku jest symetryczny, ale upada w jakimś konkretnym kierunku.

Dodajemy pole skalarne $$H$$ — dublet $$SU(2)$$ z hiperładunkiem $$1/2$$ —
z najprostszym (P6: wymiar ≤ 4) potencjałem:

$$
V(H) = -\mu^2 H^\dagger H + \lambda\,(H^\dagger H)^2 .
$$

Dla $$\mu^2 > 0$$ minimum nie jest w $$H = 0$$, tylko na „okręgu” (kształt
dna butelki wina) $$H^\dagger H = v^2/2$$, gdzie $$v = \mu/\sqrt{\lambda}$$.
Próżnia „wybiera” jeden punkt, np. $$H_0 = (0, v/\sqrt2)$$.

**Masy bozonów.** Człon kinetyczny $$(D_\mu H)^\dagger(D^\mu H)$$ z
$$H \to H_0$$ zawiera kwadraty pól cechowania pomnożone przez $$v^2$$. To są
człony masy! Rachunek daje:

$$
m_W = \frac{g v}{2}, \qquad m_Z = \frac{\sqrt{g^2 + g'^2}\,v}{2}, \qquad m_\gamma = 0 ,
$$

gdzie $$g$$, $$g'$$ to sprzężenia $$SU(2)$$ i $$U(1)_Y$$. Jedna kombinacja
bozonów zostaje bezmasowa — to **foton**, a symetria, która przeżywa, to
$$U(1)$$ elektromagnetyzmu z ładunkiem

$$
Q = T_3 + Y .
$$

Elektromagnetyzm z rozdziału 2 okazuje się „resztką” większej symetrii.
Z $$m_W$$ i $$g$$ wychodzi $$v \approx 246$$ GeV.

**Masy fermionów.** Człon Yukawy łączy dublet, singlet i $$H$$ w sposób
niezmienniczy:

$$
-y_e\,\bar\ell_L H e_R + \text{h.c.} \;\xrightarrow{H \to H_0}\; -\frac{y_e v}{\sqrt2}\,\bar e_L e_R + \text{h.c.}
\quad\Rightarrow\quad m_e = \frac{y_e v}{\sqrt 2} .
$$

Każda masa fermionu to stała Yukawy razy $$v$$. **Bozon Higgsa** to drgania
pola wokół minimum; odkryty w CERN w 2012, masa 125 GeV.

## 5.6. Cały Model Standardowy na jednej stronie

Grupa cechowania: $$SU(3)_C \times SU(2)_L \times U(1)_Y$$.

Jedna **generacja** materii (wszystkie pola zapisane jako lewoskrętne —
prawoskrętne pole zastępujemy jego lewoskrętnym sprzężeniem, oznaczonym
$$^c$$, co zmienia znak $$Y$$):

| Pole | SU(3) | SU(2) | $$Y$$ | Co to jest |
|---|---|---|---|---|
| $$Q$$ | 3 | 2 | $$+1/6$$ | lewe kwarki $$u, d$$ |
| $$u^c$$ | $$\bar 3$$ | 1 | $$-2/3$$ | prawy kwark $$u$$ |
| $$d^c$$ | $$\bar 3$$ | 1 | $$+1/3$$ | prawy kwark $$d$$ |
| $$L$$ | 1 | 2 | $$-1/2$$ | lewe $$\nu$$, $$e$$ |
| $$e^c$$ | 1 | 1 | $$+1$$ | prawy elektron |

Są **trzy** takie generacje (elektron, mion, taon i odpowiednie kwarki),
identyczne poza masami. Plus pole Higgsa $$H$$: (1, 2, +1/2).

Lagranżjan, schematycznie:

$$
\mathcal{L}_{\text{SM}} =
-\frac14\sum_{\text{grupy}} F^a_{\mu\nu}F^{a\,\mu\nu}
+ \sum_{\text{fermiony}} i\bar\psi\gamma^\mu D_\mu\psi
+ \lvert D_\mu H\rvert^2 - V(H)
- \left(\bar\psi\,y\,H\,\psi + \text{h.c.}\right) .
$$

Cztery linijki. Każda wynika z P1–P6 po wybraniu grupy i zawartości
materii.

## 5.7. Wskazówka: anomalie

Czy hiperładunki w tabeli są dowolne? **Nie.** Okazuje się, że symetria
cechowania, która jest dokładna klasycznie, może zostać złamana przez efekty
kwantowe (tzw. **anomalia**). Dla symetrii lokalnej to katastrofa — teoria
staje się niespójna (pojawiają się stany o ujemnym prawdopodobieństwie,
łamie się P2). Warunki braku anomalii to proste sumy po fermionach
lewoskrętnych. Sprawdźmy je dla jednej generacji (liczba w nawiasie to
krotność: kolory × składowe dubletu):

**$$[SU(3)]^2\,U(1)$$** — suma $$Y$$ po trypletach koloru:
$$2\cdot\tfrac16 + (-\tfrac23) + \tfrac13 = 0$$ ✓

**$$[SU(2)]^2\,U(1)$$** — suma $$Y$$ po dubletach:
$$3\cdot\tfrac16 + (-\tfrac12) = 0$$ ✓

**grawitacja$$^2\,U(1)$$** — suma wszystkich $$Y$$:
$$6\cdot\tfrac16 + 3\cdot(-\tfrac23) + 3\cdot\tfrac13 + 2\cdot(-\tfrac12) + 1 = 1 - 2 + 1 - 1 + 1 = 0$$ ✓

**$$[U(1)]^3$$** — suma $$Y^3$$:

$$
6\cdot\tfrac{1}{216} + 3\cdot\left(-\tfrac{8}{27}\right) + 3\cdot\tfrac{1}{27} + 2\cdot\left(-\tfrac18\right) + 1
= \tfrac{1}{36} - \tfrac{32}{36} + \tfrac{4}{36} - \tfrac{9}{36} + \tfrac{36}{36} = 0 \;✓
$$

Wszystkie się zerują — **ale tylko dzięki temu, że kwarki i leptony są
razem**. Same kwarki albo same leptony byłyby niespójne. Co więcej, jeśli
potraktować hiperładunki jako niewiadome i rozwiązać te równania (plus
warunek, że istnieje Yukawa dla każdego fermionu), to (poza rozwiązaniami
zdegenerowanymi) wychodzą dokładnie wartości z tabeli, z dokładnością do
wspólnego czynnika. Stąd np.
$$Q_{\text{proton}} = -Q_{\text{elektron}}$$ — atomy są dokładnie
obojętne. To jest **częściowa odpowiedź** na pytanie o kwantyzację
ładunku z rozdziału 2.

> **🧪 Wskazówka dla poszukiwań.** Spójność kwantowa (brak anomalii)
> narzuca zawartość materii. Może cała tabela, łącznie z wyborem grupy,
> wynika z jakiegoś warunku spójności, którego jeszcze nie znamy?
> Wrócimy do tego w rozdziale 9.

## 5.8. Co jest dowolne

Model Standardowy zgadza się ze wszystkimi eksperymentami akceleratorowymi.
Ale ma **19 parametrów** wstawianych ręcznie (plus 7–9, jeśli dodać masy
neutrin):

- 3 sprzężenia cechowania $$g_3, g_2, g_1$$,
- 2 parametry Higgsa ($$\mu$$, $$\lambda$$),
- 9 mas fermionów (stałe Yukawy),
- 4 parametry mieszania kwarków (macierz CKM),
- 1 kąt $$\theta_{\text{QCD}}$$ (doświadczalnie $$< 10^{-10}$$ — dlaczego tak mały?).

Do tego niewyjaśnione: wybór grupy, liczba generacji (3), hierarchia mas
(elektron jest $$\sim 3\cdot 10^5$$ razy lżejszy od kwarka top).

## Co włożyliśmy, co dostaliśmy

> **Włożyliśmy:**
> - P5 zastosowane do grup $$SU(3)$$ i $$SU(2)\times U(1)$$ — **wybór grup jest ręczny**,
> - zawartość materii (tabela) i liczbę generacji — ręcznie, z doświadczenia,
> - pole Higgsa z potencjałem o ujemnym $$\mu^2$$ — ręcznie,
> - 19 parametrów.
>
> **Dostaliśmy:**
> - gluony i bozony $$W$$, $$Z$$ jako konieczność (z lokalności),
> - samooddziaływanie gluonów, asymptotyczną swobodę, uwięzienie,
> - łamanie parzystości,
> - masy przez mechanizm Higgsa, elektromagnetyzm jako resztkową symetrię,
> - ograniczenia na ładunki z braku anomalii (częściowe wyjaśnienie kwantyzacji ładunku).

> **✅ Ustalona fizyka.** Yang–Mills 1954; Glashow, Weinberg, Salam 1961–68;
> Higgs, Englert, Brout 1964; QCD 1973. Najlepiej sprawdzona teoria w
> historii nauki.

## Otwarte sprawy

- Dlaczego te grupy i te reprezentacje? Dlaczego trzy generacje?
- Skąd 19 parametrów?
- Masy neutrin (wymagają rozszerzenia).
- Grawitacji tu nie ma — rozdział 6.
