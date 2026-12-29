"""Capas de la atmósfera solar sobre una misma región activa, con imágenes reales de SDO y líneas de campo potencial.
Las capas se dibujan de abajo arriba, de modo que cada una tapa los tramos de línea que quedan debajo de ella."""
import os, numpy as np, cairocffi as cairo
from PIL import Image
AQUI = os.path.dirname(os.path.abspath(__file__)); F = os.path.join(AQUI, '..', 'images', 'fotos', 'capas'); W, H = 2680, 2280
PX = .35*.725                                              # Mm por píxel de los recortes (0.35 segundos de arco)
def abre(n): return np.asarray(Image.open(os.path.join(F, n)).convert('RGB')).astype(float)
def tinte(g, c0, c1, c2):                                  # paleta de tres colores para un canal en grises
    t = np.clip(g, 0, 1)[..., None]; a, b, c = (np.array(v, float) for v in (c0, c1, c2)); return np.where(t < .5, a+(b-a)*2*t, b+(c-b)*(2*t-1))
g17 = abre('a1700.jpg').mean(-1); g17 = np.clip((g17-25)/(205-25), 0, 1)
CAPA = [np.clip((abre('continuo.png')-70)*1.55, 0, 255), abre('magneto.png'), tinte(g17, (3, 10, 45), (30, 72, 165), (190, 222, 255)), abre('a304.jpg')*[.93, .85, .85], abre('a171.jpg')]
h, w = CAPA[0].shape[:2]
# geometría: base del paralelogramo, desplazamiento del fondo y altura de cada capa en la página
X0, AN, DX, DY = 410., 1500., 330., 285.; YC = [2085, 1880, 1590, 1290, 985]; YT = 60
ZF = [0, 0, .5, 3., 10.]                                   # altura física (Mm) asociada a cada capa; esquemática
def pagina(x, y, z):                                       # x, y en fracción de la capa (y = 0 al frente); z en Mm
    Y = np.interp(z, [0, .5, 3., 10., 130.], [YC[1], YC[2], YC[3], YC[4], YC[4]-740]); return X0+AN*x+DX*y, Y-DY*y
def pega(c, a, M):
    b = np.full((*a.shape[:2], 4), 255, np.uint8); b[..., :3] = np.clip(a, 0, 255)[..., ::-1]; s = cairo.ImageSurface.create_for_data(bytearray(b.tobytes()), cairo.FORMAT_ARGB32, a.shape[1], a.shape[0])
    c.save(); c.transform(cairo.Matrix(*M)); c.set_source_surface(s, 0, 0); c.get_source().set_filter(cairo.FILTER_BEST); c.paint(); c.restore()
# ---------- campo potencial en caja cartesiana, por Fourier ----------
m = abre('magneto.png').mean(-1); q = 5; hh, ww = h//q, w//q; B0 = (m[:hh*q, :ww*q].reshape(hh, q, ww, q).mean((1, 3))-128)/128; B0[abs(B0) < .05] = 0; B0 = B0[::-1]; d = PX*q
N = 512; A = np.zeros((N, N)); j0, i0 = (N-hh)//2, (N-ww)//2; A[j0:j0+hh, i0:i0+ww] = B0; A -= A.mean(); K = 2*np.pi*np.fft.fftfreq(N, d); KX, KY = np.meshgrid(K, K); k = np.hypot(KX, KY); k[0, 0] = 1; FB = np.fft.fft2(A)
Z = np.r_[0, np.geomspace(.3, 160, 60)]; C = np.stack([np.stack([np.fft.ifft2(FB*np.exp(-k*z)*f).real for f in (-1j*KX/k, -1j*KY/k, 1)]) for z in Z]).astype(np.float32)
def campo(P):
    x, y = P[0]/d+i0, P[1]/d+j0; z = max(P[2], 0); l = min(np.searchsorted(Z, z, 'right')-1, len(Z)-2); f = (z-Z[l])/(Z[l+1]-Z[l]); i, j = int(x), int(y)
    if not (0 < i < N-2 and 0 < j < N-2): return None
    u, v = x-i, y-j; S = C[l:l+2, :, j:j+2, i:i+2]; return np.einsum('a,abcd,c,d', [1-f, f], S, [1-v, v], [1-u, u])
