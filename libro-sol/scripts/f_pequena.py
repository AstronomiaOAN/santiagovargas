"""Figuras de alta resolución y de magnetismo a pequeña escala."""
from estilo import *
from PIL import Image
from scipy.ndimage import map_coordinates, gaussian_filter, zoom
from scipy.special import j1
I_ = os.path.join(AQUI, '..', 'images'); FT = os.path.join(I_, 'fotos'); PO = os.path.join(I_, 'publicadas', 'originales'); PU = os.path.join(I_, 'publicadas')
def abre(*p): return np.asarray(Image.open(os.path.join(*p)).convert('RGB'))
def limpio(ax): ax.set_xticks([]); ax.set_yticks([])
def rotulo(ax, t, x=.03, y=.03, ha='left', va='bottom', fs=8): ax.text(x, y, t, transform=ax.transAxes, ha=ha, va=va, fontsize=fs, color='w', bbox=dict(fc=(0, 0, 0, .72), ec='none', pad=2.2), zorder=9)
def barra(ax, L, t, x=.06, y=.09, col='w'):
    x0, x1 = ax.get_xlim(); y0, y1 = ax.get_ylim(); X, Y = x0+x*(x1-x0), y0+y*(y1-y0); ax.plot([X, X+L], [Y, Y], color=col, lw=2.4, solid_capstyle='butt'); ax.text(X+L/2, Y+.02*(y1-y0), t, color=col, ha='center', va='bottom', fontsize=8, bbox=dict(fc=(0, 0, 0, .55), ec='none', pad=1.2))
GR = LinearSegmentedColormap.from_list('gr', ['#000000', '#6b3a00', '#c98a1a', '#f6e3a8', '#ffffff'])

@figura
def escalas_pequenas():
    fig, ax = plt.subplots(figsize=(W, 4.3)); ax.set(xscale='log', yscale='log', xlim=(15, 9e4), ylim=(.5, 6e6), xlabel='Tamaño característico (km)', ylabel='Duración característica')
    B = [('Gránulos', 700, 1500, 300, 720, GRIS), ('Supergránulos', 2.4e4, 3.8e4, 8.6e4, 1.75e5, GRIS), ('Mesogránulos', 5e3, 1e4, 7e3, 2.2e4, GRISC), ('Puntos brillantes\nmagnéticos', 70, 300, 100, 600, OXIDO), ('Poros', 1e3, 6e3, 1.2e4, 1.5e5, AZUL),
         ('Remolinos de Hα', 1000, 5000, 90, 2020, VERDE), ('Remolinos fotosféricos\n(telescopios de 1 m)', 360, 720, 200, 900, ORO), ('Remolinos subgranulares\n(DKIST)', 34, 56, 1.35, 4.05, ORO), ('Manchas', 1.2e4, 5.5e4, 4e5, 4.5e6, AZUL), ('Espículas', 200, 500, 25, 420, VIOLETA)]
    P = {'Gránulos': (1550, 330, 'left'), 'Supergránulos': (2.3e4, 1.2e5, 'right'), 'Mesogránulos': (1.05e4, 1.15e4, 'left'), 'Poros': (950, 4.5e4, 'right'), 'Manchas': (1.12e4, 1.5e6, 'right'), 'Remolinos de Hα': (5200, 130, 'left'), 'Espículas': (290, 14, 'center')}
    for n, a, b, t0, t1, q in B:
        ax.add_patch(Rectangle((a, t0), b-a, t1-t0, fc=q, ec=q, alpha=.30, lw=0)); ax.add_patch(Rectangle((a, t0), b-a, t1-t0, fc='none', ec=q, lw=1.1))
        x, y, ha = P.get(n, (0, 0, ''))
        if n.startswith('Puntos'): x, y, ha = 64, 240, 'right'
        if n.startswith('Remolinos f'): x, y, ha = 340, 1.9e3, 'right'
        if n.startswith('Remolinos s'): x, y, ha = 62, 2.3, 'left'
        ax.text(x, y, n, ha=ha, va='center', fontsize=8, color='k', linespacing=1.1, bbox=dict(fc='w', ec='none', pad=.6), zorder=6)
    for D, l, n in ((.5, .430, 'Hinode, 0.5 m'), (1., .430, 'SST, 1 m'), (4., .430, 'DKIST, 4 m')): r = 1.22*l*1e-6/D*206265*725; ax.axvline(r, color='k', ls=':', lw=.9); ax.text(r*.985, 4.6e6, n, rotation=90, ha='right', va='top', fontsize=7.5)
    ax.set_yticks([1, 60, 3600, 86400, 86400*30], ['1 s', '1 min', '1 h', '1 día', '1 mes']); ax.yaxis.set_minor_locator(matplotlib.ticker.NullLocator()); ax.set_xticks([30, 100, 300, 1e3, 3e3, 1e4, 3e4], ['30', '100', '300', '1000', '3000', '10 000', '30 000']); guarda(fig, 'escalas_pequenas')

