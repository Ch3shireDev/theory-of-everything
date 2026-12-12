"""Która grupa SU(Nc) x SU(Nw) x U(1) ma najmniejszą chiralną, wolną od anomalii
zawartość fermionów (reprezentacje fundamentalne)? (rozdział 15)

Typ pola: (a, b) — a: reprezentacja SU(Nc) w {0 = singlet, +1 = fund, -1 = antyfund},
b: to samo dla SU(Nw). Dla SU(2) fund ~ antyfund (pseudorzeczywista) -> tylko {0, 1}.
Hiperładunki: DOWOLNE rzeczywiste — układ rozwiązywany symbolicznie (sympy).
Warunki: [SU(N)]^3 (N>=3), anomalia Wittena (N=2), [SU(N)]^2 Y, grav^2 Y, Y^3.
Chiralność: brak par sprzężonych, brak pól rzeczywistych (1,1,0).
Wszystkie trzy czynniki muszą na coś działać.
Masy: istnieje JEDEN skalar Higgsa (singlet koloru, fundamentalny SU(Nw), ładunek yH = 1/2)
taki, że KAŻDY fermion występuje w członie Yukawy  F * S * H  albo  F * S * H^+
(F nietrywialny względem SU(Nw), S singlet SU(Nw), kolory się znoszą).
Ładunki muszą być wymierne (zwarta grupa U(1) — kwantyzacja ładunku).
Wszystko rozwiązywane dokładnie (sympy), bez siatki ładunków.
Uruchom: python3 skrypty/skan_grup.py
"""
import itertools
import sympy as sp

def types_for(Nc, Nw):
    A = [0] if Nc == 1 else ([0, 1] if Nc == 2 else [0, 1, -1])
    B = [0, 1] if Nw == 2 else [0, 1, -1]
    return [(a, b) for a in A for b in B]

def conj_t(t, Nc, Nw):
    a, b = t
    return (a if Nc == 2 else -a, b if Nw == 2 else -b)

def color_ok(a1, a2, Nc):
    return a1 == a2 if Nc == 2 else a1 + a2 == 0

def chiral_solution(combo, Nc, Nw):
    k = len(combo)
    dc = lambda a: 1 if a == 0 else Nc
    dw = lambda b: 1 if b == 0 else Nw
    dims = [dc(a) * dw(b) for a, b in combo]
    y = sp.symbols(f"y0:{k}", real=True)
    base = [
        sum(dw(b) * y[i] for i, (a, b) in enumerate(combo) if a != 0),
        sum(dc(a) * y[i] for i, (a, b) in enumerate(combo) if b != 0),
        sum(dims[i] * y[i] for i in range(k)),
        sum(dims[i] * y[i] ** 3 for i in range(k)),
    ]
    base = [e for e in base if e != 0]
    F = [i for i, (a, b) in enumerate(combo) if b != 0]
    S = [i for i, (a, b) in enumerate(combo) if b == 0]
    # dla każdego S wybierz partnera F i znak; każdy F musi być użyty
    opts = []
    for j in S:
        o = [(i, sg) for i in F if color_ok(combo[i][0], combo[j][0], Nc) for sg in (1, -1)]
        if not o:
            return None
        opts.append(o)
    tried = set()
    for choice in itertools.product(*opts):
        if {i for i, _ in choice} != set(F):
            continue
        yuk = tuple(sorted((i, j, sg) for j, (i, sg) in zip(S, choice)))
        if yuk in tried:
            continue
        tried.add(yuk)
        eqs = base + [y[i] + y[j] + sg * sp.Rational(1, 2) for i, j, sg in yuk]
        for sol in sp.solve(eqs, y, dict=True):
            vals = [sp.sympify(sol.get(v, v)) for v in y]
            free = sorted(set().union(*[v.free_symbols for v in vals]), key=str)
            sub = {f: sp.Rational(3 + 2 * n, 7 + n) for n, f in enumerate(free)}
            num = [sp.nsimplify(v.subs(sub)) for v in vals]
            if any(not (n.is_rational) for n in num):
                continue
            fields = list(zip(combo, num))
            bad = False
            for n, (t, yy) in enumerate(fields):
                others = fields[:n] + fields[n + 1:]
                if (conj_t(t, Nc, Nw), -yy) in others:
                    bad = True
                if t == (0, 0) and yy == 0:
                    bad = True
            if not bad:
                return fields
    return None

def scan(Nc, Nw, kmax=6, wmax=80):
    T = types_for(Nc, Nw)
    dc = lambda a: 1 if a == 0 else Nc
    dw = lambda b: 1 if b == 0 else Nw
    combos = []
    for k in range(1, kmax + 1):
        for c in itertools.combinations_with_replacement(T, k):
            w = sum(dc(a) * dw(b) for a, b in c)
            if w > wmax:
                continue
            if (Nc > 1 and not any(a != 0 for a, b in c)) or not any(b != 0 for a, b in c):
                continue
            if Nc >= 3 and sum(a * dw(b) for a, b in c) != 0:
                continue
            if Nw >= 3 and sum(b * dc(a) for a, b in c) != 0:
                continue
            if Nc == 2 and sum(dw(b) for a, b in c if a != 0) % 2:
                continue
            if Nw == 2 and sum(dc(a) for a, b in c if b != 0) % 2:
                continue
            combos.append((w, c))
    combos.sort()
    for w, c in combos:
        sol = chiral_solution(c, Nc, Nw)
        if sol:
            return w, sol
    return None

if __name__ == "__main__":
    groups = [(1, Nw) for Nw in range(2, 6)] + [(Nc, Nw) for Nc in range(2, 6) for Nw in range(2, 6) if Nc >= Nw]
    rows = []
    for Nc, Nw in groups:
        r = scan(Nc, Nw)
        rows.append((r[0] if r else 999, Nc, Nw, r))
        print(f"SU({Nc})xSU({Nw})xU(1): " if Nc > 1 else f"SU({Nw})xU(1) (bez koloru): ", f"min {r[0]} Weyl: {r[1]}" if r else "brak do 6 multipletów", flush=True)
    rows.sort()
    print("\nRanking (liczba fermionów Weyla):")
    for w, Nc, Nw, r in rows:
        print(f"  {w:4d}  " + (f"SU({Nc})xSU({Nw})xU(1)" if Nc > 1 else f"SU({Nw})xU(1)"))
