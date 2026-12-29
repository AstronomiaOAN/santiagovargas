"""Banda del Capítulo 16: magnetosfera en el plano mediodía-medianoche. Campo = dipolo + dipolo imagen (compresión diurna) + lámina de corriente de la cola;
magnetopausa de Shue et al. (1997) y arco de choque con la misma forma funcional. La Tierra está ampliada."""
import os, numpy as np, cairocffi as cairo
from PIL import Image, ImageFilter
I = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'images'); W, H = 2125, 830; E = 29.; X0, Y0 = 1430., 415.; rng = np.random.default_rng(3)
def A(x, z):                                  # la cola deriva de un potencial A_y, de modo que div B = 0
    g = .5*(1+np.tanh((-x-9)/4.5)); return -62e-5*2.*np.log(np.cosh(z/2.))*g
def B(p):
    x, z = p; b = np.zeros(2)
    for m, xo in ((-1., 0.), (-28., 40.)): dx = x-xo; r2 = dx*dx+z*z; r5 = r2**2.5; b += m*np.array([3*dx*z, 2*z*z-dx*dx])/r5
    h = 1e-3; return b+np.array([-(A(x, z+h)-A(x, z-h))/(2*h), (A(x+h, z)-A(x-h, z))/(2*h)])
def mp(th, r0, a): return r0*(2/(1+np.cos(th)))**a
def dentro(p, r0=10.4, a=.56): r = np.hypot(*p); return r < mp(np.arccos(np.clip(p[0]/r, -1, 1)), r0, a)
def linea(la, s):                             # la: latitud magnética en la superficie; s=+1 lado diurno, -1 nocturno
    p = np.array([s*np.cos(la), np.sin(la)])*1.02; q = [p]; sg = 1 if B(p)@p > 0 else -1
    for _ in range(9000):
        r = np.hypot(*p); dt = .012*max(r, 1); k = B(p); k = k/np.hypot(*k); m = p+sg*k*dt/2; k = B(m); p = p+sg*k/np.hypot(*k)*dt; q.append(p)
        if np.hypot(*p) < 1 or p[0] < -34 or not dentro(p): break
    return np.array(q), np.hypot(*p) < 1
S = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(S); g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, .025, .055, .10); g.add_color_stop_rgb(1, .055, .10, .16); c.set_source(g); c.paint(); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND)
T = lambda x, z: (X0-x*E, Y0-z*E)            # el Sol queda a la izquierda
for _ in range(900): v = rng.random()**6; c.set_source_rgba(.85, .92, 1, .15+.7*v); c.arc(rng.random()*W, rng.random()*H, .6+1.7*v, 0, 7); c.fill()
def traza(P, col, al, w, cierra=False):
    c.move_to(*T(*P[0])); [c.line_to(*T(*p)) for p in P[1:]]; c.close_path() if cierra else None; c.set_source_rgba(*col, al); c.set_line_width(w); c.stroke()
th = np.linspace(-2.62, 2.62, 500); cp = lambda r0, a: np.c_[mp(th, r0, a)*np.cos(th), mp(th, r0, a)*np.sin(th)]; M = cp(10.4, .56); K = cp(13.6, .70)
c.move_to(*T(*K[0])); [c.line_to(*T(*p)) for p in K]; [c.line_to(*T(*p)) for p in M[::-1]]; c.close_path(); G = cairo.RadialGradient(*T(8, 0), 40, *T(0, 0), 900); G.add_color_stop_rgba(0, 1, .72, .30, .34); G.add_color_stop_rgba(.55, .70, .35, .62, .20); G.add_color_stop_rgba(1, .35, .25, .60, .10); c.set_source(G); c.fill()
c.move_to(*T(*M[0])); [c.line_to(*T(*p)) for p in M]; c.close_path(); c.set_source_rgba(.10, .22, .42, .38); c.fill()
sh = lambda t: mp(t, 13.6, .70)
for z0 in np.linspace(-13.6, 13.6, 26):       # viento solar: recto hasta el choque; después, desviado sin cruzar la magnetopausa y con el flujo conservado
    tt = np.linspace(.001, 2.62, 3000); t0 = tt[np.argmax(sh(tt)*np.sin(tt) >= abs(z0))]; t = np.linspace(t0, 2.62, 260); q = (abs(z0)/(sh(t)*np.sin(t)))**2; r = mp(t, 10.4, .56)+(sh(t)-mp(t, 10.4, .56))*q
    xs = sh(t0)*np.cos(t0); P = np.r_[np.c_[np.linspace(50, xs, 200), np.full(200, z0)], np.c_[r*np.cos(t), np.sign(z0)*r*np.sin(t)]]
    for a_, b_ in zip(P[:-2:2], P[2::2]):
        al = .55*np.clip((T(*a_)[0]-120)/900, .10, 1); c.set_source_rgba(1, .80, .48, al); c.set_line_width(1.5); c.move_to(*T(*a_)); c.line_to(*T(*b_)); c.stroke()
for w, al in ((16, .07), (8, .14), (3, .9)): traza(K, (1, .74, .32), al, w)
for w, al in ((9, .08), (2.2, .75)): traza(M, (.80, .60, .95), al, w)
n = 0
for s in (1, -1):
    for la in np.radians(np.r_[np.arange(56, 78.1, 2.2), np.arange(78.5, 90, 1.6)]):
        for h_ in (1, -1):
            q, ce = linea(h_*la, s)
            if ce and h_ < 0: continue
            if not ce and q[-1, 0] > -30: continue   # se omiten las que cruzan la frontera del modelo en la cúspide
            n += 1; col = (.45, .74, 1) if ce else (.90, .95, 1)
            for w, al in ((8, .10), (2.1, .92 if ce else .72)): traza(q, col, al, w)
p = Image.open(I+'/portada_original.jpg'); TX, TY, TR = 3700, 4572, 95
b = np.asarray(p.crop((TX-TR, TY-TR, TX+TR, TY+TR))).astype(float); RT = 40; yy, xx = np.mgrid[:2*RT, :2*RT]; u = (xx+.5-RT)/RT; v = (yy+.5-RT)/RT; r = np.hypot(u, v); im = np.asarray(Image.fromarray(b.astype(np.uint8)).resize((2*RT, 2*RT), Image.LANCZOS)).astype(float)
o = np.frombuffer(bytes(S.get_data()), np.uint8).reshape(H, W, 4)[..., 2::-1].astype(float).copy(); al = np.clip((1-r)*RT, 0, 1)[..., None]; luz = np.clip(.62-.85*u, .10, 1.35)[..., None]
x, y = int(X0)-RT, int(Y0)-RT; o[y:y+2*RT, x:x+2*RT] = o[y:y+2*RT, x:x+2*RT]*(1-al)+np.clip(im*luz*1.15, 0, 255)*al
Image.fromarray(np.clip(o, 0, 255).astype(np.uint8)).save(I+'/fotos/magnetosfera_calculada.jpg', quality=94); print(n, 'líneas')
