"""Láminas de apertura de las cinco partes (página completa, fondo azul oscuro de la portada).
I, el Sol en calma; II, el Sol con manchas; III, el campo magnético; IV, una eyección de masa coronal; V, el viento solar y la Tierra.
El disco es una imagen real de SDO/HMI. Las líneas de campo se calculan en aproximación potencial con el magnetograma de HMI del mismo día.
La eyección, el viento y la magnetosfera son esquemáticos. Requiere: gcc -O3 -march=native -ffast-math -fopenmp -shared -fPIC -o campo.so campo.c -lm"""
import os, sys, ctypes, subprocess, tempfile, numpy as np, cairocffi as cairo
from PIL import Image
AQUI = os.path.dirname(os.path.abspath(__file__)); IMG = os.path.join(AQUI, '..', 'images'); F = os.path.join(IMG, 'fotos')
FONDO = (.055, .102, .165); W, H = 2125, 2750; CX, CY, R = 800., 1600., 480.; RS = 2.5
CAL, TIB, MAG, CIA = (1., .42, .36), (.45, .70, 1.), (1., .45, .95), (.45, 1., .95)
def px(P): return CX+R*P[..., 0], CY-R*P[..., 1]
def vec(lat, lon): a, o = np.radians(lat), np.radians(lon); return np.array([np.cos(a)*np.sin(o), np.sin(a), np.cos(a)*np.cos(o)])
def disco(k):
    im = Image.open(os.path.join(F, 'hmi_2019.jpg' if k == 1 else 'hmi_2024.jpg')).convert('RGB'); n = int(round(2060*R/1000)); im = im.resize((n, n), Image.LANCZOS)
    g = (np.arange(n)+.5-n/2)/R; q = np.hypot(*np.meshgrid(g, g)); al = np.clip((1.0005-q)*R/1.2, 0, 1); a = np.asarray(im)*al[..., None]
    b = np.zeros((n, n, 4), np.uint8); b[..., :3] = a[..., ::-1]; b[..., 3] = al*255; return cairo.ImageSurface.create_for_data(bytearray(b.tobytes()), cairo.FORMAT_ARGB32, n, n), n
# ---------- campo potencial a partir del magnetograma ----------
def lineas():
    so = os.path.join(tempfile.gettempdir(), 'campo.so')
    if not os.path.exists(so): subprocess.check_call(['gcc', '-O3', '-march=native', '-ffast-math', '-fopenmp', '-shared', '-fPIC', '-o', so, os.path.join(AQUI, 'campo.c'), '-lm'])
    M = np.asarray(Image.open(os.path.join(F, 'hmi_2024_mag.png')).convert('L')).astype(float); cx, cy, r = 547.8, 547.5, 502.; s = 8; n = 1096//s
    B = (M-128)/128; Y, X = np.mgrid[:1096, :1096]; x, y = (X-cx)/r, (cy-Y)/r; q = x*x+y*y; mu = np.sqrt(np.clip(1-q, 1e-9, 1)); ok = q < .94; B = np.where(ok & (abs(B) > .14), B, 0)
    fl = B/np.maximum(mu, .3)**2/r**2; bl = lambda a: a[:n*s, :n*s].reshape(n, s, n, s).sum((1, 3)); Q = bl(fl); w = bl(abs(fl))+1e-30; xb, yb = bl(abs(fl)*x)/w, bl(abs(fl)*y)/w
    m = abs(Q) > 3e-6; Q, xb, yb = Q[m], xb[m], yb[m]; zb = np.sqrt(np.clip(1-xb**2-yb**2, 0, 1)); P = np.stack([xb, yb, zb], -1); P *= .985/np.linalg.norm(P, axis=1)[:, None]
    # flujo neto compensado con una distribución uniforme, y un campo polar débil
    i = np.arange(600)+.5; ph = np.pi*(1+5**.5)*i; zz = 1-2*i/600; U = np.stack([np.sqrt(1-zz**2)*np.cos(ph), zz, np.sqrt(1-zz**2)*np.sin(ph)], -1)*.95
    pol = np.where(abs(zz) > .85, np.sign(zz), 0)*abs(Q).sum()*.07/90; QU = -Q.sum()/600-pol; q0 = np.r_[Q, QU]; p0 = np.r_[P, U]; a = np.linalg.norm(p0, axis=1)
    qq = np.r_[q0, -q0*RS/a]; pp = np.r_[p0, p0*(RS/a)[:, None]**2]; print('cargas', len(qq))
    rng = np.random.default_rng(4); pr = abs(Q)**.7; j = rng.choice(len(Q), 520, replace=False, p=pr/pr.sum()); S1 = P[j]/np.linalg.norm(P[j], axis=1)[:, None]; i = np.arange(420)+.5; ph = np.pi*(1+5**.5)*i; zz = 1-2*i/420
    S2 = np.stack([np.sqrt(1-zz**2)*np.cos(ph), zz, np.sqrt(1-zz**2)*np.sin(ph)], -1); S = np.r_[S1, S2]*1.004; m = len(S); N = 2600
    out = np.zeros((m, N, 3)); ln = np.zeros(m, np.int32); sg = np.zeros(m, np.int32); L = ctypes.CDLL(so); d = lambda v: np.ascontiguousarray(v, float).ctypes.data_as(ctypes.POINTER(ctypes.c_double)); I = lambda v: v.ctypes.data_as(ctypes.POINTER(ctypes.c_int))
    L.lineas(len(qq), d(qq), d(pp), ctypes.c_double(RS), m, d(S), ctypes.c_double(5.), ctypes.c_double(.012), N, out.ctypes.data_as(ctypes.POINTER(ctypes.c_double)), I(ln), I(sg))
    return [(out[i, :ln[i]], sg[i] > 0, i < len(S1)) for i in range(m) if ln[i] > 10]
