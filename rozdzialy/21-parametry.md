---
layout: default
title: "Rozdział 21: Próba — skąd wartości parametrów?"
permalink: /rozdzialy/parametry/
---

> **🧪 Próba.** Werdykt na końcu.

Po rozdziałach 15–20 Model Standardowy (z prawymi neutrinami) ma grupę,
zawartość materii i liczbę kolorów wyznaczone przez zasady. Zostają
**liczby**: masy fermionów (rozrzut od $$10^{-2}$$ eV do 173 GeV), kąty
mieszania, fazy, trzy sprzężenia. Czy da się je wyliczyć?

## 21.1. Pułapka: numerologia

Najpierw ostrzeżenie, bo to tu najłatwiej się oszukać. Przykład: **wzór
Koidego** (1981) dla mas leptonów naładowanych,

$$
Q = \frac{m_e + m_\mu + m_\tau}{\left(\sqrt{m_e} + \sqrt{m_\mu} + \sqrt{m_\tau}\right)^2} = \frac23 \;?
$$

Policzmy (skrypt
[`skrypty/koide.py`](https://github.com/Ch3shireDev/theory-of-everything/blob/master/skrypty/koide.py),
masy biegunowe z PDG):

| | $$Q$$ |
|---|---|
| leptony naładowane (masy biegunowe) | $$0{,}666\,660\,5 \pm 0{,}000\,006\,8$$ |
| $$2/3$$ | $$0{,}666\,666\,7$$ |
| odchylenie | $$-0{,}9\sigma$$ |
| przewidywana masa $$\tau$$ z $$Q = 2/3$$ | 1776,97 MeV (pomiar: 1776,86 ± 0,12) |
| kwarki $$u, c, t$$ | 0,85 |
| kwarki $$d, s, b$$ | 0,73 |
| leptony z masami „biegnącymi” przy $$M_Z$$ (przybliżone) | 0,668 |

Zgodność do $$10^{-5}$$ jest zdumiewająca. Ale:

- nie działa dla kwarków,
- działa dla mas **biegunowych**, a nie dla mas przy wspólnej skali
  energii — a to te drugie pojawiają się w lagranżjanie. Po przejściu do
  skali $$M_Z$$ zgodność psuje się ok. 200 razy. Prawo fundamentalne powinno
  działać raczej przy jednej skali, a nie dla mas mierzonych przy różnych,
- nikt nie zna mechanizmu, który by je dawał (mimo 40 lat prób).

> **Zasada projektu:** nie publikujemy wzorów liczbowych bez mechanizmu.
> Koide to albo zbieg okoliczności, albo wskazówka — nie umiemy tego
> rozstrzygnąć, więc nie budujemy na nim niczego.

## 21.2. Co mówią nasze zasady o parametrach

1. **Sprzężenia cechowania.** Wartości przy $$M_Z$$ są wynikiem biegu od
   wysokiej skali. Gdyby istniała wielka unifikacja, byłyby wyznaczone
   przez jedną liczbę — ale rozdział 18 mówi, że w wersji „bez pustyni”
   wielkiej unifikacji przy $$10^{16}$$ GeV nie ma. **Nie wyznaczone.**
2. **Hierarchia mas fermionów.** W duchu rozdziału 18 (transmutacja) małe
   liczby powinny być **wykładnikami**, a nie dostrojeniem. Znany mechanizm
   tego typu: Froggatt–Nielsen (1979) — Yukawy $$y \sim \epsilon^{n}$$, gdzie
   $$\epsilon \approx 0{,}2$$ (kąt Cabibbo), a $$n$$ to całkowite ładunki pod
   dodatkową symetrią. Daje to dobry **jakościowy** obraz (masy i mieszania
   jako potęgi 0,2), ale ładunki $$n$$ wybiera się ręcznie — przesuwa problem,
   nie rozwiązuje go.
3. **„Pogoda”, nie „prawa”.** W H′ fundamentalny jest stan kwantowy. Część
   parametrów może zależeć od **stanu** (np. wartości oczekiwanej jakichś
   pól), a nie od praw — tak jak skład atmosfery nie wynika z równań
   Naviera–Stokesa. Jeśli tak jest, części parametrów **nie da się**
   wyprowadzić, tylko zmierzyć. To poważna możliwość, nie wymówka: teoria
   strun ma ogromny „krajobraz” takich stanów.

## 21.3. Werdykt

> **❌ Nie udało się.** Nie potrafimy wyliczyć żadnej masy ani kąta
> mieszania. Możemy jedynie: (a) wskazać, że hierarchie powinny być
> wykładnicze (spójne z rozdz. 18 i z obrazem Froggatta–Nielsena), (b)
> ostrzec przed numerologią na przykładzie wzoru Koidego, (c) przyznać, że
> w H′ część parametrów może być przypadkowa. **To jest najsłabsze miejsce
> całej konstrukcji.**
