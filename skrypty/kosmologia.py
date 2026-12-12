"""Stała kosmologiczna: oszacowanie holograficzne i holograficzna ciemna energia.
(rozdział 20)
Uruchom: python3 skrypty/kosmologia.py
"""
import numpy as np

hbar = 6.582e-25          # GeV s
H0 = 67.4 * 1e3 / 3.0857e22 * hbar   # GeV
Mp = 2.435e18             # zredukowana masa Plancka, GeV
OmL = 0.685
rho_c = 3 * Mp ** 2 * H0 ** 2
rho_L = OmL * rho_c
print(f"H0 = {H0:.3e} GeV")
print(f"rho_Lambda = {rho_L:.2e} GeV^4 = ({rho_L ** 0.25 * 1e12:.2f} meV)^4")
print(f"M_P^4 (zredukowana) / rho_Lambda = {Mp ** 4 / rho_L:.1e}")
print(f"M_P^2 H0^2 / rho_Lambda = {Mp ** 2 * H0 ** 2 / rho_L:.2f}")
# entropia de Sittera S = 8 pi^2 M_P^2 / H^2 (zredukowana M_P), H_Lambda = H0 sqrt(OmL)
HL = H0 * np.sqrt(OmL)
S = 8 * np.pi ** 2 * Mp ** 2 / HL ** 2
print(f"S_dS = {S:.1e},  kubitów = {S / np.log(2):.1e}")

# Holograficzna ciemna energia (Li 2004), horyzont zdarzeń:
# dOmega/dlna = Omega (1 - Omega) (1 + 2 sqrt(Omega) / c),  w = -1/3 - 2 sqrt(Omega) / (3c)
print("\nHolograficzna ciemna energia (Li 2004):")
for c in [0.8, 1.0, 1.2]:
    Om, a0 = OmL, 1.0
    f = lambda Om: Om * (1 - Om) * (1 + 2 * np.sqrt(Om) / c)
    w = lambda Om: -1 / 3 - 2 * np.sqrt(Om) / (3 * c)
    # w(a) blisko a=1: dw/da = dw/dOm * dOm/da
    dw_dOm = -1 / (3 * c * np.sqrt(Om))
    wa = -dw_dOm * f(Om)  # w(a) = w0 + wa (1 - a)  =>  wa = -dw/da
    print(f"  c = {c}: w0 = {w(Om):.3f}, wa = {wa:+.3f}")
