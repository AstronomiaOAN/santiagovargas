"""Ejercicio B.3: onda magnetosónica rápida en MHD ideal 1D (B perpendicular a x).
Volúmenes finitos, flujo de Rusanov, con y sin reconstrucción lineal limitada."""
import numpy as np
g, rho0, p0, B0 = 5/3, 1.0, 0.6, 1.0   # unidades con mu0 = 1
cf = np.sqrt(g*p0/rho0 + B0**2/rho0)
def prim(U):
    r, m, B, E = U; v = m/r
    return r, v, B, (g-1)*(E-0.5*r*v*v-0.5*B*B)
def flujo(U):
    r, v, B, p = prim(U); pt = p+0.5*B*B
    return np.array([r*v, r*v*v+pt, v*B, (U[3]+pt)*v]), np.abs(v)+np.sqrt(g*p/r+B*B/r)
def dU(U, dx, orden):
    s = 0*U
    if orden == 2:                     # limitador minmod
        a, b = U-np.roll(U, 1, 1), np.roll(U, -1, 1)-U
        s = np.where(a*b > 0, np.sign(a)*np.minimum(abs(a), abs(b)), 0)
    L, R = U+s/2, np.roll(U-s/2, -1, 1)
    (FL, cL), (FR, cR) = flujo(L), flujo(R)
    F = 0.5*(FL+FR)-0.5*np.maximum(cL, cR)*(R-L)
    return -(F-np.roll(F, 1, 1))/dx
def corre(n, C, orden, amp=1e-3):
    x = (np.arange(n)+0.5)/n; dx = 1/n; d = amp*np.sin(2*np.pi*x)
    r, v, B, p = rho0*(1+d), cf*d, B0*(1+d), p0*(1+g*d)
    U = np.array([r, r*v, B, p/(g-1)+0.5*r*v*v+0.5*B*B]); t, T = 0.0, 1/cf
    while t < T-1e-12:
        dt = min(C*dx/flujo(U)[1].max(), T-t)
        U1 = U+dt*dU(U, dx, orden); U = 0.5*(U+U1+dt*dU(U1, dx, orden)); t += dt
        if not np.isfinite(U).all() or abs(U[0]-1).max() > 1: return np.nan
    return 2*abs(np.mean((U[0]-1)*np.exp(-2j*np.pi*x)))/amp
print(f"velocidad rápida = {cf:.4f}")
print("  N    C    amplitud (orden 1)  amplitud (orden 2)")
for n, C in ((50, .5), (100, .5), (200, .5), (100, .9), (100, 2.2)):
    print(f"{n:4d}  {C:.1f}   {corre(n, C, 1):.4f}              {corre(n, C, 2):.4f}")