def linea(p, sg):
    P = [p]; p = np.array(p, float)
    for _ in range(4000):
        b = campo(p)
        if b is None: break
        n = np.linalg.norm(b)
        if n < 1e-9: break
        s = max(.12, min(.03*p[2]+.12, 1.5)); q2 = campo(p+sg*b/n*s/2)
        if q2 is None: break
        p = p+sg*q2/np.linalg.norm(q2)*s; P.append(p.copy())
        if p[2] < 0 or p[2] > 128: break
    return np.array(P)
rng = np.random.default_rng(11); yy, xx = np.mgrid[:hh, :ww]; from numpy.lib.stride_tricks import sliding_window_view as sv
su = np.abs(sv(np.pad(B0, 2), (5, 5)).mean((2, 3))); pr = (su**1.5).ravel(); LX, LY = ww*d, hh*d; L = []; us = []
for i in rng.choice(len(pr), 900, replace=False, p=pr/pr.sum()):
    p = np.array([(xx.ravel()[i]+.5)*d, (yy.ravel()[i]+.5)*d, .02])
    if any(np.hypot(*(p[:2]-a)) < 17 for a in us) or su.ravel()[i] < .25: continue
    P = linea(p, np.sign(B0.ravel()[i])); x, y = P[:, 0]/LX, P[:, 1]/LY; ok = (x > .01) & (x < .99) & (y > .01) & (y < .99); n = len(P) if ok.all() else np.argmin(ok)
    if P[:n, 2].max() < 2: continue
    us.append(p[:2]); L.append(np.c_[x[:n], y[:n], P[:n, 2]])
print('líneas', len(L))
S = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(S); c.set_source_rgb(1, 1, 1); c.paint(); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND)
def tramos(z0, z1):
    for P in L:
        X, Y = pagina(P[:, 0], P[:, 1], P[:, 2]); I = (P[:, 2] >= z0) & (P[:, 2] < z1); j = 0
        while j < len(P):
            if not I[j]: j += 1; continue
            e = j
            while e+1 < len(P) and I[e+1]: e += 1
            e2 = min(e+1, len(P)-1); s = max(j-1, 0)
            if e2 > s:
                for lw, col in ((9, (.05, .18, .02, .75)), (5.2, (.62, .95, .25, 1))): c.set_source_rgba(*col); c.set_line_width(lw); c.move_to(X[s], Y[s]); [c.line_to(X[t], Y[t]) for t in range(s+1, e2+1)]; c.stroke()
            j = e+1
def capa(i): pega(c, CAPA[i], (AN/w, 0, -DX/h, DY/h, X0+DX, YC[i]-DY))
def sombra(i): c.set_source_rgba(0, 0, 0, .28); c.move_to(X0+14, YC[i]+16); c.line_to(X0+AN+14, YC[i]+16); c.line_to(X0+AN+DX+14, YC[i]-DY+16); c.line_to(X0+DX+14, YC[i]-DY+16); c.close_path(); c.fill()
capa(0); sombra(1); capa(1); tramos(0, .5); sombra(2); capa(2); tramos(.5, 3); sombra(3); capa(3); tramos(3, 10)
# corona por encima de la capa: emisión calculada sobre miles de líneas de campo, con el brillo que tiene cada pie en la imagen de 171 Å
def lote(P0, sg):                                          # trazado simultáneo (Runge-Kutta de orden 2)
    n = len(P0); P = P0.copy(); viva = np.ones(n, bool); T = [P.copy()]; V = [viva.copy()]
    def cam(P):
        x, y = np.clip(P[:, 0]/d+i0, 1, N-3), np.clip(P[:, 1]/d+j0, 1, N-3); z = np.clip(P[:, 2], 0, Z[-1]-1e-3); l = np.clip(np.searchsorted(Z, z, 'right')-1, 0, len(Z)-2); f = ((z-Z[l])/(Z[l+1]-Z[l]))[:, None]; i, j = x.astype(int), y.astype(int); u, v = (x-i)[:, None], (y-j)[:, None]
        g = lambda k: C[k, :, j, i]*(1-u)*(1-v)+C[k, :, j, i+1]*u*(1-v)+C[k, :, j+1, i]*(1-u)*v+C[k, :, j+1, i+1]*u*v
        b = g(l)*(1-f)+g(l+1)*f; return b/np.maximum(np.linalg.norm(b, axis=1), 1e-12)[:, None]*sg[:, None]
    for _ in range(900):
        h_ = np.clip(.035*P[:, 2]+.2, .2, 2.)[:, None]; b = cam(P); b = cam(P+b*h_/2); P = np.where(viva[:, None], P+b*h_, P); viva = viva & (P[:, 2] > 0) & (P[:, 2] < 150); T.append(P.copy()); V.append(viva.copy())
        if not viva.any(): break
    return np.array(T), np.array(V)
