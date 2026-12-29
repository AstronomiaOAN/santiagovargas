"""Ejercicio B.1: atmósfera isoterma. Euler y Runge-Kutta 4 frente a la solución exacta."""
import numpy as np
f = lambda y: -y                       # y = P/P0, z en alturas de escala
def integra(h, metodo, zmax=5.0):
    y, n = 1.0, round(zmax/h)
    for _ in range(n):
        if metodo == "euler":
            y += h*f(y)
        else:
            k1 = f(y); k2 = f(y+h/2*k1); k3 = f(y+h/2*k2); k4 = f(y+h*k3)
            y += h/6*(k1+2*k2+2*k3+k4)
    return y
exacta = np.exp(-5)
print("  h/H    Euler      RK4")
for h in (0.5, 0.25, 0.125, 0.0625):
    e = [abs(integra(h, m)/exacta-1) for m in ("euler", "rk4")]
    print(f"{h:6.4f}  {e[0]:.2e}  {e[1]:.2e}")
