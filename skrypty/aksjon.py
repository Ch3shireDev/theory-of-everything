"""Aksjon jako ciemna materia: mechanizm niedopasowania (misalignment). (rozdział 19)

Przybliżone wzory z literatury (dokładność ~ czynnik 2):
  m_a ≈ 5.7 μeV * (1e12 GeV / f_a)
  Omega_a h^2 ≈ 0.12 * theta_i^2 * (f_a / 9e11 GeV)^1.165   (scenariusz przed-inflacyjny)
Szukamy f_a, przy którym aksjony dają CAŁĄ ciemną materię: Omega h^2 = 0.12.
Uruchom: python3 skrypty/aksjon.py
"""
import numpy as np

for th in [0.3, 0.5, 1.0, 1.5, 2.0, 2.5]:
    fa = 9e11 * th ** (-2 / 1.165)
    ma = 5.7 * 1e12 / fa
    print(f"theta_i = {th:3.1f}:  f_a = {fa:.1e} GeV,  m_a = {ma:6.2f} μeV")