r2 = np.random.default_rng(5); B171 = CAPA[4].sum(-1)/3; B171 = np.asarray(Image.fromarray(B171.astype(np.float32)).resize((ww, hh), Image.BOX))[::-1]; pe = (su**.8*(20+B171)).ravel(); q_ = r2.choice(len(pe), 5200, p=pe/pe.sum())
P0 = np.c_[(xx.ravel()[q_]+r2.random(len(q_)))*d, (yy.ravel()[q_]+r2.random(len(q_)))*d, np.full(len(q_), .05)]; TT, VV = lote(P0, np.sign(B0.ravel()[q_])+(B0.ravel()[q_] == 0))
XT = X0+DX; YT_ = YC[4]-DY; ALT = 670; far = CAPA[4][:26].mean(0); far = np.array([np.convolve(np.pad(far[:, k], 40, mode='edge'), np.ones(41)/41, 'same')[40:-40] for k in range(3)]).T; cerca_ = CAPA[4][:3].mean(0); hz = np.arange(ALT)[:, None, None]
fx = np.linspace(0, w-1, AN.__int__()); far = np.array([np.interp(fx, np.arange(w), far[:, k]) for k in range(3)]).T; cerca_ = np.array([np.interp(fx, np.arange(w), cerca_[:, k]) for k in range(3)]).T
muro = (far*np.exp(-hz/300.)+(cerca_-far)*np.exp(-hz/26.)*np.exp(-hz/300.)+np.array([16., 11., 2.])*(1-np.exp(-hz/300.)))[::-1]
pega(c, muro, (1, 0, 0, 1, XT, YT_-ALT)); capa(4)
G = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); g = cairo.Context(G); g.set_operator(cairo.OPERATOR_ADD); g.set_line_join(cairo.LINE_JOIN_ROUND); nb = 0
for i in range(len(P0)):
    Q_ = TT[VV[:, i], i]
    if len(Q_) < 12: continue
    x_, y_, z_ = Q_[:, 0]/LX, Q_[:, 1]/LY, Q_[:, 2]; o_ = (x_ > 0) & (x_ < 1) & (y_ > 0) & (y_ < 1); n = len(Q_) if o_.all() else np.argmin(o_); x_, y_, z_ = x_[:n], y_[:n], z_[:n]
    if n < 12 or z_.max() < 24 or r2.random() > .42: continue
    A_ = z_ >= 10; ia, ib = np.argmax(A_), n-1-np.argmax(A_[::-1]); pie = lambda k: B171[min(int(y_[k]*hh), hh-1), min(int(x_[k]*ww), ww-1)]; br = pie(ia) if not (o_.all() and z_[-1] < 10) else (pie(ia)+pie(ib))/2; amp = np.clip(br/150, .15, 1.3)**1.3*r2.exponential(1.)
    X, Y = pagina(x_[ia:ib+1], y_[ia:ib+1], z_[ia:ib+1]); zz = z_[ia:ib+1]
    if len(X) < 4: continue
    for k in range(0, len(X)-1, 3): e_ = min(k+4, len(X)); a_ = amp*.105*np.exp(-(zz[k]-10)/80)*np.clip((zz[k]-10)/14+.25, 0, 1); g.set_source_rgb(a_, a_*.72, a_*.20); g.set_line_width(3.2); g.move_to(X[k], Y[k]); [g.line_to(X[m_], Y[m_]) for m_ in range(k+1, e_)]; g.stroke()
    nb += 1
