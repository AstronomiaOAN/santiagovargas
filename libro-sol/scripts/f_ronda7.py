"""Paneles que complementan fotografías: espejo deformable, red de difracción y cinta de una fulguración."""
from estilo import *
from f_atmosfera import pantalla
FIGS.clear()
from PIL import Image
from matplotlib.collections import LineCollection
IMG = os.path.join(AQUI, '..', 'images'); foto = lambda f: np.asarray(Image.open(os.path.join(IMG, f)).convert('RGB'))
def rot(a, l, t, col='w'): a.text(.03, .955, f'({l}) {t}', transform=a.transAxes, color=col, fontsize=8, va='top', bbox=dict(fc='k', ec='none', alpha=.55, pad=1.6) if col == 'w' else None)
@figura
def espejo_ao():                              # D/r0 = 12 a 500 nm; malla de 13 x 13 actuadores con funciones de influencia gaussianas
    N = 256; L = 2.; rng = np.random.default_rng(11); p = pantalla(N, 12, rng, L); y, x = np.mgrid[:N, :N]*L/N; x -= .51; y -= .51; u = np.hypot(x, y) <= .5
    M = np.c_[np.ones(u.sum()), x[u], y[u]]; f = p[u]-M@np.linalg.lstsq(M, p[u], rcond=None)[0]          # sin inclinación, que corrige otro espejo
    d = 1/12; g = np.arange(-7, 8)*d; s = d/np.sqrt(-np.log(.15)); F = np.array([np.exp(-((x[u]-a)**2+(y[u]-b)**2)/s**2) for a in g for b in g if np.hypot(a, b) < .62]).T
    m = F@np.linalg.lstsq(F, f, rcond=1e-3)[0]; k = .5/(2*np.pi)*1000; w, e_, r = f*k, m*k/2, (f-m)*k; print('rms nm', w.std(), r.std(), 'Strehl', np.exp(-(f-m).var()), 'ley de ajuste', .28*(12/12)**(5/3), (f-m).var(), 'actuadores', F.shape[1])
    fig = plt.figure(figsize=(W, 3.9)); a = fig.add_axes([.0, .47, .47, .50]); a.imshow(foto('fotos/espejo_vlt.jpg')[8:868], aspect='auto'); a.axis('off'); a.text(.025, .95, '(a)', transform=a.transAxes, color='w', fontsize=9, va='top', bbox=dict(fc='k', ec='none', alpha=.55, pad=1.6))
    vm = 700; sub = [slice(0, 132)]*2
    for i, (q, t) in enumerate(((w, 'Frente de onda'), (-e_, 'Forma del espejo'), (r, 'Residuo'))):
        c_ = np.full((N, N), np.nan); c_[u] = q; b = fig.add_axes([.485+.150*i, .60, .145, .245]); im = b.imshow(c_[:132, :132], cmap='RdBu_r', vmin=-vm, vmax=vm, origin='lower'); b.axis('off'); b.set_title(f'({"bcd"[i]}) {t}', fontsize=7.6, pad=3, loc='center')
    cb = fig.colorbar(im, cax=fig.add_axes([.54, .55, .34, .022]), orientation='horizontal'); cb.set_label('nm', labelpad=0, fontsize=8); cb.ax.tick_params(labelsize=7.5)
    j = np.argmin(abs(y[:, 0])); z = u[j]; xx = x[j][z]; G = lambda q: (lambda c_: (c_.__setitem__(u, q), c_[j][z])[1])(np.full((N, N), np.nan))
    b = fig.add_axes([.085, .10, .88, .29]); b.plot(xx, G(w), color=TINTA, label='frente de onda'); b.plot(xx, G(-e_), color=AZUL, label='superficie del espejo'); b.plot(xx, G(r), color=OXIDO, lw=1, label='residuo'); b.vlines(np.arange(-6, 7)*d, -1000, -900, color=GRIS, lw=1.6); b.axhline(0, color=GRISC, lw=.6)
    b.set(xlim=(-.52, .52), ylim=(-1000, 1250), xlabel='Posición en la pupila (unidades de $D$)', ylabel='nm'); b.legend(ncols=3, loc='upper center', fontsize=8); b.text(.012, .93, '(e)', transform=b.transAxes, va='top', fontsize=9); guarda(fig, 'espejo_ao')
