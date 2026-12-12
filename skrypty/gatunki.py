"""Ile splątania wnosi każdy rodzaj pola? (problem gatunków, rozdział 12)

Sieć 2D L x L, obszar = kwadrat l x l, dopasowanie S = eta * obwód + c.
  (a) fermiony (jak w prawo_pola.py), masa m,
  (b) dwa gatunki fermionów sprzężone członem g * (c1^+ c2 + h.c.) w każdym węźle,
  (c) bozony: sieć oscylatorów harmonicznych, H = 1/2 sum pi^2 + 1/2 phi K phi,
      K = (mu^2 + 4) 1 - (macierz sąsiedztwa); entropia z X = <phi phi>, P = <pi pi>.
Uruchom: python3 skrypty/gatunki.py
"""
import numpy as np
from prawo_pola import L

LS = np.arange(2, 17, 2)

def lattice(L):
    idx = lambda x, y: (x % L) * L + (y % L)
    Adj = np.zeros((L * L, L * L))
    for x in range(L):
        for y in range(L):
            for dx, dy in [(1, 0), (0, 1)]:
                i, j = idx(x, y), idx(x + dx, y + dy)
                Adj[i, j] = Adj[j, i] = 1
    stag = np.array([1 if (x + y) % 2 == 0 else -1 for x in range(L) for y in range(L)], float)
    return idx, Adj, stag

idx, Adj, stag = lattice(L)
region = lambda l: [idx(x, y) for x in range(l) for y in range(l)]

def S_fermion(C, sites):
    v = np.clip(np.linalg.eigvalsh(C[np.ix_(sites, sites)]), 1e-14, 1 - 1e-14)
    return -np.sum(v * np.log(v) + (1 - v) * np.log(1 - v))

def fermion_eta(m, g=None):
    N = L * L
    H1 = -Adj + np.diag(m * stag)
    if g is None:
        H = H1
        fill = N // 2
        sites = lambda l: region(l)
    else:
        H = np.block([[H1, g * np.eye(N)], [g * np.eye(N), H1]])
        fill = N
        sites = lambda l: region(l) + [N + s for s in region(l)]
    E, U = np.linalg.eigh(H)
    occ = U[:, :fill]
    C = occ @ occ.T
    S = np.array([S_fermion(C, sites(l)) for l in LS])
    return np.polyfit(4 * LS, S, 1)[0]

def boson_eta(mu):
    K = (mu ** 2 + 4) * np.eye(L * L) - Adj
    w, V = np.linalg.eigh(K)
    X = 0.5 * (V / np.sqrt(w)) @ V.T
    P = 0.5 * (V * np.sqrt(w)) @ V.T
    S = []
    for l in LS:
        A = region(l)
        ev = np.linalg.eigvals(X[np.ix_(A, A)] @ P[np.ix_(A, A)]).real
        nu = np.sqrt(np.clip(ev, 0.25 + 1e-15, None))
        S.append(np.sum((nu + 0.5) * np.log(nu + 0.5) - (nu - 0.5) * np.log(nu - 0.5)))
    return np.polyfit(4 * LS, np.array(S), 1)[0]

if __name__ == "__main__":
    e1 = fermion_eta(1.0)
    print(f"fermion m=1: eta = {e1:.4f}")
    for g in [0.0, 0.3, 1.0, 2.0]:
        e2 = fermion_eta(1.0, g)
        print(f"2 gatunki, g={g}: eta = {e2:.4f}  (2*eta1 = {2*e1:.4f}, stosunek {e2/(2*e1):.3f})")
    for mu in [0.5, 1.0, 2.0]:
        print(f"bozon mu={mu}: eta = {boson_eta(mu):.4f}")
