"""Entropia splątania swobodnych fermionów na sieci kwadratowej 2D.

Model: przeskoki t=1 między sąsiadami + potencjał naprzemienny +m/-m
(szachownica). Dla m > 0 widmo ma przerwę 2m. Stan podstawowy: półwypełnienie.
Entropię obszaru A (kwadrat l x l) liczymy metodą macierzy korelacji
(Peschel 2003): C_ij = <c_i^+ c_j>, S = -sum[v ln v + (1-v) ln(1-v)].

Wynik: S rośnie liniowo z obwodem 4l (prawo pola), a współczynnik eta
zależy od m, czyli od mikroskopowych szczegółów.
Uruchom: python3 skrypty/prawo_pola.py [plik.png] -> assets/img/prawo-pola.svg
"""
import sys
import numpy as np

L = 40  # sieć L x L, warunki periodyczne

def hamiltonian(m):
    N = L * L
    H = np.zeros((N, N))
    idx = lambda x, y: (x % L) * L + (y % L)
    for x in range(L):
        for y in range(L):
            i = idx(x, y)
            H[i, i] = m * (1 if (x + y) % 2 == 0 else -1)
            for dx, dy in [(1, 0), (0, 1)]:
                j = idx(x + dx, y + dy)
                H[i, j] = H[j, i] = -1.0
    return H, idx

def entropies(m, ls):
    H, idx = hamiltonian(m)
    E, U = np.linalg.eigh(H)
    occ = U[:, : L * L // 2]
    C = occ @ occ.T
    out = []
    for l in ls:
        A = [idx(x, y) for x in range(l) for y in range(l)]
        v = np.linalg.eigvalsh(C[np.ix_(A, A)])
        v = np.clip(v, 1e-14, 1 - 1e-14)
        out.append(-np.sum(v * np.log(v) + (1 - v) * np.log(1 - v)))
    return np.array(out)

if __name__ == "__main__":
    ls = np.arange(2, 17, 2)
    per = 4 * ls
    masses = [0.5, 1.0, 2.0]
    res = {}
    for m in masses:
        S = entropies(m, ls)
        eta, c0 = np.polyfit(per, S, 1)
        r = np.corrcoef(per, S)[0, 1]
        res[m] = (S, eta, c0)
        print(f"m={m}: eta={eta:.4f} na jedn. dlugosci brzegu, stala={c0:.3f}, R^2={r*r:.6f}")
        print("   l, obwod, S:", [(int(a), int(b), round(c, 3)) for a, b, c in zip(ls, per, S)])
    # porównanie: obszar o tym samym obwodzie, ale innej powierzchni (prostokąt)
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    colors = {0.5: "#1757ac", 1.0: "#338ced", 2.0: "#84b9f3"}
    ink = "#808080"
    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10,
                         "text.color": ink, "axes.labelcolor": ink,
                         "xtick.color": ink, "ytick.color": ink})
    fig, ax = plt.subplots(figsize=(6.5, 3.8))
    for m in masses:
        S, eta, c0 = res[m]
        ax.plot(per, eta * per + c0, color=colors[m], lw=2, alpha=0.5)
        ax.plot(per, S, "o", color=colors[m], ms=6, mec="white", mew=1.5)
        ax.text(per[-1] + 2, S[-1], f"m = {m}   (η ≈ {eta:.3f})", va="center", fontsize=9)
    ax.set_xlim(0, per[-1] + 28)
    ax.set_xlabel("obwód obszaru (w stałych sieci)")
    ax.set_ylabel("entropia splątania S")
    ax.grid(True, color="#808080", alpha=0.2, lw=0.6)
    for s in ax.spines.values():
        s.set_visible(False)
    ax.tick_params(length=0)
    fig.tight_layout()
    fig.savefig("assets/img/prawo-pola.svg", transparent=True)
    if len(sys.argv) > 1:
        fig.savefig(sys.argv[1], dpi=110)