print('arcos con emisión', nb)
from scipy.ndimage import gaussian_filter
gl = np.frombuffer(bytes(G.get_data()), np.uint8).reshape(H, W, 4)[..., :3].astype(float); gl = gl*.85+gaussian_filter(gl, (9, 9, 0))*.45; lu = gl[..., 2:]; gl = gl*(200*(1-np.exp(-lu/200))/np.maximum(lu, 1e-3));  M_ = np.zeros((H, W), bool); Yy, Xx = np.mgrid[:H, :W]; M_ |= (Xx >= XT) & (Xx < XT+AN) & (Yy >= YT_-ALT) & (Yy < YT_+1); f_ = (YC[4]-Yy)/DY; M_ |= (f_ >= 0) & (f_ <= 1) & (Xx >= X0+DX*f_) & (Xx < X0+DX*f_+AN)
S.flush(); m_ = np.frombuffer(S.get_data(), np.uint8).reshape(H, W, 4); m_[..., :3] = np.clip(255-(255-m_[..., :3].astype(float))*(1-gl*M_[..., None]/255), 0, 255); S.mark_dirty(); tramos(10, 200)
def texto(t, x, y, tam, col=(0, 0, 0), al='l', neg=False, giro=0, borde=False, exp=None):
    c.select_font_face('TeX Gyre Pagella', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD if neg else cairo.FONT_WEIGHT_NORMAL); c.set_font_size(tam); an = c.text_extents(t)[4]
    c.save(); c.translate(x, y); c.rotate(giro); c.translate({'l': 0, 'c': -an/2, 'r': -an}[al], 0); c.move_to(0, 0); c.text_path(t)
    if borde: c.set_source_rgba(0, 0, 0, .9); c.set_line_width(9); c.stroke_preserve()
    c.set_source_rgb(*col); c.fill()
    if exp: c.set_font_size(tam*.68); c.move_to(an+2, -tam*.36); c.show_text(exp)
    c.restore(); return an
for i, t in enumerate(('Fotosfera, luz visible', 'Campo magnético en la fotosfera', 'Cromosfera baja (1700 Å)', 'Cromosfera alta y región de transición (304 Å)', 'Corona (171 Å)')): texto(t, X0+AN-28, YC[i]-24, 48, (1, 1, 1), 'r', True, borde=True)
def flecha(x0, y0, x1, y1): c.set_source_rgb(0, 0, 0); c.set_line_width(4); c.move_to(x0, y0); c.line_to(x1, y1); c.stroke(); g = np.arctan2(y1-y0, x1-x0); c.move_to(x1+22*np.cos(g), y1+22*np.sin(g)); [c.line_to(x1+16*np.cos(g+s), y1+16*np.sin(g+s)) for s in (2.2, -2.2)]; c.close_path(); c.fill()
flecha(X0-70, YC[0], X0-70, 300); c.set_line_width(4)
for y, t in ((YC[1], '0'), (YC[2], '500 km'), (YC[3], '3000 km'), (YC[4], '10 000 km')): c.move_to(X0-84, y); c.line_to(X0-56, y); c.stroke(); texto(t, X0-100, y+14, 42, al='r')
texto('altura (escala esquemática)', 62, 1250, 44, al='c', giro=-np.pi/2)
flecha(X0, YC[0]+38, X0+AN-22, YC[0]+38); texto('218 000 km', X0+AN/2, YC[0]+98, 46, al='c'); g = np.arctan2(-DY, DX); flecha(X0+AN+40, YC[0]+6, X0+AN+DX+22, YC[0]-DY+20); texto('124 000 km', X0+AN+DX/2+70, YC[0]-DY/2+58, 46, al='c', giro=g)
c.set_line_width(3)
for y, t, e in ((YC[1]-190, 'T ≈ 6000 K', None), (YC[2]-190, 'T ≈ 4400–6000 K', None), (YC[3]-190, 'T ≈ 5 × 10', '4'), (YC[4]-190, 'T ≈ 10', '6')):
    c.set_source_rgb(0, 0, 0); c.move_to(X0+AN+DX+20, y+18); c.line_to(W-20, y+18); c.stroke(); an = texto(t, X0+AN+DX+34, y, 46, exp=e)
    if e: texto(' K', X0+AN+DX+34+an+26, y, 46)
b = np.frombuffer(bytes(S.get_data()), np.uint8).reshape(H, W, 4)[..., 2::-1]; Image.fromarray(b).save(os.path.join(F, '..', 'capas_atmosfera.jpg'), quality=92, dpi=(400, 400)); Image.fromarray(b).resize((1040, 912)).save('/tmp/capas.png')
