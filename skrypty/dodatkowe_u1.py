"""Jakie dodatkowe lokalne symetrie U(1)' (ładunki z, takie same w każdej generacji)
dopuszcza generacja SM — z prawym neutrinem i bez niego? (rozdział 17)

Warunki anomalii z nowym U(1)': [SU3]^2 z, [SU2]^2 z, grav z, z^3, Y^2 z, Y z^2,
plus istnienie członów Yukawy SM (Q H u^c, Q H^+ d^c, L H^+ e^c, L H nu^c),
co narzuca z_H. Pola zapisane jako lewoskrętne.
Uruchom: python3 skrypty/dodatkowe_u1.py
"""
import sympy as sp

def solve(with_nu):
    zQ, zu, zd, zL, ze, zn, zH = sp.symbols("zQ zu zd zL ze zn zH")
    # (nazwa, krotność koloru, krotność SU2, Y, z)
    F = [("Q", 3, 2, sp.Rational(1, 6), zQ), ("u", 3, 1, sp.Rational(-2, 3), zu),
         ("d", 3, 1, sp.Rational(1, 3), zd), ("L", 1, 2, sp.Rational(-1, 2), zL),
         ("e", 1, 1, sp.Rational(1), ze)]
    if with_nu:
        F.append(("n", 1, 1, sp.Rational(0), zn))
    dim = lambda f: f[1] * f[2]
    eqs = [
        sum(f[2] * f[4] for f in F if f[1] == 3),               # [SU3]^2 z
        sum(f[1] * f[4] for f in F if f[2] == 2),               # [SU2]^2 z
        sum(dim(f) * f[4] for f in F),                          # grav z
        sum(dim(f) * f[4] ** 3 for f in F),                     # z^3
        sum(dim(f) * f[3] ** 2 * f[4] for f in F),              # Y^2 z
        sum(dim(f) * f[3] * f[4] ** 2 for f in F),              # Y z^2
        zQ + zu + zH, zQ + zd - zH, zL + ze - zH,               # Yukawy
    ]
    if with_nu:
        eqs.append(zL + zn + zH)
    unknowns = [zQ, zu, zd, zL, ze, zH] + ([zn] if with_nu else [])
    return sp.solve(eqs, unknowns, dict=True)

if __name__ == "__main__":
    for w in [False, True]:
        print("z prawym neutrinem" if w else "bez prawego neutrina")
        for s in solve(w):
            print("  ", s)
