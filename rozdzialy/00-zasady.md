---
layout: default
title: "Rozdział 0: Zasady gry"
permalink: /rozdzialy/zasady/
---

Zanim cokolwiek wyprowadzimy, musimy uczciwie powiedzieć, **co zakładamy**.
Teoria, która „wyprowadza wszystko z niczego”, nie istnieje — zawsze trzeba
coś włożyć. Chodzi o to, żeby włożyć **mało**, a dostać **dużo**.

Poniżej jest pełna lista postulatów. W kolejnych rozdziałach przy każdym
kroku będziemy pisać, z którego postulatu on korzysta.

## P1. Stany są wektorami (zasada superpozycji)

Stan układu fizycznego to wektor $$\lvert\psi\rangle$$ w zespolonej
przestrzeni z iloczynem skalarnym (przestrzeni Hilberta). Jeśli
$$\lvert\psi_1\rangle$$ i $$\lvert\psi_2\rangle$$ są możliwymi stanami, to
$$a\lvert\psi_1\rangle + b\lvert\psi_2\rangle$$ też jest możliwym stanem.

Dlaczego tak? Bo tak wygląda eksperyment z dwiema szczelinami: wynik nie jest
sumą wyników „tylko szczelina 1” i „tylko szczelina 2”. Dodają się nie
prawdopodobieństwa, tylko **amplitudy**, a prawdopodobieństwo powstaje dopiero
na końcu.

## P2. Prawdopodobieństwo to kwadrat modułu amplitudy (reguła Borna)

Prawdopodobieństwo, że układ w stanie $$\lvert\psi\rangle$$ zostanie
znaleziony w stanie $$\lvert\phi\rangle$$, wynosi

$$
P = \lvert \langle \phi \vert \psi \rangle \rvert^2 ,
$$

przy czym stany są unormowane: $$\langle\psi\vert\psi\rangle = 1$$.
Wektory różniące się tylko globalną fazą $$e^{i\alpha}$$ opisują ten sam stan
fizyczny, bo dają te same prawdopodobieństwa.

## P3. Symetrie są realizowane przez operatory unitarne

Symetria to przekształcenie, które nie zmienia żadnych przewidywań
(prawdopodobieństw). Twierdzenie Wignera mówi, że każda taka symetria działa
na stanach jak operator unitarny (albo antyunitarny — ten przypadek dotyczy
tylko odwrócenia czasu). Symetrie ciągłe (przesunięcia, obroty, upływ czasu)
są zawsze unitarne.

## P4. Symetrie czasoprzestrzeni

Prawa fizyki są takie same:

- w każdej chwili (jednorodność czasu),
- w każdym miejscu (jednorodność przestrzeni),
- w każdym kierunku (izotropia),
- dla każdego obserwatora poruszającego się ruchem jednostajnym (zasada względności).

W rozdziale 1 użyjemy wersji Galileusza (świat nierelatywistyczny), bo jest
prostsza. W rozdziale 3 zobaczymy, że elektromagnetyzm zmusza nas do wersji
Lorentza.

## P5. Lokalność symetrii wewnętrznych (zasada cechowania)

Jeśli jakieś przekształcenie „wewnętrzne” (niezwiązane z położeniem w
przestrzeni, np. zmiana fazy funkcji falowej) jest symetrią, to żądamy, żeby
było symetrią także wtedy, gdy wykonujemy je **niezależnie w każdym punkcie
czasoprzestrzeni**.

To jest najmocniejszy postulat w całym projekcie. Intuicja: nie ma
fizycznego sposobu, żeby „zsynchronizować” umowną fazę w Warszawie i na
Marsie w tej samej chwili — więc prawa fizyki nie powinny tego wymagać.
Cena, jaką trzeba za to zapłacić, to istnienie nowych pól. Te pola to
**nośniki sił**.

## P6. Najprostsza dynamika zgodna z symetriami

Dynamikę zapisujemy zasadą najmniejszego działania (w rozdziale 1 zobaczymy,
że sama mechanika kwantowa ją „produkuje”). Spośród wszystkich działań
zgodnych z postulatami P4 i P5 wybieramy **najprostsze**: z najmniejszą liczbą
pochodnych i najniższymi potęgami pól.

> **⚠️ Uproszczenie.** „Najprostsze” ma w fizyce precyzyjny sens (tzw.
> renormalizowalność i analiza wymiarowa w kwantowej teorii pola), ale na
> razie traktujemy to jak brzytwę Ockhama. Doprecyzujemy w rozdziale 4.

## Czego **nie** zakładamy

To jest równie ważne. Nie zakładamy z góry:

- równania Schrödingera,
- komutatora $$[x, p] = i\hbar$$,
- istnienia pola elektromagnetycznego, równań Maxwella ani siły Lorentza,
- tego, że prędkość światła jest stała.

Wszystko to ma **wyjść** z P1–P6.

> **✅ Ustalona fizyka.** Taki sposób budowania teorii („symetria +
> lokalność ⇒ oddziaływania”) jest standardem fizyki cząstek od lat 50.
> (Yang, Mills, Utiyama, Weinberg). Nowością tutaj jest tylko konsekwentne
> poprowadzenie całości od zera, prostym językiem.

## Otwarte sprawy (na później)

- Problem pomiaru: P2 mówi, *jakie* są prawdopodobieństwa, ale nie mówi,
  *czym* jest pomiar. Na razie traktujemy to jako zewnętrzną regułę.
- Czy P5 da się zastosować do samej czasoprzestrzeni? (Tak — to będzie
  grawitacja, rozdział 6.)
- Czy da się zmniejszyć liczbę postulatów? To jest właściwe pytanie
  „teorii wszystkiego”.