LIN = None
def trazo(c, P, col, lw, al, des=None, m=5):
    X, Y = px(P); z = P[:, 2]; oc = (z < 0) & (np.hypot(P[:, 0], P[:, 1]) < 1); r = np.linalg.norm(P, axis=1)
    for i in range(0, len(P)-1, m):
        j = min(i+m, len(P)-1)
        if oc[i:j+1].any(): continue
        a = al*(1 if z[i] > 0 else .5)*(1 if des is None else np.clip((des[1]-r[i])/(des[1]-des[0]), 0, 1))
        if a < .01: continue
        c.set_source_rgba(*col, a); c.set_line_width(lw*(1 if z[i] > 0 else .75)); c.move_to(X[i], Y[i]); [c.line_to(X[k], Y[k]) for k in range(i+1, j+1)]; c.stroke()
def campo(c, frente):
    global LIN
    if LIN is None: LIN = lineas()
    for P, pos, act in LIN:
        r = np.linalg.norm(P, axis=1); ab = r[-1] > RS
        if (P[:max(4, len(P)//3), 2].mean() > 0) != frente: continue
        en = np.hypot(P[0, 0], P[0, 1]) < .97 and P[0, 2] > 0
        if ab: trazo(c, P, CAL if pos else TIB, 2.2, .85, (1.5, 3.0))
        elif r.max() > 1.035: trazo(c, P, (.12, .02, .0) if en and r.max() < 1.35 else (1, 1, 1), 1.9, .62 if en else .75)
# ---------- eyección de masa coronal: cuerda de flujo anclada en el limbo oeste ----------
def cuerda():
    e = vec(20, 76); t = np.cross([0, 1, 0], e); t /= np.linalg.norm(t); n = np.cross(e, t); g = np.radians(58); t, n = t*np.cos(g)+n*np.sin(g), n*np.cos(g)-t*np.sin(g)
    s = np.sin(np.linspace(-np.pi/2, np.pi/2, 1500)); alto = .95+1.12*(1-np.abs(s)**2.6)**.62; anc = .74*np.sign(s)*np.abs(s)**.75*(1-np.abs(s)**5)**.5+.08*s
    A = e*alto[:, None]+t*anc[:, None]; T = np.gradient(A, axis=0); T /= np.linalg.norm(T, axis=1)[:, None]; N = np.cross(T, n); N /= np.linalg.norm(N, axis=1)[:, None]; return A, N, np.cross(T, N), .05+.30*(1-np.abs(s)**2.2)**1.05, e
def cme(c, frente):
    A, N, Bn, a, e = cuerda(); L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(A, axis=0), axis=1))]; L /= L[-1]
    for f, col, m, vu in ((1., MAG, 16, 3.1), (.62, CIA, 10, 3.6), (.28, (1, 1, 1), 5, 4.0)):
        for i in range(m):
            ph = 2*np.pi*(i/m+vu*L); P = A+(a*f)[:, None]*(np.cos(ph)[:, None]*N+np.sin(ph)[:, None]*Bn); z = P[:, 2]-A[:, 2]; X, Y = px(P); oc = (P[:, 2] < 0) & (np.hypot(P[:, 0], P[:, 1]) < 1)
            for j in range(0, len(P)-4, 4):
                if (z[j] > 0) != frente or oc[j:j+5].any(): continue
                c.set_source_rgba(*col, .85 if frente else .38); c.set_line_width(2.8 if frente else 1.8); c.move_to(X[j], Y[j]); [c.line_to(X[u], Y[u]) for u in range(j+1, j+5)]; c.stroke()