@figura
def granulacion_dkist():
    A, Bz = abre(FT, 'dkist_granulacion.jpg'), abre(FT, 'dkist_gran_zoom.jpg'); L = 36.5; fig = plt.figure(figsize=(W, 4.75))
    a = fig.add_axes([0, .02, .60, .60*W/4.75]); a.imshow(A, extent=(0, L, 0, L)); a.set(xlim=(0, L), ylim=(0, L)); limpio(a); s = L/990; x0, x1, y0, y1 = 555*s, 725*s, (990-660)*s, (990-490)*s; a.add_patch(Rectangle((x0, y0), x1-x0, y1-y0, fc='none', ec='w', lw=1.5)); barra(a, 5, '5000 km'); letra(a, 'a', color='w', bbox=dict(fc=(0, 0, 0, .6), ec='none', pad=2))
    b = fig.add_axes([.62, .02+.60*W/4.75-.38*W/4.75, .38, .38*W/4.75]); q = 170*s; b.imshow(Bz, extent=(0, q, 0, q)); b.set(xlim=(0, q), ylim=(0, q)); limpio(b); barra(b, 1, '1000 km'); letra(b, 'b', color='w', bbox=dict(fc=(0, 0, 0, .6), ec='none', pad=2))
    g = A.astype(float).mean(-1); g = g[4:-4, 4:-4]; n = min(g.shape); g = g[:n, :n]; g = g/g.mean()-1; w = np.hanning(n); F = np.abs(np.fft.fftshift(np.fft.fft2((g-g.mean())*np.outer(w, w))))**2; Y, X = np.indices(F.shape); k = np.hypot(X-n//2, Y-n//2); kk = np.arange(1, n//2); P = np.bincount(k.astype(int).ravel(), F.ravel())[1:n//2]/np.bincount(k.astype(int).ravel())[1:n//2]; Ln = L*n/1096; lam = Ln/kk; PK = P*kk**2; PK = np.exp(np.convolve(np.log(np.pad(PK, 3, mode='edge')), np.ones(7)/7, 'valid')); print('pico', lam[PK[5:].argmax()+5])
    e = fig.add_axes([.695, .105, .30, .175]); m = (lam > .12) & (lam < 9); e.loglog(lam[m], PK[m]/PK[m].max(), color='k'); e.set(xlim=(9, .12), ylim=(1.5e-2, 1.6)); e.set_xticks([5, 2, 1, .5, .2], ['5', '2', '1', '0.5', '0.2']); e.xaxis.set_minor_formatter(matplotlib.ticker.NullFormatter()); e.set_xlabel('Escala (Mm)', labelpad=1); e.set_ylabel('$k^2P(k)$', labelpad=1); letra(e, 'c', x=.86); guarda(fig, 'granulacion_dkist')

@figura
def foso():
    R = np.load(os.path.join(DATOS, 'foso_serie.npy')).astype(float); V = np.load(os.path.join(DATOS, 'foso_lct.npy')); K = .5*.725; e = 220*K; Q = abre(FT, 'ar12470_cont.png'); ex = (-e, e, -e, e); fig, A = plt.subplots(2, 2, figsize=(W, 6.55)); f = 43
    a, b, c_, d = A.ravel(); a.imshow(np.roll(Q, (4, 5), (0, 1)), extent=ex)
    b.imshow(R[11], extent=ex, cmap='gray', vmin=-110, vmax=110); c_.imshow(R[11], extent=ex, cmap='gray', vmin=-330, vmax=330)
    for q in (a, b, c_): q.set(xlim=(-f, f), ylim=(-f, f), xlabel='Mm'); q.set_aspect('equal'); q.set_xticks([-40, -20, 0, 20, 40]); q.set_yticks([-40, -20, 0, 20, 40]); [q.add_patch(Circle((0, 0), r, fc='none', ec=k, ls=s, lw=1.2)) for r, k, s in ((22, OXIDO, '-'), (37, OXIDO, '--'))]
    a.set_ylabel('Mm'); c_.set_ylabel('Mm'); y, x = (220-V[:, 0])*K, (V[:, 1]-220)*K; v = .5*725/1800; vx, vy = V[:, 3]*v, -V[:, 2]*v; m = (V[:, 4] > .5) & (np.hypot(x, y) < 44); Z = c_.quiver(x[m], y[m], vx[m], vy[m], color='#0000d0', angles='xy', scale_units='xy', scale=.045, width=.006); c_.quiverkey(Z, .80, .06, .5, '0.5 km/s', labelpos='N', labelsep=.03, color='#0000d0', fontproperties=dict(size=8))
    rr = np.arange(56, 125.); T = []
    for t in range(23):
        s = 0
        for q in np.linspace(33, 47, 15): p = np.radians(q); s = s+map_coordinates(R[t], [220-rr*np.sin(p), 220+rr*np.cos(p)], order=1)/15
        T.append(s)
    d.imshow(np.array(T), extent=(rr[0]*K, rr[-1]*K, 0, 11.5), origin='lower', aspect='auto', cmap='gray', vmin=-70, vmax=70); d.axvline(22, color=OXIDO, lw=1.2); d.axvline(37, color=OXIDO, ls='--', lw=1.2); d.set(xlabel='Distancia al centro de la mancha (Mm)', ylabel='Tiempo (h)'); d.plot([24, 24+.4*3.6*6], [1.2, 7.2], color=AZUL, lw=1.6); d.text(33.2, 6.2, '0.4 km/s', color=AZUL, fontsize=8, bbox=dict(fc='w', ec='none', pad=1.2, alpha=.85))
    for q, l in zip((a, b, c_, d), 'abcd'): letra(q, l, bbox=dict(fc='w', ec='none', pad=1.5, alpha=.85))
    fig.tight_layout(pad=.5); guarda(fig, 'foso')

@figura
def fuerza_giro():
    x = np.linspace(-3, 3, 241); X, Y = np.meshgrid(x, x); r2 = X**2+Y**2+1e-9; u0 = (1-np.exp(-r2))/r2; U1, V1 = -Y*u0*1.0, X*u0*1.0; U2, V2 = np.tanh(Y/.8), 0*X; U3, V3 = U1-.18*X*np.exp(-r2/8)*1.6, V1-.18*Y*np.exp(-r2/8)*1.6
    fig, A = plt.subplots(2, 3, figsize=(W, 4.45))
    for j, (U, Vv, t) in enumerate(((U1, V1, 'Remolino'), (U2, V2, 'Cizalla pura'), (U3+.45*Y*0+.0, V3, 'Remolino con convergencia'))):
        d = x[1]-x[0]; Uy, Ux = np.gradient(U, d); Vy, Vx = np.gradient(Vv, d); om = Vx-Uy; D = (Ux+Vy)**2-4*(Ux*Vy-Uy*Vx); lc = .5*np.sqrt(np.clip(-D, 0, None)); M = 2.
        for i, (q, cm) in enumerate(((np.abs(om), 'Greys'), (lc, 'Blues'))):
            a = A[i, j]; a.imshow(q, extent=(-3, 3, -3, 3), origin='lower', cmap=cm, vmin=0, vmax=(2.2 if i == 0 else 1.1)); s = slice(10, 241, 22); a.quiver(X[s, s], Y[s, s], U[s, s], Vv[s, s], color='k', width=.007, scale=11); limpio(a); a.set_aspect('equal'); letra(a, 'abcdef'[i*3+j], bbox=dict(fc='w', ec='none', pad=1.2, alpha=.8))
            if i == 0: a.set_title(t, loc='center', fontsize=9)
            if j == 0: a.set_ylabel(('$|\\omega_z|$', '$\\lambda_{\\rm ci}$')[i], fontsize=11)
    fig.tight_layout(pad=.4, h_pad=.4, w_pad=.4); guarda(fig, 'fuerza_giro')

@figura
def emergencia():
    fig, ax = lienzo(W, 4.1, (0, 20)); H = 20*4.1/W
    def cuadro(x, y, t, l):
        ax.add_patch(Rectangle((x, y), 9.4, 2.6, fc='#f0d9a6', ec='none')); ax.add_patch(Rectangle((x, y+2.6), 9.4, 2.35, fc='#eef3fb', ec='none')); ax.plot([x, x+9.4], [y+2.6]*2, color='k', lw=.9); ax.text(x+.2, y+5.12, f'({l}) ', fontweight='bold', fontsize=9.5, va='bottom'); ax.text(x+1.0, y+5.12, t, fontsize=9, va='bottom')
    def arco(x, y, a, h, col=AZUL, lw=1.5, z=5, ls='-'): u = np.linspace(-1, 1, 80); ax.plot(x+a*u, y+h*(1-u**2), color=col, lw=lw, zorder=z, ls=ls)
    def signo(x, y, s): ax.add_patch(Ellipse((x, y), .62, .34, fc='w' if s > 0 else 'k', ec='k', lw=.8, zorder=7)); ax.text(x, y-.01, '+' if s > 0 else '−', ha='center', va='center', fontsize=8, color='k' if s > 0 else 'w', zorder=8)
    y2, y1 = 6.75, .25
    cuadro(.2, y2, 'Emergencia de un arco en Ω', 'a')
    for x, h, a in ((2.0, 1.5, .75), (4.7, 3.0, 1.15), (7.6, 4.3, 1.55)): arco(x, y2+.25, a, h, lw=2.2); arco(x, y2+.05, a+.22, h+.3, lw=1.); 
    for x, a in ((4.7, 1.15), (7.6, 1.55)): r = a*(1-2.35/(3.0 if x < 5 else 4.3))**.5; signo(x-r, y2+2.6, 1); signo(x+r, y2+2.6, -1); flecha(ax, (x-r-.42, y2+3.0), (x-r-1.0, y2+3.0), ms=8); flecha(ax, (x+r+.42, y2+3.0), (x+r+1.0, y2+3.0), ms=8)
    [flecha(ax, (x, y2+.35), (x, y2+1.15), color=OXIDO, ms=8) for x in (2.0, 4.7, 7.6)]
    cuadro(10.4, y2, 'Lámina horizontal sobre un gránulo', 'b'); gx = 15.1; u = np.linspace(-3.6, 3.6, 120)
    for h in (0, .28, .56): ax.plot(gx+u, y2+2.05+h+.95*np.exp(-(u/2.0)**4), color=AZUL, lw=1.6, zorder=5)
    for x, dx in ((-2.6, -.8), (2.6, .8)): flecha(ax, (gx+x*.45, y2+1.2), (gx+x*.45+dx, y2+1.2), color=OXIDO, ms=8); flecha(ax, (gx+x*1.25, y2+1.8), (gx+x*1.25, y2+.7), color=OXIDO, ms=8)
    flecha(ax, (gx, y2+.3), (gx, y2+1.5), color=OXIDO, ms=9); ax.text(gx, y2+4.25, 'campo horizontal', ha='center', fontsize=8); signo(gx-3.15, y2+2.6, 1); signo(gx+3.15, y2+2.6, -1)
    cuadro(.2, y1, 'Cancelación por sumersión', 'c')
    for x, h, a in ((2.0, 4.4, 1.35), (5.0, 3.3, .85), (7.9, 1.7, .5)): arco(x, y1+.15, a, h, lw=2.2)
    for x, r in ((2.0, .91), (5.0, .43)): signo(x-r, y1+2.6, 1); signo(x+r, y1+2.6, -1); flecha(ax, (x-r-1.0, y1+3.0), (x-r-.42, y1+3.0), ms=8); flecha(ax, (x+r+1.0, y1+3.0), (x+r+.42, y1+3.0), ms=8)
    flecha(ax, (5.0, y1+2.9), (5.0, y1+2.0), color=OXIDO, ms=8); flecha(ax, (7.9, y1+1.6), (7.9, y1+.6), color=OXIDO, ms=8)
    cuadro(10.4, y1, 'Cancelación por reconexión', 'd'); x = 12.6
    for s in (-1, 1): ax.plot(x+s*np.array([.42, .5, .75, 1.3]), y1+np.array([.2, 2.6, 3.7, 4.8]), color=AZUL, lw=2., zorder=5); ax.plot(x+s*np.array([.42, .5, .75, 1.3])*1.9, y1+np.array([.2, 2.6, 3.7, 4.8]), color=AZUL, lw=1.1, zorder=5); flecha(ax, (x+s*1.75, y1+3.0), (x+s*1.2, y1+3.0), ms=8)
    signo(x-.7, y1+2.6, 1); signo(x+.7, y1+2.6, -1); x = 17.3; arco(x, y1+.15, .55, 2.35, lw=2.); u = np.linspace(-1, 1, 60); ax.plot(x+1.5*u, y1+3.15+1.6*u**2, color=AZUL, lw=2., zorder=5); ax.plot([x], [y1+2.85], marker='*', ms=12, color=OXIDO, mec='k', mew=.5, zorder=9); flecha(ax, (x, y1+3.25), (x, y1+4.3), color=OXIDO, ms=9); flecha(ax, (x, y1+2.3), (x, y1+1.2), color=OXIDO, ms=9); flecha(ax, (14.7, y1+3.6), (15.4, y1+3.6), ms=9)
    ax.set_ylim(0, H); guarda(fig, 'emergencia')

def airy(rho): x = np.pi*rho+1e-9; return (2*j1(x)/x)**2
@figura
def difraccion():
    fig, A = plt.subplots(1, 3, figsize=(W, 2.32)); a, b, d = A; a.imshow(abre(FT, 'difraccion_laser.jpg')); limpio(a); x = np.linspace(-4, 4, 400); X, Y = np.meshgrid(x, x); b.imshow(airy(np.hypot(X, Y))**.35, cmap='gray', extent=(-4, 4, -4, 4)); b.set_xticks([-4, -2, 0, 2, 4]); b.set_yticks([-4, -2, 0, 2, 4]); b.set_xlabel('$\\theta$ ($\\lambda/D$)')
    x = np.linspace(-3, 3, 600); s = 1.22/2; p, q = airy(abs(x-s)), airy(abs(x+s)); d.plot(x, p, color=AZUL, lw=.9, ls='--'); d.plot(x, q, color=OXIDO, lw=.9, ls='--'); d.plot(x, p+q, color='k'); d.set(xlim=(-3, 3), ylim=(0, 1.19), xlabel='$\\theta$ ($\\lambda/D$)'); d.set_yticks([0, .5, 1]); d.annotate('', (-s, 1.07), (s, 1.07), arrowprops=dict(arrowstyle='<->', lw=.8)); d.text(0, 1.085, '1.22', ha='center', fontsize=8); d.set_box_aspect(1)
    for q_, l, k in ((a, 'a', 'w'), (b, 'b', 'w'), (d, 'c', 'k')): letra(q_, l, color=k)
    fig.tight_layout(pad=.4); guarda(fig, 'difraccion')

@figura
def misma_escena():
    g = abre(PO, 'vargas_416.png').astype(float).mean(-1)[18:985, 25:1165]; g = g[330:330+520, 330:330+800]; km = 4.92e3/1150; n = np.array(g.shape); F0 = np.fft.fft2(np.pad(g, 200, mode='reflect')); fy, fx = np.meshgrid(np.fft.fftfreq(n[0]+400, km), np.fft.fftfreq(n[1]+400, km), indexing='ij'); f = np.hypot(fx, fy); fig, A = plt.subplots(2, 2, figsize=(W, 4.35))
    for ax, D, t, l in zip(A.ravel(), (4., 1.5, 1., .5), ('4 m (DKIST)', '1.5 m (GREGOR)', '1 m (SST)', '0.5 m (Hinode)'), 'abcd'):
        fc = D/(416e-9)/206265/725; z = np.clip(f/fc, 0, 1); T = 2/np.pi*(np.arccos(z)-z*np.sqrt(1-z**2)); im = g if D == 4 else np.fft.ifft2(F0*T).real[200:-200, 200:-200]
        ax.imshow(im, cmap='gray', vmin=25, vmax=235, extent=(0, n[1]*km/1e3, 0, n[0]*km/1e3)); limpio(ax); rotulo(ax, t, .97, .04, 'right'); letra(ax, l, color='w', bbox=dict(fc=(0, 0, 0, .6), ec='none', pad=2))
        if D == 4: barra(ax, .5, '500 km')
    fig.tight_layout(pad=.3, h_pad=.35, w_pad=.35); guarda(fig, 'misma_escena')

# ---------- figuras publicadas: solo se sustituyen los rótulos ----------
def publicada(n, w, B, T, col='k'):
    im = abre(PO, n); h_, w_ = im.shape[:2]; fig = plt.figure(figsize=(w, w*h_/w_)); a = fig.add_axes([0, 0, 1, 1]); a.imshow(im, extent=(0, w_, h_, 0), interpolation='none'); a.axis('off'); a.set(xlim=(0, w_), ylim=(h_, 0)); return fig, a
def tapa(a, x0, y0, x1, y1, c_='w'): a.add_patch(Rectangle((x0, y0), x1-x0, y1-y0, fc=c_, ec='none', zorder=4))
def pone(a, x, y, t, fs=8, c_='k', ha='center', giro=0, **k): a.text(x, y, t, fontsize=fs, color=c_, ha=ha, va='center', rotation=giro, zorder=6, **k)
@figura
def vortices_contexto():
    im, d = abre(PO, 'vargas_contexto.png'), abre(PO, 'vargas_416.png'); c1, c2, c3 = im[4:398, 7:595], im[406:799, 7:595], im[8:796, 614:1398]; v = d[18:990, 24:1168]
    r1, r3 = 588/394, c3.shape[1]/c3.shape[0]; h1 = (W-.07+.035*r1)/(r1/2+r3); w1, w3 = r1*(h1/2-.035), r3*h1; w4 = 3.95; h4 = w4*v.shape[0]/v.shape[1]; H = h1+.07+h4; fig = plt.figure(figsize=(W, H))
    def eje(x, y, w, h, q, l, z, **k): a = fig.add_axes([x/W, y/H, w/W, h/H]); a.imshow(q, aspect='auto', **k); limpio(a); a.text(z, 1-z*w/h, f'({l})', transform=a.transAxes, color='w', fontweight='bold', fontsize=9.5, ha='center', va='center', zorder=9); a.add_patch(Rectangle((0, 1-2*z*w/h), 2*z, 2*z*w/h, transform=a.transAxes, fc='k', ec='none', zorder=5)); return a
    a = eje(0, H-h1/2+.035, w1, h1/2-.035, c1, 'a', .075); a.add_patch(Rectangle((205, 340), 383, 54, fc='k', ec='none')); a.text(396, 367, 'Continuo (SDO/HMI)', color='w', ha='center', va='center', fontsize=8)
    a = eje(0, H-h1, w1, h1/2-.035, c2, 'b', .075); a.add_patch(Rectangle((140, 337), 448, 56, fc='k', ec='none')); a.text(364, 365, 'Magnetograma (SDO/HMI)', color='w', ha='center', va='center', fontsize=8)
    a = eje(W-w3, H-h1, w3, h1, c3, 'c', .05); a.add_patch(Rectangle((178, 710), 606, 78, fc='k', ec='none')); a.text(481, 750, 'Continuo rojo, 668 nm (DKIST)', color='w', ha='center', va='center', fontsize=8.5)
    a = eje((W-w4)/2, 0, w4, h4, v, 'd', .05, extent=(0, 4.92, 0, 4.13)); a.set(xlim=(0, 4.92), ylim=(0, 4.13)); a.add_patch(Rectangle((2.45, 0), 2.47, .38, fc='k', ec='none')); a.text(3.68, .19, 'Cámara rápida, 416 nm (DKIST)', color='w', ha='center', va='center', fontsize=8.5); barra(a, 1, '1000 km', x=.05, y=.05); guarda(fig, 'vortices_contexto')
@figura
def vortices_flujos():
    fig, a = publicada('vargas_flujos.png', 5.4, 0, 0); s = 8
    tapa(a, 120, 15, 790, 43); pone(a, 455, 29, 'Velocidad horizontal media durante 3.2 minutos', 8.5); tapa(a, 60, 1175, 900, 1218)
    pone(a, 240, 1196, '(b) giro antihorario', 8.5); pone(a, 664, 1196, '(c) giro horario', 8.5); a.text(80, 62, '(a)', color='w', fontweight='bold', fontsize=9.5, va='center', zorder=9, bbox=dict(fc=(0, 0, 0, .75), ec='none', pad=1.5)); guarda(fig, 'vortices_flujos')
@figura
def vortices_resumen():
    fig, a = publicada('vargas_resumen.png', W, 0, 0); k = dict(fs=7.6)
    tapa(a, 55, 18, 447, 56); pone(a, 250, 38, '(a) Intensidad y remolinos en un instante', **k); tapa(a, 448, 18, 815, 56); pone(a, 637, 38, '(b) Intensidad de giro $\\lambda_{\\rm ci}$', **k); tapa(a, 955, 38, 1352, 57); pone(a, 1150, 46, '(c) Posición de las 201 detecciones', **k)
    tapa(a, 58, 462, 345, 487); pone(a, 200, 474, '(d) Número acumulado', **k); tapa(a, 385, 462, 672, 487); pone(a, 526, 474, '(e) Tamaños', **k); tapa(a, 705, 462, 1000, 487); pone(a, 853, 474, '(f) Período de giro', **k); tapa(a, 1035, 462, 1352, 487); pone(a, 1200, 474, '(g) Duración de las trazas', **k)
    tapa(a, 160, 834, 260, 856); pone(a, 199, 846, 'Tiempo (s)', **k); tapa(a, 465, 834, 590, 856); pone(a, 526, 846, 'Diámetro (km)', **k); tapa(a, 800, 834, 905, 858); pone(a, 853, 846, '$\\tau_{\\rm ci}$ (s)', **k); tapa(a, 1140, 834, 1260, 858); pone(a, 1200, 846, 'Duración (s)', **k)
    tapa(a, 0, 580, 24, 720); pone(a, 13, 650, 'Remolinos', giro=90, **k); tapa(a, 1002, 590, 1024, 702); pone(a, 1014, 648, 'Trazas', giro=90, **k)
    tapa(a, 85, 512, 200, 534); pone(a, 90, 523, 'Total: 201', ha='left', **k); tapa(a, 407, 499, 443, 545); pone(a, 410, 510, 'antihorario', ha='left', fs=6.6); pone(a, 410, 535, 'horario', ha='left', fs=6.6)
    for x, t in ((522, 'mediana 39 km'), (803, 'mediana 37 s'), (1138, 'mediana 1.4 s')): tapa(a, x, 531, x+92, 550); pone(a, x+2, 541, t, ha='left', fs=6.8, bbox=dict(fc='w', ec='none', pad=.8))
    for x, y0 in ((78, 82), (78, 120)): pass
    a.add_patch(Rectangle((76, 80), 50, 64, fc='#3a3a3a', ec='none', zorder=4)); a.text(79, 93, 'antihorario', color='#28c8dc', fontsize=6.8, zorder=6, va='center', bbox=dict(fc='#3a3a3a', ec='none', pad=1)); a.text(79, 131, 'horario', color='#ff8a3d', fontsize=6.8, zorder=6, va='center', bbox=dict(fc='#3a3a3a', ec='none', pad=1))
    tapa(a, 895, 163, 956, 182); pone(a, 954, 172, 'umbral', ha='right', fs=5.8, c_='#c98a00'); guarda(fig, 'vortices_resumen')
@figura
def remolinos_halfa():
    A1, A2 = abre(PO, 'dakanalis_1.png'), abre(PO, 'dakanalis_2.png'); P = [A1[8:398, 101:543], A1[8:398, 580:1022], A2[8:398, 22:464], A2[8:398, 503:945]]; T = ['Hα − 1.2 Å, fotosfera', 'Hα − 0.2 Å', 'Hα, centro de la línea', 'Hα + 0.6 Å']; fig, A = plt.subplots(2, 2, figsize=(6.3, 5.6)); L = 51*.725
    for a, p, t, l in zip(A.ravel(), P, T, 'abcd'): a.imshow(p, extent=(0, L, 0, L*390/442)); a.set(xlim=(0, L), ylim=(0, L*390/442)); limpio(a); rotulo(a, t, .97, .03, 'right'); letra(a, l, color='w', bbox=dict(fc=(0, 0, 0, .7), ec='none', pad=2)); barra(a, 5, '5000 km', y=.05)
    fig.tight_layout(pad=.2, h_pad=.3, w_pad=.3); guarda(fig, 'remolinos_halfa')
@figura
def alma_capas():                             # fila superior: la altura h es común a los dos paneles
    A = abre(FT, 'alma.jpg'); g = .08; r = A.shape[0]/A.shape[1]; w = (W-g)/(1+r); h = w*r; q = (W-2*g)/3; H = h+g+q; fig = plt.figure(figsize=(W, H)); a = fig.add_axes([0, (q+g)/H, w/W, h/H]); a.imshow(A, aspect='auto'); limpio(a); letra(a, 'a', color='w', x=.02, y=.985)
    T = [('ar12470_cont.png', 'b', 'Fotosfera, luz visible (HMI)'), ('ar12470_1700.png', 'c', '1700 Å (AIA)'), ('ar12470_304.png', 'd', '304 Å (AIA)'), ('ar12470_171.png', 'e', '171 Å (AIA)')]; pos = [(w+g, q+g, h)]+[(k*(q+g), 0, q) for k in range(3)]
    for (n, l, t), (x, y, d) in zip(T, pos): a = fig.add_axes([x/W, y/H, d/W, d/H]); p = abre(FT, n)[70:370, 70:370]; a.imshow(p, extent=(0, 150*.725, 0, 150*.725), aspect='auto'); a.set(xlim=(0, 150*.725), ylim=(0, 150*.725)); limpio(a); rotulo(a, t, .03, .03, fs=7.2 if l != 'b' else 8); letra(a, l, color='w', bbox=dict(fc=(0, 0, 0, .7), ec='none', pad=2)); barra(a, 20, '20 000 km', x=.62, y=.88) if l == 'b' else None
    guarda(fig, 'alma_capas')
@figura
def tsi_discos():
    w = W*.8; x0 = .2; y0 = .2; q = (w-x0-.06)/3; fig = plt.figure(figsize=(w, 2*q+.03+y0)); H = 2*q+.03+y0
    for i, y in enumerate((2019, 2024)):
        fig.text(x0*.45/w, ((1-i)*(q+.03)+q/2)/H, str(y), rotation=90, ha='center', va='center', fontsize=9)
        for j, (n, t) in enumerate((('hmi', 'Visible'), ('aia1700', '1700 Å'), ('aia193', '193 Å'))):
            a = fig.add_axes([(x0+j*(q+.03))/w, (1-i)*(q+.03)/H, q/w, q/H]); a.imshow(abre(FT, f'{n}_{y}.jpg')); limpio(a)
            if i == 0: a.set_title(t, fontsize=9, loc='center', pad=3)
    guarda(fig, 'tsi_discos')
if __name__ == '__main__':
    for n in sys.argv[1:] or FIGS: print(n); FIGS[n]()
