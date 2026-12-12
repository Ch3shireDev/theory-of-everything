"""Wzór Koidego dla leptonów naładowanych — przykład liczbowej „zagadki”. (rozdział 21)
Q = (m_e + m_mu + m_tau) / (sqrt(m_e) + sqrt(m_mu) + sqrt(m_tau))^2  ?=  2/3
Masy biegunowe (PDG), MeV.
Uruchom: python3 skrypty/koide.py
"""
import numpy as np

def Q(m):
    m = np.array(m, float)
    return m.sum() / np.sqrt(m).sum() ** 2

me, mmu, mtau, dtau = 0.51099895, 105.6583755, 1776.86, 0.12
q = Q([me, mmu, mtau])
dq = (Q([me, mmu, mtau + dtau]) - Q([me, mmu, mtau - dtau])) / 2
print(f"leptony: Q = {q:.7f} ± {abs(dq):.7f},  2/3 = {2/3:.7f},  odchylenie = {(q - 2/3) / abs(dq):+.2f} sigma")
# przewidywanie masy taonu z Q = 2/3
from scipy.optimize import brentq
mt_pred = brentq(lambda x: Q([me, mmu, x]) - 2 / 3, 1000, 3000)
print(f"przewidywana m_tau = {mt_pred:.3f} MeV  (pomiar {mtau} ± {dtau})")
# kwarki (masy biegną — wynik zależy od schematu; tu orientacyjne MS-bar przy 2 GeV / własnej skali)
print(f"kwarki u,c,t: Q = {Q([2.16, 1270, 172690]):.3f}")
print(f"kwarki d,s,b: Q = {Q([4.67, 93.4, 4180]):.3f}")
# test: te same leptony z masami biegnącymi przy M_Z (przybliżone, MeV)
print(f"leptony przy M_Z (masy biegnące ~): Q = {Q([0.48657, 102.72, 1746.2]):.5f}")
