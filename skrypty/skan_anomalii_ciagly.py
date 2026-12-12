"""Uzupełnienie skanu: czy istnieje chiralny zbiór wolny od anomalii z MNIEJ niż 15
fermionami Weyla, jeśli dopuścić DOWOLNE rzeczywiste hiperładunki (nie tylko siatkę 1/6)?

Dla każdego zestawu typów multipletów (do 6) o liczbie Weyli < 15, spełniającego
warunki zależne tylko od typów ([SU(3)]^3, Witten, nietrywialność), rozwiązujemy
symbolicznie układ: warunki liniowe + kubiczny, i sprawdzamy chiralność rozwiązań.
"""
import itertools
import sympy as sp

Nc = 3
types = sorted([(0, 1), (0, 2), (1, 1), (-1, 1), (1, 2), (-1, 2)])
d3 = lambda a: 1 if a == 0 else Nc
results = []
for k in range(1, 7):
    for combo in itertools.combinations_with_replacement(types, k):
        dims = [d3(a) * d2 for a, d2 in combo]
        if sum(dims) >= 15:
            continue
        if sum(a * d2 for a, d2 in combo) != 0:
            continue
        if sum(d3(a) for a, d2 in combo if d2 == 2) % 2:
            continue
        if not any(a != 0 for a, _ in combo) or not any(d2 == 2 for _, d2 in combo):
            continue
        y = sp.symbols(f"y0:{k}", real=True)
        eqs = [
            sum(d2 * y[i] for i, (a, d2) in enumerate(combo) if a != 0),
            sum(d3(a) * y[i] for i, (a, d2) in enumerate(combo) if d2 == 2),
            sum(dims[i] * y[i] for i in range(k)),
            sum(dims[i] * y[i] ** 3 for i in range(k)),
        ]
        eqs = [e for e in eqs if e != 0]
        sols = sp.solve(eqs, y, dict=True)
        verdict = []
        for s in sols:
            vals = [sp.simplify(s.get(v, v)) for v in y]
            # czy rozwiązanie wymusza pary sprzężone (niechiralne) albo Y=0 wszędzie?
            free = set().union(*[sp.sympify(v).free_symbols for v in vals]) if vals else set()
            # podstaw losowe wartości parametrów swobodnych
            sub = {f: sp.Rational(3 + i, 7) for i, f in enumerate(sorted(free, key=str))}
            num = [sp.nsimplify(sp.sympify(v).subs(sub)) for v in vals]
            if all(n == 0 for n in num):
                verdict.append("trywialne (Y=0)")
                continue
            fields = list(zip(combo, num))
            pairs = False
            for i, ((a, d2), yy) in enumerate(fields):
                others = fields[:i] + fields[i + 1:]
                if ((-a, d2), -yy) in others:
                    pairs = True
            # (1,1,0) rzeczywisty -> masa Majorany; pojedynczy (1,2,0) pseudorzeczywisty -> chiralny
            selfc = any(a == 0 and d2 == 1 and yy == 0 for (a, d2), yy in fields)
            verdict.append("niechiralne" if (pairs or selfc) else f"CHIRALNE {vals}")
        results.append((sum(dims), combo, verdict))
for w, c, v in sorted(results):
    print(w, c, v)
print("zbadanych zestawów typów:", len(results))
