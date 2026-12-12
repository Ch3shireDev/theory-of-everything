"""Hierarchia mas bez dostrajania: transmutacja wymiarowa i ograniczenie Vissaniego.
(rozdział 18)
Uruchom: python3 skrypty/hierarchia.py
"""
import numpy as np

MZ, MP = 91.1876, 1.22e19
a_s = 0.1180
# 1) skala QCD z alfa_s(M_Z), jedna pętla, nf = 5
b5 = 11 - 2 * 5 / 3
print(f"Lambda_QCD (1 pętla, nf=5) = {1000 * MZ * np.exp(-2 * np.pi / (b5 * a_s)):.0f} MeV")
# 2) alfa_s przy M_P (jedna pętla, nf=5 do m_t, nf=6 wyżej)
mt = 172.7
inv = 1 / a_s + b5 / (2 * np.pi) * np.log(mt / MZ)
b6 = 11 - 2 * 6 / 3
inv_P = inv + b6 / (2 * np.pi) * np.log(MP / mt)
print(f"1/alfa_s(M_P) = {inv_P:.1f}")
print("Lambda/M_P = exp(-2 pi / (b0 alfa(M_P))), b0 = 7:")
for ia in [40, 45, inv_P, 55, 60]:
    print(f"  1/alfa(M_P) = {ia:5.1f}  ->  Lambda/M_P = {np.exp(-2 * np.pi * ia / b6):.1e}")
# 3) ograniczenie Vissaniego: poprawka do m_H^2 od ciężkiego nu_R
v, mH, mnu = 246.0, 125.0, 0.05e-9
# y^2 = 2 m_nu M / v^2 ; delta m_H^2 ~ y^2 M^2 / (4 pi^2)  <=  m_H^2
M = (4 * np.pi ** 2 * v ** 2 * mH ** 2 / (2 * mnu)) ** (1 / 3)
print(f"Vissani: M_N <~ {M:.1e} GeV  (dla m_nu = 0.05 eV)")