def choque(c):
    e = cuerda()[4]; E = np.array([e[0], -e[1]]); E /= np.linalg.norm(E); V = np.array([-E[1], E[0]]); x0, y0 = CX+E[0]*R*1.72, CY+E[1]*R*1.72; th = np.linspace(-1.1, 1.1, 161)
    for i in range(12):
        d = i*6.5
        for j in range(0, 156, 4):
            q = th[j:j+5]; X = x0+E[0]*(R*.72+d)*np.cos(q)+V[0]*(R*1.0+d)*np.sin(q); Y = y0+E[1]*(R*.72+d)*np.cos(q)+V[1]*(R*1.0+d)*np.sin(q)
            c.set_source_rgba(1, .85-.05*i, .55-.04*i, (.9-.072*i)*np.clip(1.15-abs(q[2]), 0, 1)); c.set_line_width(3.2-.2*i); c.move_to(X[0], Y[0]); [c.line_to(u, v) for u, v in zip(X[1:], Y[1:])]; c.stroke()
# ---------- viento solar y Tierra ----------
TX, TY, RT = 1800., 2390., 40.
def viento(c):
    r_ = np.random.default_rng(8); si = np.sin(np.radians(20))
    for i in range(72):                   # espirales de Parker en el plano ecuatorial, visto en perspectiva
        o0 = 2*np.pi*i/72; r = np.linspace(1.15, 5.6, 420); o = o0-.32*(r-1.15); X = CX+R*r*np.sin(o); Z = r*np.cos(o); Y = CY+R*Z*si; at = (Z < 0) & (np.hypot((X-CX)/R, (Y-CY)/R) < 1); s = np.sin(o0+.4) > 0
        for j in range(0, 414, 6):
            if at[j:j+7].any(): continue
            al = np.clip((r[j]-1.2)/1.1, 0, 1)*np.clip((5.6-r[j])/2.2, 0, 1)*(.60 if Z[j] > 0 else .34); c.set_source_rgba(*(CAL if s else TIB), al); c.set_line_width(2.1 if Z[j] > 0 else 1.4); c.move_to(X[j], Y[j]); [c.line_to(X[u], Y[u]) for u in range(j+1, j+7)]; c.stroke()
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    for i in range(3000):
        o = r_.uniform(0, 2*np.pi); r = 1.25+4.6*r_.uniform()**.75; X, Y = CX+R*r*np.sin(o), CY+R*r*np.cos(o); u = np.array([X-CX, Y-CY]); D = np.linalg.norm(u); u /= D; l = r_.uniform(4, 16)
        c.set_source_rgba(1, .95, .8, .55*np.clip((D/R-1.05)/.6, 0, 1)*np.clip((4.6-D/R)/1.6, 0, 1)*np.clip((Y-560)/420, 0, 1)); c.set_line_width(2.); c.move_to(X, Y); c.line_to(X+u[0]*l, Y+u[1]*l); c.stroke()
    c.set_line_cap(cairo.LINE_CAP_BUTT)
