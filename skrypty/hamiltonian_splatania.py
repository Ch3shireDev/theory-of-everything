"""Hamiltonian splątania (modularny) na łańcuchu fermionów — test Bisognano–Wichmanna.

Łańcuch 2N węzłów, otwarte brzegi, przeskok t=1, potencjał naprzemienny +-m.
Stan podstawowy przy półwypełnieniu. Obszar A = lewa połowa.
Macierz gęstości obszaru: rho_A ~ exp(-sum h_ij c_i^+ c_j), h = ln((1-C)/C).

BW przewiduje: h ≈ beta(x) * (hamiltonian lokalny), beta(x) = 2*pi*x / v,
x = odległość od cięcia, v = prędkość "światła" = prędkość Fermiego = 2t.
Czyli: przeskok h_{n,n+1} ≈ -pi * x,  potencjał h_nn ≈ pi * x * (+-m) / 1 ... (ten sam profil).
Uruchom: python3 skrypty/hamiltonian_splatania.py [plik.png] -> assets/img/hamiltonian-splatania.svg
"""
import sys
import numpy as np
from mpmath import mp, matrix, eigsy, log as mlog

N = 60          # połowa łańcucha
mp.dps = 60     # wysoka precyzja: wartości własne C są wykładniczo bliskie 0 i 1

def run(m):
    L = 2 * N
    H = np.zeros((L, L))
    for i in range(L - 1):
        H[i, i + 1] = H[i + 1, i] = -1.0
    for i in range(L):
        H[i, i] = m * (1 if i % 2 == 0 else -1)
    # stan podstawowy w wysokiej precyzji
    Hm = matrix(H.tolist())
    E, U = eigsy(Hm)
    order = sorted(range(L), key=lambda k: E[k])
    occ = order[: L // 2]
    C = matrix(N, N)
    for i in range(N):
        for j in range(N):
            C[i, j] = sum(U[i, k] * U[j, k] for k in occ)
    nu, V = eigsy(C)
    tiny = mp.mpf(10) ** (-(mp.dps - 5))
    nuc = [min(max(mp.re(nu[k]), tiny), 1 - tiny) for k in range(N)]
    eps = [mlog((1 - x) / x) for x in nuc]
    h = np.zeros((N, N))
    for i in range(N):
        for j in range(i, min(N, i + 2)):
            h[i, j] = h[j, i] = float(mp.re(sum(V[i, k] * eps[k] * V[j, k] for k in range(N))))
    # odległość od cięcia (cięcie między N-1 i N): węzeł n -> x = N - n - 1/2
    xb = np.array([N - 1 - n for n in range(N - 1)], float)   # wiązanie (n,n+1): środek w N-1-n
    hop = np.array([h[n, n + 1] for n in range(N - 1)])
    xs = np.array([N - n - 0.5 for n in range(N)])
    site = np.array([h[n, n] for n in range(N)])
    return xb, hop, xs, site

if __name__ == "__main__":
    out = {}
    for m in [0.0, 0.2]:
        xb, hop, xs, site = run(m)
        out[m] = (xb, hop, xs, site)
        k = (xb >= 1) & (xb <= 8)
        slope = np.polyfit(xb[k], hop[k], 1)[0]
        print(f"m={m}: nachylenie przeskoku blisko cięcia = {slope:.4f}  (BW: {-np.pi:.4f})")
        for x, v in zip(xb[-1:-9:-1][::-1], hop[-1:-9:-1][::-1]):
            pass
        print("   x, h_{n,n+1}, -pi*x:", [(int(a), round(b, 3), round(-np.pi * a, 3)) for a, b in zip(xb[::-1][:8], hop[::-1][:8])])
        if m:
            ks = xs <= 8.5
            sg = np.array([1 if n % 2 == 0 else -1 for n in range(N)])
            ratio = site[ks] / (m * sg[ks])
            print("   x, h_nn/(+-m), pi*x:", [(a, round(b, 3), round(np.pi * a, 3)) for a, b in zip(xs[ks][::-1], ratio[::-1])])
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    ink = "#808080"
    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10, "text.color": ink,
                         "axes.labelcolor": ink, "xtick.color": ink, "ytick.color": ink})
    fig, ax = plt.subplots(figsize=(6.5, 3.8))
    xx = np.linspace(0, 20, 50)
    ax.plot(xx, np.pi * xx, color="#808080", lw=1.5, ls="--")
    ax.text(20.5, np.pi * 20, "BW: β(x) = 2πx / v", va="center", fontsize=9)
    xb, hop, xs, site = out[0.0]
    sel = xb <= 20
    ax.plot(xb[sel], -hop[sel], "o", color="#257de0", ms=7, mec="white", mew=1.5,
            label="m = 0: przeskok  −h(n, n+1)")
    xb, hop, xs, site = out[0.2]
    sg = np.array([1 if n % 2 == 0 else -1 for n in range(N)])
    sel = xs <= 20
    ax.plot(xs[sel], site[sel] / (0.2 * sg[sel]), "s", color="#f47230", ms=6, mec="white", mew=1.5,
            label="m = 0,2: człon masowy  h(n, n) / (±m)")
    ax.legend(loc="upper left", frameon=False, fontsize=9)
    ax.set_xlim(0, 28)
    ax.set_xlabel("odległość wiązania od cięcia x (stałe sieci)")
    ax.set_ylabel("lokalna odwrotna temperatura β(x)")
    ax.grid(True, color="#808080", alpha=0.2, lw=0.6)
    for s in ax.spines.values():
        s.set_visible(False)
    ax.tick_params(length=0)
    fig.tight_layout()
    fig.savefig("assets/img/hamiltonian-splatania.svg", transparent=True)
    if len(sys.argv) > 1:
        fig.savefig(sys.argv[1], dpi=110)
