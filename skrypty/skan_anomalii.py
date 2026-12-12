"""Skan zbiorów fermionów chiralnych wolnych od anomalii dla SU(Nc) x SU(2) x U(1).

Pola: lewoskrętne fermiony Weyla w reprezentacjach (R3, R2) z
R3 in {1, Nc, anty-Nc}, R2 in {1, 2}, hiperładunek Y = y/6, y całkowite w [-YMAX, YMAX].

Warunki (wszystkie dokładne, arytmetyka całkowita):
  [SU(Nc)]^3   : sum A(R3) * dim(R2) = 0           (tylko dla Nc >= 3)
  [SU(Nc)]^2 Y : sum_{R3 != 1} dim(R2) * y = 0
  [SU(2)]^2 Y  : sum_{R2 = 2} dim(R3) * y = 0
  Y^3          : sum dim * y^3 = 0
  grav^2 Y     : sum dim * y = 0
  Witten SU(2) : liczba dubletów (z krotnością koloru) parzysta
Chiralność: żadne pole nie ma w zbiorze partnera sprzężonego (R3bar, R2, -y),
żadne pole nie jest samo sobie sprzężone (np. (1,1,0)), i wszystkie trzy
grupy działają nietrywialnie.

Uruchom: python3 skrypty/skan_anomalii.py [Nc] [max_multipletow] [--higgs]
  --higgs: zostaw tylko zbiory, w których wszystkie fermiony mogą dostać masę
           od jednego dubletu Higgsa (człony Yukawy).
"""
import sys
import itertools
from collections import Counter

YMAX = 12  # |Y| <= 2

def scan(Nc, kmax):
    # typy multipletów: (a3, d2), a3 in {0, +1, -1} = singlet / fund / antyfund
    types = sorted([(0, 1), (0, 2), (1, 1), (-1, 1), (1, 2), (-1, 2)])
    d3 = lambda a: 1 if a == 0 else Nc
    found = []
    for k in range(1, kmax + 1):
        for combo in itertools.combinations_with_replacement(types, k):
            # anomalia [SU(Nc)]^3 i Witten zależą tylko od typów
            if Nc >= 3 and sum(a * d2 for a, d2 in combo) != 0:
                continue
            if sum(d3(a) for a, d2 in combo if d2 == 2) % 2:
                continue
            if not any(a != 0 for a, _ in combo) or not any(d2 == 2 for _, d2 in combo):
                continue
            dims = [d3(a) * d2 for a, d2 in combo]
            # y ostatniego pola z warunku grawitacyjnego
            for ys in itertools.product(range(-YMAX, YMAX + 1), repeat=k - 1):
                s = sum(d * y for d, y in zip(dims, ys))
                if s % dims[-1]:
                    continue
                yl = -s // dims[-1]
                if abs(yl) > YMAX:
                    continue
                y = list(ys) + [yl]
                fields = list(zip(combo, y))
                # kanoniczna kolejność, żeby nie liczyć permutacji
                if fields != sorted(fields):
                    continue
                if all(v == 0 for v in y):
                    continue
                if sum(d2 * v for (a, d2), v in fields if a != 0) != 0:
                    continue
                if sum(d3(a) * v for (a, d2), v in fields if d2 == 2) != 0:
                    continue
                if sum(d * v ** 3 for d, v in zip(dims, y)) != 0:
                    continue
                # chiralność
                cnt = Counter(fields)
                conj = lambda f: ((-f[0][0], f[0][1]), -f[1])
                # para (R, Rbar, -y) może dostać masę -> niechiralne.
                # Pole samosprzężone: singlet (1,1,0) jest rzeczywisty (masa Majorany
                # dozwolona); dublet (1,2,0) jest pseudorzeczywisty — pojedynczy NIE może
                # mieć masy (chiralny), dwa egzemplarze już tak.
                def vectorlike(f):
                    c = conj(f)
                    if c != f:
                        return c in cnt
                    if f[0] == (0, 1):
                        return True
                    return cnt[f] >= 2
                if any(vectorlike(f) for f in cnt):
                    continue
                # wspólny dzielnik y -> normalizacja nie ma znaczenia; zapisz
                found.append((sum(dims), fields))
    return found

def masywne(fields):
    """Czy istnieje jeden dublet Higgsa (1,2,yH), yH != 0, taki że KAŻDY fermion
    występuje w jakimś członie Yukawy  D * S * H  lub  D * S * H^+ ,
    gdzie D to dublet, S singlet SU(2), a kolory D i S się znoszą."""
    doublets = [(i, f) for i, f in enumerate(fields) if f[0][1] == 2]
    singlets = [(i, f) for i, f in enumerate(fields) if f[0][1] == 1]
    cands = set()
    for _, ((a1, _), y1) in doublets:
        for _, ((a2, _), y2) in singlets:
            if a1 + a2 == 0:
                cands.add(abs(y1 + y2))
    for yH in cands:
        if yH == 0:
            continue
        covered = set()
        for i, ((a1, _), y1) in doublets:
            for j, ((a2, _), y2) in singlets:
                if a1 + a2 == 0 and abs(y1 + y2) == yH:
                    covered |= {i, j}
        if len(covered) == len(fields):
            return yH
    return None

def show(Nc, fields):
    name = {0: "1", 1: str(Nc), -1: str(Nc) + "bar"}
    from fractions import Fraction
    return ", ".join(f"({name[a]},{d2}, Y={Fraction(y, 6)})" for (a, d2), y in fields)

if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    Nc = int(args[0]) if len(args) > 0 else 3
    kmax = int(args[1]) if len(args) > 1 else 5
    res = scan(Nc, kmax)
    if "--higgs" in sys.argv:
        res = [r for r in res if masywne(r[1])]
    res.sort(key=lambda r: (r[0], len(r[1])))
    print(f"Nc={Nc}, do {kmax} multipletów: znaleziono {len(res)} zbiorów")
    seen = set()
    for w, f in res[:40]:
        # usuń rozwiązania różniące się tylko skalą Y
        from math import gcd
        g = 0
        for _, y in f:
            g = gcd(g, abs(y))
        key = tuple(sorted(((t, y // g) for t, y in f)))
        keyn = tuple(sorted(((t, -y // g) for t, y in f)))
        if key in seen or keyn in seen:
            continue
        seen.add(key)
        print(f"  {w:3d} Weyl: {show(Nc, f)}")