def tierra(c):
    rt = RT; g = np.arctan2(TY-CY, TX-CX); c.save(); c.translate(TX, TY); c.rotate(g)
    def mp(r0, al): th = np.linspace(-2.05, 2.05, 200); r = r0*(2/(1+np.cos(th)))**al; return -r*np.cos(th), r*np.sin(th)
    X, Y = mp(4.1, .58); c.move_to(X[0]*rt, Y[0]*rt); [c.line_to(a*rt, b*rt) for a, b in zip(X[1:], Y[1:])]; c.close_path(); c.set_source_rgba(*FONDO, .92); c.fill()
    for r0, al, w, q in ((5.4, .62, 2.6, (1, .8, .5)), (4.1, .58, 3.2, (1, 1, 1))):
        X, Y = mp(r0, al)
        for i in range(0, 197, 3): c.set_source_rgba(*q, np.clip(1.15-(X[i]+r0)/13, 0, 1)*.9); c.set_line_width(w); c.move_to(X[i]*rt, Y[i]*rt); [c.line_to(X[i+k]*rt, Y[i+k]*rt) for k in (1, 2, 3)]; c.stroke()
    for sg in (1, -1):
        for Lq in (1.7, 2.4, 3.2):
            la = np.linspace(-1, 1, 90)*np.arccos(np.sqrt(1/Lq)); r = Lq*np.cos(la)**2; x = sg*r*np.cos(la); y = r*np.sin(la); x = np.where(x > 0, x*(1+.16*np.abs(x)), x*(1-.02*np.abs(x))); c.set_source_rgba(*TIB, .9); c.set_line_width(2.1); c.move_to(x[0]*rt, y[0]*rt); [c.line_to(a*rt, b*rt) for a, b in zip(x[1:], y[1:])]; c.stroke()
        for f in (.55, .9, 1.3):
            q = np.linspace(0, 1, 60); x = .35+8.2*q; y = sg*(np.sqrt(1-.35**2)*(1-q)**3+(1.1+1.75*f)*(1-(1-q)**3)); c.set_line_width(2.)
            for i in range(0, 57, 3): c.set_source_rgba(*TIB, .85*(1-q[i])); c.move_to(x[i]*rt, y[i]*rt); [c.line_to(x[i+k]*rt, y[i+k]*rt) for k in (1, 2, 3)]; c.stroke()
    G = cairo.RadialGradient(-.45*rt, -.1*rt, .1*rt, 0, 0, rt*1.05); G.add_color_stop_rgb(0, .75, .9, 1); G.add_color_stop_rgb(.55, .15, .42, .85); G.add_color_stop_rgb(1, .02, .07, .25); c.arc(0, 0, rt, 0, 2*np.pi); c.set_source(G); c.fill(); c.restore()
    q = 95; im = Image.open(os.path.join(IMG, 'portada_original.jpg')).convert('RGB').crop((3700-q, 4572-q, 3700+q, 4572+q)); n = 2*rt; n = int(n); a = np.asarray(im.resize((n, n), Image.LANCZOS)).astype(float); g_ = (np.arange(n)+.5-n/2)/(n/2); al = np.clip((1-np.hypot(*np.meshgrid(g_, g_)))*n/2, 0, 1)      # la Tierra de la portada
    b = np.zeros((n, n, 4), np.uint8); b[..., :3] = np.clip(a*1.12, 0, 255)[..., ::-1]*al[..., None]; b[..., 3] = al*255; c.set_source_surface(cairo.ImageSurface.create_for_data(bytearray(b.tobytes()), cairo.FORMAT_ARGB32, n, n), TX-n/2, TY-n/2); c.paint()
def lamina(k):
    S = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(S); c.set_source_rgb(*FONDO); c.paint(); c.set_line_join(cairo.LINE_JOIN_ROUND)
    if k >= 5: viento(c)
    if k >= 3: campo(c, False)
    if k >= 4: cme(c, False)
    D, n = disco(k); c.set_source_surface(D, CX-n/2, CY-n/2); c.paint()
    if k >= 3: campo(c, True)
    if k >= 4: cme(c, True); choque(c)
    if k >= 5: tierra(c)
    b = np.frombuffer(bytes(S.get_data()), np.uint8).reshape(H, W, 4)[..., 2::-1].copy(); g = np.clip((np.arange(H)-420)/620, .06, 1)[:, None, None]; b = np.clip(np.array(FONDO)*255+(b-np.array(FONDO)*255)*g, 0, 255).astype(np.uint8); Image.fromarray(b).save(os.path.join(IMG, f'parte{k}.jpg'), quality=91, dpi=(250, 250))
if __name__ == '__main__':
    for k in [int(a) for a in sys.argv[1:]] or range(1, 6): lamina(k)
