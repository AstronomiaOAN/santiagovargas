"""Ejercicio B.2: atmósfera gris. Solución formal numérica y oscurecimiento al limbo."""
import numpy as np
def emergente(S, mu, taumax=60.0, n=4000):
    tau = np.concatenate([[0], np.geomspace(1e-4, taumax, n)])
    s = S(tau); I = s[-1]              # condición de contorno: medio opaco
    for k in range(len(tau)-1, 0, -1): # corto alcance con S lineal en cada tramo
        d = (tau[k]-tau[k-1])/mu; e = np.exp(-d)
        a = (1-e)/d if d > 1e-6 else 1-d/2
        I = I*e + s[k-1]*(1-a) + s[k]*(a-e)
    return I
S = lambda t: 0.75*(t+2/3)             # en unidades de sigma Teff^4/pi
I1 = emergente(S, 1.0)
print(" mu   I(mu)/I(1)  (2+3mu)/5")
for mu in (1.0, 0.8, 0.6, 0.4, 0.2, 0.1):
    print(f"{mu:.1f}   {emergente(S, mu)/I1:.5f}    {(2+3*mu)/5:.5f}")
