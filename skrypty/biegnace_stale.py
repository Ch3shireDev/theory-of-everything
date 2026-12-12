"""Jednopętlowy bieg odwrotności stałych sprzężenia SM i MSSM.

1/alpha_i(mu) = 1/alpha_i(M_Z) - b_i/(2 pi) * ln(mu/M_Z)
alpha_1 w normalizacji GUT (alpha_1 = 5/3 alpha_Y).
Uruchom: python3 skrypty/biegnace_stale.py  -> assets/img/biegnace-stale.svg
"""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

MZ = 91.1876  # GeV
# Wartości przy M_Z (PDG, schemat MS-bar, przybliżone)
alpha_em_inv = 127.95
sin2w = 0.23122
alpha_s = 0.1180
a1_inv = (3 / 5) * alpha_em_inv * (1 - sin2w)
a2_inv = alpha_em_inv * sin2w
a3_inv = 1 / alpha_s
start = np.array([a1_inv, a2_inv, a3_inv])

B = {
    "Model Standardowy": np.array([41 / 10, -19 / 6, -7.0]),
    "MSSM (supersymetria od ~1 TeV)": np.array([33 / 5, 1.0, -3.0]),
}
M_SUSY = 1000.0

def run(mu, b, mu0, a0):
    return a0 - b / (2 * np.pi) * np.log(mu / mu0)

def curves(name, mu):
    if name.startswith("MSSM"):
        bsm = B["Model Standardowy"]; bs = B[name]
        a_at = run(M_SUSY, bsm, MZ, start)
        out = np.where(mu[:, None] < M_SUSY,
                       run(mu[:, None], bsm, MZ, start),
                       run(mu[:, None], bs, M_SUSY, a_at))
        return out
    return run(mu[:, None], B[name], MZ, start)

def crossings(name):
    mu = np.logspace(np.log10(MZ), 19, 20000)
    a = curves(name, mu)
    res = {}
    for (i, j) in [(0, 1), (0, 2), (1, 2)]:
        d = a[:, i] - a[:, j]
        k = np.where(np.sign(d[:-1]) != np.sign(d[1:]))[0]
        if len(k):
            res[(i + 1, j + 1)] = (mu[k[0]], a[k[0], i])
    return res

if __name__ == "__main__":
    print(f"start: 1/a1={a1_inv:.2f} 1/a2={a2_inv:.2f} 1/a3={a3_inv:.2f}")
    for name in B:
        print(name)
        for (i, j), (m, a) in crossings(name).items():
            print(f"  alfa{i} = alfa{j} przy mu = {m:.2e} GeV, 1/alfa = {a:.1f}")

    colors = ["#257de0", "#f47230", "#00b894"]
    labels = [r"$1/\alpha_1$  (U(1)$_Y$)", r"$1/\alpha_2$  (SU(2))", r"$1/\alpha_3$  (SU(3))"]
    ink, muted, grid = "#808080", "#808080", "#80808040"
    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10,
                         "text.color": ink, "axes.labelcolor": ink,
                         "xtick.color": muted, "ytick.color": muted})
    fig, axes = plt.subplots(1, 2, figsize=(9, 3.8), sharey=True)
    mu = np.logspace(np.log10(MZ), 19, 600)
    for ax, name in zip(axes, B):
        a = curves(name, mu)
        for i in range(3):
            ax.plot(mu, a[:, i], color=colors[i], lw=2, solid_capstyle="round")
            ax.text(mu[-1] * 1.4, a[-1, i], labels[i], color=ink, va="center", fontsize=9)
        ax.set_xscale("log")
        ax.set_xlim(MZ, 1e19)
        ax.set_ylim(0, 65)
        ax.set_title(name, fontsize=10, color=ink, loc="left")
        ax.set_xlabel("energia $\\mu$ [GeV]")
        ax.grid(True, color="#808080", alpha=0.2, lw=0.6)
        for s in ax.spines.values():
            s.set_visible(False)
        ax.tick_params(length=0)
    axes[0].set_ylabel("$1/\\alpha$")
    fig.tight_layout(w_pad=7)
    fig.savefig("assets/img/biegnace-stale.svg", transparent=True)
    import sys
    if len(sys.argv) > 1:
        fig.savefig(sys.argv[1], dpi=110)
