# CLAUDE.md — instrukcje dla projektu „Teoria Wszystkiego”

## Cel projektu

Eksperyment: zbudować jedną, spójną linię rozumowania, z której wynikają
mechanika kwantowa, elektromagnetyzm, szczególna i ogólna teoria względności
oraz Model Standardowy — z jak najmniejszej liczby zasad (postulatów).

Wynik publikujemy jako stronę GitHub Pages:
https://ch3shiredev.github.io/theory-of-everything/

Uczciwość ponad efekt: znana fizyka ma być przedstawiona poprawnie,
a wszystko, co jest spekulacją projektu, musi być wyraźnie oznaczone.

## Język i styl

- Piszemy **po polsku**, prostym językiem, dla studenta fizyki (2–4 rok).
- Każde wyprowadzenie krok po kroku. Nie pomijamy „oczywistych” przekształceń,
  jeśli student mógłby się na nich zatrzymać.
- Najpierw intuicja (1–3 zdania „po co to robimy”), potem rachunek.
- Każdy rozdział kończy się ramką **„Co włożyliśmy, co dostaliśmy”**
  (co było założeniem, a co zostało wyprowadzone) oraz listą otwartych spraw.
- Oznaczenia statusu treści (w ramkach `>`):
  - **✅ Ustalona fizyka** — standardowy materiał podręcznikowy.
  - **⚠️ Uproszczenie** — świadomie pomijamy subtelność (napisz jaką).
  - **🧪 Hipoteza projektu** — nasza własna propozycja, niepotwierdzona.
- Nie udajemy, że rozwiązaliśmy otwarte problemy (np. kwantowa grawitacja).

## Struktura plików

- `index.md` — strona główna (idea, mapa, status).
- `rozdzialy/NN-nazwa.md` — rozdziały, każdy na osobnej stronie.
- `_data/rozdzialy.yml` — **kolejność rozdziałów**. Nawigacja
  „poprzedni / następny” i spis treści generują się z tej listy.
- `_layouts/default.html` — szablon (MathJax, nawigacja).
- `assets/style.css` — styl.
- `.github/workflows/pages.yml` — build Jekyll + deploy na Pages.

### Dodawanie rozdziału

1. Utwórz `rozdzialy/NN-nazwa.md` z front matter:
   ```yaml
   ---
   layout: default
   title: "Rozdział N: Tytuł"
   permalink: /rozdzialy/nazwa/
   ---
   ```
2. Dopisz wpis (`title`, `url`) w `_data/rozdzialy.yml` we właściwym miejscu.
3. Zaktualizuj mapę/status w `index.md`.

## Konwencje matematyczne (ważne — kramdown + MathJax)

- Wzory zawsze w `$$ ... $$` — zarówno w tekście (inline), jak i blokowo.
  Wzór blokowy = osobny akapit (pusta linia przed i po).
- **Nie używaj znaku `|` we wzorach** (kramdown może wziąć to za tabelę).
  Zamiast tego: `\lvert`, `\rvert`, `\vert`, `\lVert`, `\rVert`, `\langle`, `\rangle`.
- **Nie używaj `{{` ani `{%`** w treści (to składnia Liquid/Jekyll).
  Wstaw spację: `{ {`.
- Jednostki SI.
- Sygnatura metryki: $$(+,-,-,-)$$, $$x^\mu = (ct, \mathbf{x})$$.
- Wektory 3D pogrubione: `\mathbf{A}`; operatory bez daszków, chyba że
  trzeba odróżnić operator od liczby.

## Git

- Commituj i pushuj **bezpośrednio na `master`**, z konta użytkownika
  (Ch3shireDev). Bez gałęzi, bez PR-ów.
- **Nie dodawaj** linii `Co-Authored-By` ani żadnych oznaczeń, że commit
  zrobił Claude — wszystkie commity są autorstwa użytkownika.
- Wiadomości commitów po polsku, krótko, w trybie „co zmieniono”.
- Po pushu sprawdź build: `gh run list --limit 1` / `gh run watch`.

## Poszukiwania (rozdział 9 i dalej)

- Rozdziały 0–8 to ustalona fizyka; **rozdział 9 to hipoteza robocza H**
  i jej dziennik; rozdziały 10–13 to eksperymenty; **aktualna wersja
  hipotezy to H′** (rozdz. 13), bilans po części II jest w rozdziale 14,
  a **aktualny bilans (model minimalny H′) w rozdziale 22** — po każdym
  nowym wyniku zaktualizuj tabele w rozdziale 22.
- Rozdziały 15–21 (część III) to próby rozwiązania otwartych problemów;
  każdy kończy się werdyktem ✅ / 🟡 / ❌. Błędy znalezione we
  wcześniejszych rozdziałach poprawiamy jawnie (ramka „⚠️ Korekta”), nie
  po cichu.
- Nie publikujemy numerologii (wzorów liczbowych bez mechanizmu). Każdy nowy krok poszukiwań dopisuj do tabeli
  „Dziennik poszukiwań” (data, krok, wynik) i aktualizuj plan prac.
- Wyniki negatywne też zapisujemy — jeśli coś obala H, piszemy to wprost.
- Obliczenia numeryczne: skrypty w `skrypty/` (Python + numpy/matplotlib),
  wykresy zapisywane jako SVG do `assets/img/`, z przezroczystym tłem i
  szarym tekstem (`#808080`), żeby działały w trybie jasnym i ciemnym.
  Kolory serii: `#257de0`, `#f47230`, `#00b894` (w tej kolejności);
  dla serii uporządkowanych — odcienie jednego niebieskiego.
  Każdy wykres ma obok tabelę z liczbami.
- Linkując skrypt w tekście, używaj pełnego URL do GitHuba
  (`https://github.com/Ch3shireDev/theory-of-everything/blob/master/...`).