@figura
def red_ordenes():                            # red de 600 surcos/mm, incidencia de 30 grados
    fig = plt.figure(figsize=(W, 4.0)); a = fig.add_axes([0, .46, .44, .53]); a.imshow(foto('fotos/red_difraccion.jpg'), aspect='auto'); a.axis('off'); a.text(.03, .95, '(a)', transform=a.transAxes, color='w', fontsize=9, va='top')
    b = fig.add_axes([.46, .46, .54, .53]); b.set_aspect('equal'); b.axis('off'); al = np.radians(30); d = 1e6/600; cm = matplotlib.colormaps['turbo']
    b.set(xlim=(-1.2, 1.4), ylim=(-.12, 1.30)); xs = np.linspace(-.42, .42, 200); b.fill_between(xs, -.10, .035*((xs/.042) % 1), color='#8a8a8a', lw=0)
    R = 1.0; b.annotate('', (0, .03), (-np.sin(al)*1.12, np.cos(al)*1.12), arrowprops=dict(arrowstyle='-|>', color=TINTA, lw=1.6)); b.plot([0, 0], [0, 1.2], color=GRIS, lw=.7, ls=(0, (5, 4))); b.text(-.60, 1.03, 'luz incidente', fontsize=8, ha='right')
    # alfa y beta se miden desde la normal; al cruzarla cambia el signo
    for m in (0, 1, -1):
        for lam in (np.linspace(400, 700, 90) if m else [0]):
            sb = m*lam/d-np.sin(al)
            if abs(sb) > .97: continue
            be = np.arcsin(sb); col = cm(np.clip((lam-380)/(720-380), .06, .96)) if m else TINTA; b.plot([0, -np.sin(be)*R], [.03, np.cos(be)*R+.03], color=col, lw=1.5 if not m else 1.1, alpha=1 if not m else .55, solid_capstyle='butt')
        be0 = np.arcsin(np.clip(m*550/d-np.sin(al), -.97, .97)); b.text(-np.sin(be0)*(1.1 if m >= 0 else 1.17), np.cos(be0)*(1.1 if m >= 0 else 1.17)+.03, f'$m={m}$', fontsize=8.5, ha='center', va='center')
    b.add_patch(Arc((0, .03), .5, .5, theta1=90, theta2=120, color=TINTA, lw=.8)); b.text(-.095, .33, r'$\alpha$', fontsize=9); b.text(.03, 1.22, 'normal', fontsize=8, color=GRIS); b.text(-1.2, 1.2, '(b)', fontsize=9)
    e = fig.add_axes([.085, .10, .88, .27]); l = np.linspace(6300.3, 6303.7, 3000); l1, l2 = 6301.5, 6302.5
    for n_, col in ((4000, GRIS), (12000, AZUL), (60000, OXIDO)): f = np.sinc(n_*(l-l1)/l1)**2+np.sinc(n_*(l-l2)/l2)**2; e.plot(l, f, color=col, label=f'$mN={n_//1000}\\,000$', lw=1.3)
    e.set(xlim=(6300.3, 6303.7), ylim=(0, 1.75), xlabel='Longitud de onda (Å)', ylabel='Intensidad'); e.legend(ncols=3, loc='upper center', fontsize=8); e.text(.012, .93, '(c)', transform=e.transAxes, va='top', fontsize=9); e.xaxis.get_major_formatter().set_useOffset(False); guarda(fig, 'red_ordenes')
@figura
def cinta_paneles():
    fig, ax = plt.subplots(1, 3, figsize=(W, 2.2)); fig.subplots_adjust(0, 0, 1, 1, wspace=.02)
    for a, f, l, t in zip(ax, ('publicadas/rast_cinta.jpg', 'fotos/cinta_1600.jpg', 'fotos/cinta_171.jpg'), 'abc', (r'H$\alpha$ $+1$ Å', '1600 Å, 18:05 UT', '171 Å, 19:15 UT')):
        im = foto(f).copy(); im[20:60, 410:850] = im[62:102, 410:850] if l == 'a' else im[20:60, 410:850]; n = min(im.shape[:2]); a.imshow(im[:n, :n], interpolation='lanczos'); a.set(xticks=[], yticks=[]); rot(a, l, t); [s.set_visible(False) for s in a.spines.values()]
        if l != 'a': b = 50/(.45*.737); a.plot([570-b, 570], [565, 565], color='w', lw=2.2, solid_capstyle='butt'); a.text(570-b/2, 550, '50 Mm', color='w', ha='center', fontsize=8)
    guarda(fig, 'cinta_paneles')
if __name__ == '__main__': main()
