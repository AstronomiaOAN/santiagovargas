"""Ejercicio B.4: fulguración M2.5 del 7 de junio de 2011 con datos reales de GOES-15."""
from pathlib import Path
import numpy as np
from astropy.io import fits
d = Path(__file__).resolve().parent.parent/"datos"/"go1520110607.fits"
with fits.open(d) as h:
    t = np.ravel(h[2].data["TIME"])/3600; F = np.squeeze(h[2].data["FLUX"])
A = F[:, 0]; ok = (t > 5.8) & (t < 9.0) & (A > 0); t, A, B = t[ok], A[ok], F[ok, 1]
k = np.argmax(A); fondo = np.median(A[t < 6.1])
hh = lambda x: f"{int(x):02d}:{int(x%1*60):02d}"
print("máximo", hh(t[k]), "UT ", f"{A[k]:.2e} W/m2", "; fondo", f"{fondo:.1e}")
mitad = fondo+(A[k]-fondo)/2
print("ascenso (mitad-máximo):", f"{(t[k]-t[np.argmax(A > mitad)])*60:.0f} min")
sel = (t > t[k]+0.3) & (t < t[k]+1.2)
a, b = np.polyfit(t[sel], np.log(A[sel]-0.9*fondo), 1)
print("tiempo de decaimiento:", f"{-60/a:.0f} min")
E1 = np.trapezoid(A-fondo, t*3600)*2*np.pi*1.496e11**2
print("energía radiada en 1-8 A:", f"{E1:.1e} J")
