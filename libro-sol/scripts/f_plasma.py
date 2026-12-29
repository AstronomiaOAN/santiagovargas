"""Caps. 2 y 11-15: magnetismo, viento solar, erupciones, partículas y tormentas."""
from estilo import *
from scipy.integrate import solve_ivp, cumulative_trapezoid
from scipy.optimize import brentq
from scipy.special import lambertw
from scipy.ndimage import gaussian_filter
@figura
def reconexion():
    fig = plt.figure(figsize=(W, 2.75)); a = fig.add_axes([0, .03, .56, .94]); x = np.linspace(-4, 4, 500); y = np.linspace(-2.6, 2.6, 330); X, Y = np.meshgrid(x, y); A = Y**2/2-X**2/2*.12*np.exp(-(X/5)**2)*1.0; d = .22*np.sqrt(1+(X/2.2)**2*0); Jz = np.exp(-(Y/.17)**2)*np.exp(-(X/2.0)**6); a.imshow(np.where(Jz > .04, Jz, np.nan), extent=(-4, 4, -2.6, 2.6), origin='lower', cmap=LinearSegmentedColormap.from_list('j', ['#fff4c0', '#ffd738', '#de5900']), alpha=.95, aspect='auto', vmin=0, vmax=1.1)
    lv = np.r_[-np.array([.75, .45, .22, .08, .015])[::1], [.0], np.array([.06, .22, .5, .95, 1.6, 2.4])]; a.contour(X, Y, A, np.sort(lv), colors=[AZUL], linewidths=1, linestyles='solid')
    for s in (1, -1): flecha(a, (0, s*2.5), (0, s*1.0), color=ORO, lw=2.4, ms=15); flecha(a, (s*2.4, 0), (s*3.9, 0), color=OXIDO, lw=2.8, ms=17)
    a.text(.15, 2.2, r'$v_{\rm in}=v_A\,S^{-1/2}$', fontsize=9, color='#900090', bbox=dict(fc='white', ec='none', pad=.8)); a.text(2.55, .36, r'$v_{\rm out}\simeq v_A$', fontsize=9, color=OXIDO, bbox=dict(fc='white', ec='none', pad=.8)); a.text(-3.9, 2.25, r'$\mathbf{B}$', color=AZUL, fontsize=11, bbox=dict(fc='white', ec='none', pad=.8)); a.annotate('', (-2.1, -.62), (2.1, -.62), arrowprops=dict(arrowstyle='<->', lw=.8)); a.text(.5, -.86, r'$2L$', ha='center', fontsize=9, bbox=dict(fc='white', ec='none', pad=.6)); a.annotate('', (1.35, -.24), (1.35, .24), arrowprops=dict(arrowstyle='<->', lw=.8)); a.text(1.45, .33, r'$2\delta$', ha='left', va='center', fontsize=9, bbox=dict(fc='white', ec='none', pad=.6))
    for yy, s in ((2.05, 1), (-2.05, -1)): a.annotate('', (-3.2*s, yy), (-2.5*s, yy), arrowprops=dict(arrowstyle='-|>', color=AZUL, lw=1.1))
    a.set(xlim=(-4, 4), ylim=(-2.6, 2.6)); a.axis('off'); a.text(-3.95, -2.5, '(a)', fontweight='bold', bbox=dict(fc='white', ec='none', pad=.8)); b = fig.add_axes([.665, .175, .325, .77]); S = np.geomspace(1e3, 1e15, 100); b.loglog(S, S**-.5, color=AZUL, label='Sweet–Parker'); b.loglog(S, np.pi/8/np.log(S), color=OXIDO, label='Petschek (máx.)'); b.loglog(S[S > 1e4], 0*S[S > 1e4]+.01, color=VERDE, ls='--', label='plasmoides'); b.axvspan(1e12, 1e14, color=ORO, alpha=.15, lw=0); b.text(1.1e13, 3e-8*1.6, 'corona', ha='center', fontsize=8); b.set(xlabel=r'Número de Lundquist $S$', ylabel=r'$v_{\rm in}/v_A$', ylim=(2e-8, 1), xlim=(1e3, 1e15)); b.legend(fontsize=7, loc='lower left', bbox_to_anchor=(-.01, .12)); b.set_xticks([1e3, 1e7, 1e11, 1e15]); letra(b, 'b', x=.86); guarda(fig, 'reconexion')
@figura
def historia():
    E_ = [(1610, 'Manchas con telescopio', 1), (1814, 'Fraunhofer: líneas oscuras', -1), (1844, 'Schwabe: ciclo de manchas', 1), (1859, 'Fulguración de Carrington\nKirchhoff y Bunsen', -1), (1908, 'Hale: campo magnético\nen las manchas', 1), (1939, 'Bethe: fusión nuclear', -1), (1942, 'Alfvén: ondas MHD', 1), (1958, 'Parker: viento solar', -1), (1962, 'Oscilaciones de 5 min\nMariner 2 mide el viento', 1), (1968, 'Homestake: déficit\nde neutrinos', -1), (1995, 'SOHO', 1), (2002, 'SNO: cambio de sabor', -1), (2010, 'SDO', 1), (2018, 'Parker Solar Probe', -1), (2020, 'Solar Orbiter, DKIST\nBorexino: neutrinos CNO', 1)]
    P = [0, 1, 2, 2.75, 3.9, 4.8, 5.45, 6.3, 6.95, 7.75, 8.7, 9.25, 9.95, 10.65, 11.4]; fig, ax = lienzo(W, 3.1, (-.6, 12)); ax.set_ylim(-3.05, 3.05); pass
    for x0, x1, t, q in ((-.5, .5, 'Telescopio', '#cfd6fc'), (.5, 3.3, 'Espectroscopía y ciclo', '#fff0b4'), (3.3, 6.6, 'Magnetismo, núcleo y plasma', '#fff0b6'), (6.6, 9.6, 'Interior y espacio', '#c4f5c8'), (9.6, 11.95, 'Multimensajero', '#c9f1f9')): ax.add_patch(Rectangle((x0, -.16), x1-x0, .32, fc=q, ec='white', lw=1.2)); ax.text((x0+x1)/2, 0, t, ha='center', va='center', fontsize=7.2)
    for k, (x, (a, t, s)) in enumerate(zip(P, E_)): h_ = 1.0 if (k//2) % 2 else 1.95; ax.plot([x, x], [s*.16, s*h_], color=GRIS, lw=.7); ax.plot(x, s*.16, 'o', ms=3.5, color=OXIDO); ax.text(x, s*(h_+.08), f'{a}', ha='center', va='bottom' if s > 0 else 'top', fontsize=8, fontweight='bold', color=OXIDO) if s < 0 else None; n = t.count('\n')+1; 
    for k, (x, (a, t, s)) in enumerate(zip(P, E_)):
        h_ = 1.0 if (k//2) % 2 else 1.95; n = t.count('\n')+1
        if s > 0: ax.text(x, h_+.06, t, ha='center', va='bottom', fontsize=6.7, linespacing=1.1); ax.text(x, h_+.08+.27*n, f'{a}', ha='center', va='bottom', fontsize=8, fontweight='bold', color=OXIDO)
        else: ax.text(x, -h_-.38, t, ha='center', va='top', fontsize=6.7, linespacing=1.1)
    guarda(fig, 'historia')
@figura
def mancha():
    fig = plt.figure(figsize=(W, 3.0)); a = fig.add_axes([0, 0, .57, 1]); a.set(xlim=(-3.4, 3.4), ylim=(-3.1, 2.85)); a.axis('off'); x = np.linspace(-3.4, 3.4, 500); w = lambda x: -.42/(1+(np.abs(x)/.95)**6)-.13/(1+(np.abs(x)/1.75)**10); a.fill_between(x, w(x), -3.1, color='#ffdf70', lw=0, alpha=.75); g = np.linspace(0, 1, 200)[:, None]; im = a.imshow(np.repeat(g, 2, 1), extent=(-3.4, 3.4, -3.1, 0), cmap=LinearSegmentedColormap.from_list('z', ['#ffe785', '#ff7011']), origin='lower', aspect='auto', zorder=1); cl = Polygon(np.r_[np.c_[x, w(x)], [[3.4, -3.1], [-3.4, -3.1]]], transform=a.transData); im.set_clip_path(cl)
    um = Polygon([(-.95, -.5), (.95, -.5), (.62, -3.1), (-.62, -3.1)], fc='#700000', alpha=.8, zorder=2); a.add_patch(um); a.plot(x, w(x), color=TINTA, lw=1.3, zorder=4); a.text(-3.3, .1, r'$\tau_{500}=1$', fontsize=8)
    s = np.linspace(0, 1, 100)
    for k in np.linspace(-1, 1, 11): z = -3.1+5.8*s; R = .6*(1+.55*np.exp((z+.55)/1.05)+.0*z); X_ = k*np.where(z < -.5, .62+(z+3.1)*.127, .95+1.15*np.log1p(np.exp((z+.45)*1.5))-1.15*np.log(2)*0-.42); a.plot(X_, z, color=AZUL, lw=.9, zorder=3)
    for sg in (1, -1):
        for y0 in (-1.35, -2.3): 
            th = np.linspace(0, 2*np.pi*.82, 60); X2 = sg*(2.35+.48*np.cos(th)); a.plot(X2, y0+.34*np.sin(th), color=OXIDO, lw=1); flecha(a, (X2[-2], y0+.34*np.sin(th[-2])), (X2[-1]+.001, y0+.34*np.sin(th[-1])), color=OXIDO, lw=1, ms=8)
        flecha(a, (sg*1.15, -.12), (sg*2.0, .1), color=OXIDO, lw=1.6, ms=10)
    a.text(0, 2.55, r'$\mathbf{B}$', color=AZUL, ha='center', fontsize=11, bbox=dict(fc='white', ec='none', pad=1), zorder=8); a.annotate('umbra', (0, -.62), (-2.35, 1.1), fontsize=8.5, ha='center', bbox=dict(fc='white', ec='none', pad=.8), arrowprops=dict(arrowstyle='-', lw=.6), zorder=9); a.annotate('penumbra y\nflujo Evershed', (1.55, .05), (2.6, .95), fontsize=8.5, ha='center', bbox=dict(fc='white', ec='none', pad=.8), arrowprops=dict(arrowstyle='-', lw=.6)); a.text(2.35, -2.93, 'convección', ha='center', fontsize=8, color=OXIDO, zorder=9); a.text(0, -1.9, 'convección\ninhibida', color='white', ha='center', fontsize=7.5, zorder=9); a.text(-3.35, 2.5, '(a)', fontweight='bold')
    b = fig.add_axes([.665, .16, .325, .8]); r = np.linspace(0, 1.4, 200); f = np.clip(1-r**2, 0, None); Bz = 2900/(1+(r/.55)**2.6); inc = 75*np.clip(r, 0, 1)**1.1; b.plot(r, 2900/(1+(r/.75)**2.2)/1e3, color=AZUL, label=r'$|B|$ (kG)'); b.plot(r, inc/30, color=OXIDO, ls='--', label=r'inclinación/30°'); I = .22+.55/(1+np.exp(-(r-.42)/.02))+.23/(1+np.exp(-(r-1)/.02)); b.plot(r, I, color=TINTA, label=r'$I/I_{\rm calma}$'); b.set(xlabel='Radio / radio de la mancha', xlim=(0, 1.4), ylim=(0, 3.4)); b.legend(fontsize=7, loc='upper right'); [b.axvline(q, color=GRISC, lw=.7, ls=':') for q in (.42, 1)]; b.text(.03, .93, '(b)', transform=b.transAxes, fontweight='bold', va='top'); guarda(fig, 'mancha')
@figura
def tubo_flujo():
    from numpy import sqrt
    fig, ax = plt.subplots(1, 2, figsize=(W, 2.6), gridspec_kw=dict(width_ratios=[1, 1.2], wspace=.3)); a = ax[0]; a.axis('off'); a.set(xlim=(-3, 3), ylim=(-3, 2.8)); z = np.linspace(-3, 2.8, 100); R = .45*np.exp((z+.5)/4/.62); g = np.linspace(-3, 3, 400)
    a.fill_betweenx(z, -3, 3, where=z < 0, color='#ffdf70', alpha=.6, lw=0); a.fill_betweenx(z, -R, R, color='#fff8c8', lw=0); a.fill_between([-.75, .75], [-.75]*2, [.02]*2, color='white', lw=0) if 0 else None
    for k in np.linspace(-1, 1, 7): a.plot(k*R, z, color=AZUL, lw=.9)
    xx = np.linspace(-3, 3, 200); a.plot(xx, -.9*np.exp(-(xx/.62)**4), color=TINTA, lw=1.3); a.text(1.0, .15, r'$\tau=1$', fontsize=9); a.text(-2.8, -2.6, r'$p_e(z)$', fontsize=10); a.text(0, 2.0, r'$p_i+B^2/2\mu_0$', ha='center', fontsize=9, bbox=dict(fc='white', ec='none', pad=1)); 
    for s in (1, -1): flecha(a, (s*2.2, -1.5), (s*.75, -1.5), color=OXIDO, lw=1.3); flecha(a, (s*1.6, -.3), (s*.72, -.5), color=ORO, lw=1.3)
    a.text(1.7, -.62, 'radiación\nlateral', fontsize=7.5, color='#900090', va='top'); a.text(-2.9, 2.5, '(a)', fontweight='bold'); T, H = 6000, kB*6000/1.25/mp/274/1e3; zz = np.linspace(-200, 1200, 200); 
    for B0, q in ((1500, AZUL), (1000, VERDE), (500, ORO)): ax[1].semilogy(zz, B0*np.exp(-zz/2/H), color=q, label=f'{B0} G en $z=0$')
    ax[1].semilogy(zz, 1e4*np.sqrt(2*mu0*1.2e4*np.exp(-zz/H)), color=TINTA, ls='--', label=r'$B_{\rm eq}=(2\mu_0 p_e)^{1/2}$'); ax[1].set(xlabel='Altura (km)', ylabel='Campo del tubo (G)', xlim=(-200, 1200)); ax[1].legend(fontsize=7.3); letra(ax[1], 'b', y=.12); print('H', H, 1e4*np.sqrt(2*mu0*1.2e4)); guarda(fig, 'tubo_flujo')
@figura
def dinamo():
    fig = plt.figure(figsize=(W, 3.1)); T = ['(a) Campo poloidal, mínimo', r'(b) Efecto $\Omega$: campo toroidal', '(c) Emergencia y ley de Joy', '(d) Poloidal invertido']
    for k in range(4):
        a = fig.add_axes([.25*k, .06, .245, .82]); a.set(xlim=(-1.55, 1.55), ylim=(-1.6, 1.6)); a.set_aspect('equal'); a.axis('off'); a.set_title(T[k], fontsize=8, loc='center', pad=2); esfera(a, 0, 0, 1, u=.6, base='#ffc800', claro='#ffffd8', borde='#e04000', z=2); a.plot([0, 0], [-1.5, 1.5], color=GRIS, lw=.7, ls=(0, (6, 2, 1, 2)), zorder=1)
        if k in (0, 3):
            for sg in (1, -1):
                for L in (1.35, 1.75, 2.6): th = np.linspace(.02, np.pi-.02, 200); r = L*np.sin(th)**2; m = r > 1; q = AZUL if k == 0 else OXIDO; x, y = sg*r*np.sin(th), r*np.cos(th); m &= (np.abs(x) < 1.55) & (np.abs(y) < 1.55); xx = np.where(m, x, np.nan); a.plot(xx, y, color=q, lw=1, zorder=4)
                n = 1 if k == 0 else -1
                for L in (1.35, 1.75): flecha(a, (sg*L, .06*n), (sg*L, -.1*n), color=AZUL if k == 0 else OXIDO, lw=1, ms=8)
        if k == 1:
            for j, la in enumerate((52, 40, 28, 16)):
                for s, q in ((1, AZUL), (-1, OXIDO)): y = s*np.sin(np.radians(la)); R = np.cos(np.radians(la)); th = np.linspace(np.pi, 2*np.pi, 80); a.plot(R*np.cos(th), y+.16*R*np.sin(th), color=q, lw=1.7, zorder=5); i = 40; flecha(a, (R*np.cos(th[i+3*s]), y+.16*R*np.sin(th[i+3*s])), (R*np.cos(th[i-3*s]), y+.16*R*np.sin(th[i-3*s])), color=q, lw=1.7, ms=9, z=6)
            flecha(a, (-.45, 1.25), (.45, 1.25), rad=.35, lw=1.1); a.text(.6, 1.28, r'$\Omega(r,\theta)$', fontsize=8)
        if k == 2:
            for s in (1, -1):
                for x0, y0 in ((-.45, .36), (.38, .5), (.05, .2)):
                    dx, dy = .15, -.055*s; y = s*y0; p, q = (AZUL, OXIDO) if s > 0 else (OXIDO, AZUL); a.add_patch(Circle((x0+dx, y+dy), .072, fc=p, ec='white', lw=.5, zorder=6)); a.add_patch(Circle((x0-dx, y-dy), .072, fc=q, ec='white', lw=.5, zorder=6)); t = np.linspace(0, np.pi, 40); a.plot(x0+dx*np.cos(t), y+dy*np.cos(t)+.2*np.sin(t), color=TINTA, lw=.8, zorder=7)
                flecha(a, (1.08, s*.5), (.62, s*1.03), color=VERDE, lw=1.4, rad=.2*s, ms=9, z=8)
            a.text(1.0, 1.05, 'flujo residual\nhacia el polo', fontsize=6.8, color=VERDE, ha='center'); flecha(a, (-.95, .12), (-.95, -.12), color=VERDE, est='<|-|>', lw=1.1, ms=7, z=9); a.text(-1.02, -1.32, 'cancelación\necuatorial', fontsize=6.8, color=VERDE, ha='center')
    guarda(fig, 'dinamo')
def sft(anios=44, n=181, semilla=10):
    lat = np.linspace(-90, 90, n); mu = np.sin(np.radians(lat)); th = np.radians(lat); dth = th[1]-th[0]; dt = 2*86400.; eta = 350e6; u = -11*0+11*np.sin(np.pi*lat/75)*(np.abs(lat) < 75); R = Rs; rng = np.random.default_rng(semilla); B = -4.5*np.sign(mu)*np.abs(mu)**7; out = []; N = int(anios*3.156e7/dt); thm = .5*(th[1:]+th[:-1]); cm, cc = np.cos(thm), np.cos(th); um = .5*(u[1:]+u[:-1]); 
    for i in range(N):
        t = i*dt/3.156e7; k = int(t//11); f = (t % 11); A = [1, 1.2, .95, .8][min(k, 3)]*(f/3.2)**3/(np.exp((f/3.2)**2)-.71); P = -1 if k % 2 else 1
        if rng.random() < .30*A:
            la = np.clip(26-2.1*f+rng.normal(0, 4.5), 2, 45); h_ = rng.choice([-1, 1]); tl = np.radians(.5*la*(1+rng.normal(0, .5))); s = 5*np.sin(tl); w = 4.; F = 1.9*rng.lognormal(0, .5); b = F*(np.exp(-((lat-h_*(la+s))/w)**2)/np.cos(np.radians(la+s))-np.exp(-((lat-h_*(la-s))/w)**2)/np.cos(np.radians(la-s))); B = B+h_*P*b*2.6
        for _ in range(6): fl = eta*(B[1:]-B[:-1])/dth/R*cm-um*.5*(B[1:]+B[:-1])*cm; d = np.zeros(n); d[1:-1] = (fl[1:]-fl[:-1])/dth/R/cc[1:-1]; B = B+dt/6*d; B[0], B[-1] = B[1], B[-2]
        if i % 14 == 0: out.append(B.copy())
    return lat, np.array(out).T, anios
@figura
def mariposa():
    lat, M, T = sft(); t = np.linspace(0, T, M.shape[1]); fig, ax = plt.subplots(2, 1, figsize=(W, 3.7), sharex=True, gridspec_kw=dict(height_ratios=[2, 1], hspace=.07)); im = ax[0].imshow(gaussian_filter(M, (0, 2)), extent=(0, T, -1, 1), aspect='auto', origin='lower', cmap=DIV, vmin=-8, vmax=8)
    ax[0].remove(); a = fig.add_axes([.125, .375, .775, .505]); im = a.pcolormesh(t, np.sin(np.radians(lat)), gaussian_filter(M, (0, 2)), cmap=DIV, vmin=-4, vmax=4, rasterized=True); a.set_yticks(np.sin(np.radians([-90, -60, -30, 0, 30, 60, 90])), ['−90°', '−60°', '−30°', '0°', '30°', '60°', '90°']); a.set(ylabel='Latitud', xlim=(0, T)); a.tick_params(labelbottom=False); cb = fig.colorbar(im, ax=[a, ax[1]], pad=.015, fraction=.03, shrink=.65); cb.set_label(r'$\langle B_r\rangle$ (G)'); w = np.cos(np.radians(lat)); pN, pS = lat > 65, lat < -65; a.set_position([.105, .375, .77, .53]); ax[1].set_position([.105, .125, .77, .23])
    ax[1].plot(t, (M[pN]*w[pN, None]).sum(0)/w[pN].sum(), color=OXIDO, label='polo norte'); ax[1].plot(t, (M[pS]*w[pS, None]).sum(0)/w[pS].sum(), color=AZUL, label='polo sur'); ax[1].axhline(0, color=GRISC, lw=.6); ax[1].set(xlabel='Tiempo (años)', ylabel='Campo\npolar (G)', xlim=(0, T), ylim=(-9, 13)); ax[1].legend(ncols=2, fontsize=7.3, loc='upper right'); guarda(fig, 'mariposa')
def parker(T, r, muu=.6):
    a2 = kB*T/muu/mp; rc = G*Ms/2/a2; x = rc/r; D_ = -4*np.log(x)*1 if 0 else None; z = -(r/rc)**-4*np.exp(4*(1-rc/r)-1); M2 = np.where(r <= rc, -lambertw(z, 0).real, -lambertw(z, -1).real); return np.sqrt(M2*a2), rc, np.sqrt(a2)
@figura
def viento_parker():
    fig, ax = plt.subplots(1, 2, figsize=(W, 2.85), gridspec_kw=dict(wspace=.27)); x = np.linspace(.12, 4, 500); y = np.linspace(.01, 3, 500); X, Y = np.meshgrid(x, y); C = Y**2-2*np.log(Y)-4*np.log(X)-4/X; ax[0].contour(X, Y, C, [-4.6, -4, -3.5, -2.4, -1.9, -1], colors=[GRISC], linewidths=.9, linestyles='solid'); r = np.linspace(.12, 4, 400); z = -r**-4*np.exp(4*(1-1/r)-1); W0, W1 = np.sqrt(-lambertw(z, 0).real), np.sqrt(-lambertw(z, -1).real); wi = np.where(r <= 1, W0, W1); ac = np.where(r <= 1, W1, W0); ax[0].plot(r, wi, color=OXIDO, lw=2); ax[0].plot(r, ac, color=AZUL, lw=2); ax[0].plot(1, 1, 'o', color=TINTA, ms=5); ax[0].set(xlim=(0, 4), ylim=(0, 3), xlabel=r'$r/r_c$', ylabel=r'$v/c_s$'); 
    for (p, q), t, k in (((2.95, 1.72), 'viento', OXIDO), ((.55, 2.72), 'acreción', AZUL)): ax[0].text(p, q, t, color=k, fontsize=9, bbox=dict(fc='white', ec='none', pad=.5))
    ax[0].annotate('brisas', (1.0, .37), (1.0, .37), fontsize=8.5, color=GRIS, ha='center', va='center', bbox=dict(fc='white', ec='none', pad=.6), zorder=6); letra(ax[0], 'a', x=.9); R = np.geomspace(1.05, 260, 400); 
    for T, q in ((.75e6, VIOLETA), (1e6, AZUL), (1.5e6, VERDE), (2e6, ORO), (3e6, OXIDO)): v, rc, cs = parker(T, R*Rs); ax[1].loglog(R, v/1e3, color=q, label=f'{T/1e6:g} MK'); ax[1].plot(rc/Rs, cs/1e3, 'o', color=q, ms=4); print(T, rc/Rs, cs/1e3, v[np.argmin(abs(R-215))]/1e3)
    ax[1].axvline(215, color=GRIS, lw=.7, ls=':'); ax[1].text(206, 40, '1 UA', ha='right', fontsize=8, color=GRIS, rotation=90); ax[1].set(xlabel=r'$r/R_\odot$', ylabel=r'$v$ (km s$^{-1}$)', ylim=(1, 1500), xlim=(1, 260)); ax[1].legend(fontsize=7.3, loc='lower right', bbox_to_anchor=(.88, 0)); letra(ax[1], 'b'); guarda(fig, 'viento_parker')
@figura
def espiral():
    fig = plt.figure(figsize=(W, 3.1)); a = fig.add_axes([0, 0, .475, 1]); a.set_aspect('equal'); a.axis('off'); Om = 2*np.pi/(25.38*86400); r = np.linspace(.02, 1.75, 300)
    for v, q, n in ((400, AZUL, 8), (750, OXIDO, 8)):
        for k in range(n if v == 400 else 1): ph = 2*np.pi*k/n+(.0 if v == 400 else 2.62)-Om*r*UA/(v*1e3); a.plot(r*np.cos(ph), r*np.sin(ph), color=q, lw=1 if v == 400 else 1.7, alpha=.85)
    t = np.linspace(0, 2*np.pi, 200); [a.plot(R*np.cos(t), R*np.sin(t), color=GRISC, lw=.7, ls='--') for R in (.39, .72, 1, 1.52)]; esfera(a, 0, 0, .09, z=5); a.plot(1, 0, 'o', color=AZUL, ms=6, mec='white', zorder=6); a.text(1.05, -.13, 'Tierra', fontsize=8); a.set(xlim=(-1.62, 1.62), ylim=(-1.62, 1.62)); flecha(a, (.17, .05), (.05, .19), rad=.4, lw=1); a.text(-1.6, 1.5, '(a)', fontweight='bold'); a.text(-1.58, -1.55, r'400 km s$^{-1}$', color=AZUL, fontsize=8); a.text(-.75, -1.55, r'750 km s$^{-1}$', color=OXIDO, fontsize=8)
    b = fig.add_axes([.565, .16, .36, .8]); R = np.geomspace(.05, 40, 200); 
    for v, q in ((400, AZUL), (750, OXIDO)): b.semilogx(R, np.degrees(np.arctan(Om*R*UA/v/1e3)), color=q, label=fr'{v} km s$^{{-1}}$')
    b.set(xlabel='Distancia heliocéntrica (UA)', ylabel=r'Ángulo de la espiral $\psi$ (°)', ylim=(0, 90)); b.legend(fontsize=7.5, loc='upper left', bbox_to_anchor=(-.02, .93)); q = b.twinx(); Br = 3.5/R**2; Bp = Br*Om*R*UA/4e5; q.loglog(R, Br, color=GRIS, ls=':'); q.loglog(R, Bp, color=GRIS, ls='--'); q.set_ylabel(r'$B_r$ (··), $|B_\phi|$ (– –)  (nT)', color=GRIS, fontsize=8); q.set_ylim(1e-3, 3e4); b.tick_params(right=False); letra(b, 'b'); 
    for nme, rr in (('Tierra', 1), ('Júpiter', 5.2)): b.axvline(rr, color=GRISC, lw=.6); b.text(rr*1.07, 86 if rr == 1 else 66, nme, fontsize=6.8, rotation=90, va='top')
    print(np.degrees(np.arctan(Om*UA/4e5))); guarda(fig, 'espiral')
@figura
def switchback():
    fig = plt.figure(figsize=(W, 2.95)); a = fig.add_axes([0, .02, .43, .96]); a.set(xlim=(0, 10), ylim=(0, 10)); a.axis('off'); u = np.linspace(0, 1, 500); q = u*u*(3-2*u)
    for y0 in np.linspace(1.2, 7.2, 5): x = 10*u+2.7*np.sin(2*np.pi*u)*np.exp(-((u-.5)/.33)**4); y = y0+1.25*(1+np.tanh((u-.5)/.09))/2; a.plot(x, y, color=AZUL, lw=1.3); k = 90; flecha(a, (x[k], y[k]), (x[k+6], y[k+6]), color=AZUL, ms=8); k = 247; flecha(a, (x[k], y[k]), (x[k+6], y[k+6]), color=OXIDO, ms=9)
    flecha(a, (9.6, 5.02), (.5, 5.02), color=TINTA, lw=.9, ls='--', ms=9); a.text(9.7, 9.75, 'se aleja del Sol', ha='right', fontsize=8); flecha(a, (6.1, 9.3), (9.7, 9.3), lw=1); a.text(.05, 9.95, '(a)', fontweight='bold', va='top', fontsize=9.5); a.text(5, .25, 'el campo apunta hacia el Sol en el pliegue', color=OXIDO, ha='center', fontsize=7.6)
    t = np.linspace(0, 6, 900); r = lambda c0, w0, m: m*.5*(np.tanh((t-c0+w0)/.05)-np.tanh((t-c0-w0)/.05)); th = np.radians(r(3, .75, 150)); f = .9; Br, Bt, Bn = 80*np.cos(th), 80*np.sin(th)*np.cos(f), 80*np.sin(th)*np.sin(f)
    b = fig.add_axes([.53, .53, .46, .45]); b.plot(t, Br, color=OXIDO, label='$B_R$'); b.plot(t, Bt, color=AZUL, lw=1, label='$B_T$'); b.plot(t, Bn, color=VERDE, lw=1, label='$B_N$'); b.plot(t, np.sqrt(Br**2+Bt**2+Bn**2), color=TINTA, lw=1.1, ls='--', label='$|\\mathbf{B}|$'); b.set(ylabel='Campo (nT)', ylim=(-100, 142), xlim=(0, 6)); b.tick_params(labelbottom=False); b.legend(ncol=4, loc='upper right', fontsize=7.5, columnspacing=1, handlelength=1.4, borderaxespad=.2); letra(b, 'b', y=.96)
    d = fig.add_axes([.53, .14, .46, .36]); d.plot(t, 300+100*(1-np.cos(th)), color=TINTA); d.axhline(300, color=GRIS, lw=.7, ls=':'); d.axhline(500, color=GRIS, lw=.7, ls=':'); d.text(.12, 505, '$v_0+2v_A$', fontsize=7.6, va='bottom', color=GRIS); d.text(5.9, 306, '$v_0$', fontsize=7.6, va='bottom', ha='right', color=GRIS); d.set(xlabel='Tiempo (min)', ylabel='$v_R$ (km s$^{-1}$)', ylim=(260, 560), xlim=(0, 6)); letra(d, 'c', x=.93); guarda(fig, 'switchback')
@figura
def bucle_rtv():
    fig, ax = plt.subplots(1, 2, figsize=(W, 2.65), gridspec_kw=dict(wspace=.3)); s = np.linspace(0, 1, 400); 
    from scipy.special import betaincinv
    ax[0].plot(s, betaincinv(5/2/2+0, .5, s)**(2/7*1.75/1.75) if 0 else (1-(1-s)**2)**(2/7), color=OXIDO); ax[0].set(xlabel=r'Distancia al pie $s/L$', ylabel=r'$T/T_{\rm máx}$', ylim=(0, 1.05), xlim=(0, 1)); letra(ax[0], 'a', y=.2, x=.05); ax[0].text(.35, .55, 'perfil dominado por\nconducción, $E_H$ uniforme', fontsize=8)
    L = np.geomspace(5, 300, 100)*1e6
    for p, q in ((.01, AZUL), (.1, VERDE), (1, ORO), (10, OXIDO)): ax[1].loglog(L/1e6, 1400*(p*10*L*100)**(1/3)/1e6, color=q, label=f'$p={p:g}$ Pa')
    ax[1].set(xlabel=r'Semilongitud $L$ (Mm)', ylabel=r'$T_{\rm máx}$ (MK)'); ax[1].legend(fontsize=7.5, loc='upper left', labelspacing=.25); ax[1].set_ylim(.4, 90); ax[1].set_yticks([1, 2, 5, 10, 20], ['1', '2', '5', '10', '20']); letra(ax[1], 'b', x=.87, y=.12); guarda(fig, 'bucle_rtv')
@figura
def perdidas_radiativas():
    lT = [4.02, 4.575, 4.9, 5.4, 5.77, 6.315, 7.6047, 8.5]; al = [-21.85, -31, -21.2, -10.4, -21.94, -17.73, -26.602] if 0 else None
    T = np.geomspace(1e4, 5e7, 500); 
    def Q(T): return np.select([T <= 10**4.97, T <= 10**5.67, T <= 10**6.18, T <= 10**6.55, T <= 10**6.90, T <= 10**7.63], [1.09e-31*T**2, 8.87e-17/T, 1.9e-22*T**0, 3.53e-13*T**-1.5, 3.46e-25*T**(1/3), 5.49e-16/T], 1.96e-27*T**.5)
    fig, ax = plt.subplots(1, 2, figsize=(W, 2.65), gridspec_kw=dict(wspace=.32)); ax[0].loglog(T, Q(T), color=OXIDO); ax[0].set(xlabel='Temperatura (K)', ylabel=r'$\Lambda(T)$ (erg cm$^3$ s$^{-1}$)', ylim=(1e-23, 2e-21)); letra(ax[0], 'a')
    n = 1e9; tr = 3*kB*1e7*T/(n*Q(T)); L = 5e9; tc = 4e-10*n*L**2/T**2.5; ax[1].loglog(T/1e6, tr, color=OXIDO, label=r'$\tau_{\rm rad}$'); ax[1].loglog(T/1e6, tc, color=AZUL, label=r'$\tau_{\rm cond}$'); m = np.argmin(abs(np.log(tr/tc))+(T < 5e5)*9); ax[1].plot(T[m]/1e6, tr[m], 'o', color=TINTA); ax[1].set(xlim=(.3, 40), ylim=(1, 1e6), xlabel='Temperatura (MK)', ylabel='Tiempo de enfriamiento (s)'); ax[1].legend(fontsize=8); letra(ax[1], 'b', y=.12); print('cruce', T[m], tr[m]); guarda(fig, 'perdidas_radiativas')
@figura
def modelo_estandar():
    fig = plt.figure(figsize=(W, 4.15)); a = fig.add_axes([0, 0, .52, 1]); a.set(xlim=(-3.4, 3.4), ylim=(-.75, 9.7)); a.axis('off'); a.add_patch(Rectangle((-3.4, -.75), 6.8, .75, fc='#ffdf70', ec='none')); a.plot([-3.4, 3.4], [0, 0], color=TINTA, lw=1)
    t = np.linspace(0, np.pi, 120)
    for w, hh, q, l in ((.95, 1.35, OXIDO, 3.2), (1.2, 1.75, '#f16000', 2.6), (1.42, 2.15, ORO, 1.9)): a.plot(w*np.cos(t), hh*np.sin(t)**.85, color=q, lw=l, zorder=4)
    for w, hh in ((1.75, 2.75), (2.15, 3.3)): x = w*np.cos(t); a.plot(x, hh*np.sin(t)**1.0*(1-.0*x), color=AZUL, lw=1)
    a.plot([0, 0], [3.35, 5.6], color=OXIDO, lw=3, alpha=.9, zorder=3, solid_capstyle='round'); a.plot(0, 4.3, 'x', color=TINTA, ms=9, mew=2, zorder=6)
    s = np.linspace(0, 1, 100)
    for k in (2.55, 2.95, 3.3):
        for sg in (1, -1): x = sg*(k*(1-s)**.55*np.where(s < 1, 1, 0)+.12*s); y = 5.5*s**.9; a.plot(x, y, color=AZUL, lw=1)
    c_ = (0, 7.6); q = np.linspace(0, 2*np.pi, 150)
    for f in (1, .78, .55, .32): a.plot(c_[0]+1.75*f*np.sin(q)*(1-.12*np.cos(q)), c_[1]+1.5*f*np.cos(q), color=VIOLETA, lw=1.2)
    a.add_patch(Ellipse((0, 6.75), .95, .42, fc='#700000', ec='none', alpha=.9, zorder=5)); 
    for sg in (1, -1): a.plot(sg*np.r_[2.0*np.sin(np.linspace(0, 2.6, 60))*(1+.05)], 7.7+1.75*np.cos(np.linspace(0, 2.6, 60)), color=AZUL, lw=1); flecha(a, (sg*1.55, 4.5), (sg*.28, 4.4), color=ORO, lw=1.8, ms=12); flecha(a, (sg*.12, 4.05), (sg*.12, 3.0), color=OXIDO, lw=1.3, ms=9); a.add_patch(Rectangle((sg*1.18-.24, -.1), .48, .22, fc=OXIDO, ec='none', zorder=6)); a.plot([sg*.1, sg*.95], [2.5, .15], color=VERDE, lw=1, ls='--') if 0 else None
    flecha(a, (0, 9.05), (0, 9.65), color=TINTA, lw=2, ms=14); 
    for (x, y), (u, v), tx in (((0, 6.75), (2.35, 6.05), 'filamento'), ((1.35, 8.2), (2.6, 8.95), 'cuerda de flujo\n(CME)'), ((0, 4.95), (-2.35, 5.75), 'lámina de\ncorriente'), ((0, 1.55), (-2.55, 2.6), ''), ((1.3, .02), (2.55, -.42), 'cintas en H$\\alpha$')):
        if tx: a.annotate(tx, (x, y), (u, v), fontsize=8, ha='center', va='center', arrowprops=dict(arrowstyle='-', lw=.6), zorder=9)
    a.text(1.0, 3.75, 'chorro', fontsize=8, color=OXIDO, bbox=dict(fc='white', ec='none', pad=.5), zorder=6); a.text(1.7, 4.75, r'$v_{\rm in}$', color='#900090', fontsize=9); a.text(0, .35, 'arcos\npostfulguración', ha='center', fontsize=7.5); a.text(-3.35, 9.4, '(a)', fontweight='bold')
    b = fig.add_axes([.64, .60, .35, .36]); h_ = np.linspace(.02, 3, 200); 
    for d, q in ((.5, OXIDO), (1, ORO), (2, AZUL)): b.plot(h_, 3*h_**2/(h_**2+d**2), color=q, label=f'$d={d:g}$'); b.plot(d, 1.5, 'o', color=q, ms=3.5)
    b.axhline(1.5, color=GRIS, ls='--', lw=.9); b.set(xlabel=r'Altura $h$ (unidad arbitraria)', ylabel=r'$n=-d\ln B/d\ln h$', ylim=(0, 3.1), xlim=(0, 3)); b.legend(fontsize=7, loc='lower right'); letra(b, 'b')
    d = fig.add_axes([.64, .115, .35, .36]); E = np.geomspace(1e24, 1e33, 50); d.loglog(E, 1e-50*(E/1e27)**-1.8, color=TINTA); [d.axvspan(x0, x1, color=q, alpha=.15, lw=0) for x0, x1, q in ((1e24, 1e26, AZUL), (1e26, 1e29, VERDE), (1e29, 1e33, OXIDO))]; [d.text(x, 3e-47, t, ha='center', fontsize=7) for x, t in ((4e25, 'nano'), (3e27, 'micro'), (1.5e31, 'fulguración'))]; d.set(xlabel='Energía (erg)', ylabel=r'$dN/dE$ (relativo)', yticks=[], xlim=(1e24, 1e33), ylim=(1e-61, 1e-45)); d.text(3e29, 1e-53, r'$\propto E^{-1.8}$', fontsize=9); d.text(.02, .06, '(c)', transform=d.transAxes, fontweight='bold'); guarda(fig, 'modelo_estandar')
@figura
def modos_mhd():
    fig = plt.figure(figsize=(W, 2.95)); th = np.linspace(0, 2*np.pi, 400)
    for k, (cs, t) in enumerate(((.6, r'(a) $v_A>c_s$  (corona)'), (1.6, r'(b) $v_A<c_s$  (fotosfera)'))):
        a = fig.add_axes([.005+.25*k, .07, .245, .8]); a.set_aspect('equal'); va = 1; D_ = np.sqrt((cs**2+va**2)**2-4*cs**2*va**2*np.cos(th)**2); f = np.sqrt(.5*(cs**2+va**2+D_)); s = np.sqrt(np.clip(.5*(cs**2+va**2-D_), 0, None)); A = np.abs(np.cos(th))
        for v, q, n in ((f, OXIDO, 'rápido'), (A, AZUL, 'Alfvén'), (s, VERDE, 'lento')): a.plot(v*np.sin(th), v*np.cos(th), color=q, label=n)
        m = f.max()*1.3; a.set(xlim=(-m, m), ylim=(-m, m)); a.axis('off'); a.set_title(t, fontsize=8.5, loc='center', pad=1); flecha(a, (0, -m*.98), (0, m*.98), lw=.7); a.text(.07*m, m*.86, r'$\mathbf{B}$'); 
        if k == 0: a.legend(fontsize=7, loc='lower left', bbox_to_anchor=(-.02, -.1), ncols=3, columnspacing=.8, handlelength=1)
    z = np.linspace(0, 1, 200)
    for k, (t, q) in enumerate((('Alfvén', AZUL), ('Rápida', OXIDO), ('Lenta', VERDE))):
        a = fig.add_axes([.53+.16*k, .08, .15, .78]); a.set(xlim=(0, 1), ylim=(0, 1)); a.axis('off'); a.set_title(('(c) ' if k == 0 else '')+t, fontsize=8.5, loc='center', pad=2)
        if k == 0: a.add_patch(Rectangle((0, 0), 1, 1, fc='#f3f3f3', ec='none')); [a.plot(x0+.07*np.sin(4*np.pi*z), z, color=q, lw=1) for x0 in np.linspace(.12, .88, 6)]; flecha(a, (.5, .3), (.5, .7), lw=1.6)
        if k == 1: x = np.linspace(0, 1, 300); a.imshow(np.tile(.5+.5*np.cos(4*np.pi*x), (2, 1)), extent=(0, 1, 0, 1), cmap=LinearSegmentedColormap.from_list('g', ['#f7f7f7', '#ffe88a']), aspect='auto'); u = np.linspace(.02, .98, 13); [a.plot([x0-.045*np.sin(4*np.pi*x0)]*2, [0, 1], color=q, lw=1) for x0 in u]; flecha(a, (.25, .5), (.75, .5), lw=1.6)
        if k == 2: a.imshow(np.tile((.5+.5*np.cos(4*np.pi*z))[:, None], (1, 2)), extent=(0, 1, 0, 1), cmap=LinearSegmentedColormap.from_list('g', ['#f7f7f7', '#85e98d']), aspect='auto', origin='lower'); [a.plot([x0]*2, [0, 1], color=q, lw=1) for x0 in np.linspace(.12, .88, 6)]; flecha(a, (.5, .3), (.5, .7), lw=1.6)
    guarda(fig, 'modos_mhd')
@figura
def choque_cme():
    fig, ax = lienzo(W, 3.3, (0, 12)); esfera(ax, .2, 3.05, 1.15); ax.set(xlim=(0, 12), ylim=(0, 6.1)); Om = 2*np.pi/25.38/86400; kk = Om*UA/4e5/8.8
    for p0 in np.radians(np.linspace(-48, 62, 12)): r = np.linspace(1.15, 12.5, 200); ph = p0-kk*(r-1.15); x, y = .2+r*np.cos(ph), 3.05+r*np.sin(ph); ax.plot(x, y, color='#6c83f7', lw=.7, zorder=1)
    t = np.radians(np.linspace(-58, 58, 200)); sh = lambda R, e_: (.2+R*np.cos(t*e_), 3.05+R*np.sin(t*e_)); xs, ys = sh(6.9*(np.cos(t*.55)**.6), 1); xi, yi = sh(5.75*(np.cos(t*.85)**.45), .72); ax.fill(np.r_[xs, xi[::-1]], np.r_[ys, yi[::-1]], color=ORO, alpha=.32, lw=0, zorder=2); ax.plot(xs, ys, color=OXIDO, lw=2.2, zorder=4)
    for f in (1, .8, .6, .4, .2): ax.add_patch(Ellipse((4.55, 3.05), 2.3*f, 3.35*f, fc='#e6e6e6' if f == 1 else 'none', ec=VIOLETA, lw=1.0, zorder=3))
    ax.plot([5.72, 1.2], [3.9, 3.35], color=VIOLETA, lw=.0); rng = np.random.default_rng(2)
    for i in range(70): a = rng.uniform(-.75, .75); R = 6.95*(np.cos(a*.55)**.6)+rng.exponential(.55); ax.plot(.2+R*np.cos(a), 3.05+R*np.sin(a), '.', color=OXIDO, ms=2.2, zorder=5)
    ax.plot(10.6, 2.0, 'o', color=AZUL, ms=9, mec='white', zorder=7); ax.text(10.6, 1.45, '1 UA', ha='center', fontsize=8.5)
    for (x, y), (u, v), tx in (((7.0, 3.9), (9.6, 5.0), 'choque (ondas tipo II, SEP graduales)'), ((6.3, 1.6), (4.3, .45), 'envoltura (sheath)'), ((4.55, 4.4), (4.1, 5.75), 'nube magnética'), ((9.3, 1.75), (10.2, 3.6), 'campo de Parker')): ax.annotate(tx, (x, y), (u, v), fontsize=8.3, ha='center', va='center', arrowprops=dict(arrowstyle='-', lw=.6), zorder=9, bbox=dict(fc='white', ec='none', pad=.8, alpha=.85))
    [ax.text(6.95, y_, s_, fontsize=7.8, color=OXIDO, bbox=dict(fc='white', ec='none', pad=.8, alpha=.85), zorder=9) for y_, s_ in ((.35, 'flanco cuasiparalelo'), (5.6, 'flanco cuasiperpendicular'))]; ax.annotate('', (3.3, .82), (2.6, .62), arrowprops=dict(arrowstyle='-', lw=.0)); ax.text(3.0, 5.25, '', fontsize=7.8); guarda(fig, 'choque_cme')
@figura
def perfiles_sep():
    n = 500; r = np.linspace(.05, 4, n); dr = r[1]-r[0]; day = 86400.; fig, ax = plt.subplots(1, 2, figsize=(W, 2.75), gridspec_kw=dict(wspace=.26)); 
    for E_, q in ((5, AZUL), (20, VERDE), (60, OXIDO)):
        v = np.sqrt(2*E_*1.602e-13/mp)/UA*day; lam = .12*(E_/10)**.2; K = v*lam/3; dt = 2e-4; f = np.zeros(n); f[1:4] = 1/r[1:4]**2; vs = 4e5/UA*day; out = []; T = np.arange(0, 6, dt); rm = .5*(r[1:]+r[:-1]); ab = np.zeros((3, n)); from scipy.linalg import solve_banded
        a = K*rm**2/dr**2; adv = vs; ab[1] = 1; ab[1, 1:-1] += dt*(a[1:]+a[:-1])/r[1:-1]**2+dt*(vs/dr); ab[0, 2:] = -dt*a[1:]/r[1:-1]**2; ab[2, :-2] = -dt*(a[:-1]/r[1:-1]**2+vs/dr*r[:-2]**2/r[1:-1]**2); g = 2.5; ab[1, 1:-1] += dt*(2*vs/r[1:-1])*(g-1)*1/3*2; ab[1, 0] = 1; ab[0, 1] = -1; 
        for t_ in T: b = f.copy(); b[0] = 0; b[-1] = 0; f = solve_banded((1, 1), ab, b); out.append(np.interp(1, r, f))
        o = np.array(out); ax[0].semilogy(T, o/o.max(), color=q, label=f'{E_} MeV'); print(E_, T[np.argmax(o)]*24)
    ax[0].set(xlabel='Días desde la inyección', ylabel='Intensidad a 1 UA (normalizada)', ylim=(1e-3, 2), xlim=(0, 5)); ax[0].legend(fontsize=7.5); letra(ax[0], 'a', x=.05, y=.12)
    t = np.linspace(-.3, 5, 600); I = lambda on, ri, pk, esp, td: np.where(t > on, (1-np.exp(-(t-on)/ri))*pk*np.exp(-np.clip(t-on, 0, None)/td), 0)+esp*np.exp(-np.abs(t-2)/np.where(t < 2, .3, .18)); 
    for (a_, q, n_) in ((I(.03, .08, 1, .02, .75), OXIDO, 'conexión oeste (W60)'), (I(.12, .6, .55, .6, 1.8), ORO, 'meridiano central'), (I(.5, 2.0, .35, .10, 6), AZUL, 'fuente al este (E50)')): ax[1].semilogy(t, np.maximum(a_, 1e-5), color=q); ax[1].text(*{'c': (2.1, .004), 'm': (3.7, .017), 'f': (2.75, .26)}[n_[0]], n_.replace('meridiano ', 'meridiano\n').replace('conexión ', 'conexión\n'), color=q, fontsize=7.8)
    ax[1].axvline(2, color=GRIS, ls=':', lw=1); ax[1].text(2.05, 1.3, 'paso del choque', fontsize=7.5, color=GRIS); ax[1].set(xlabel='Días desde la erupción', ylabel='Intensidad relativa', ylim=(1e-3, 2.5), xlim=(-.3, 5)); letra(ax[1], 'b'); guarda(fig, 'perfiles_sep')
@figura
def transporte_sep():
    rng = np.random.default_rng(11); fig, ax = lienzo(W, 2.9, (0, 12)); ax.set_ylim(0, 5.35); esfera(ax, .1, 2.7, 1.0); ax.set(xlim=(0, 12), ylim=(0, 5.35)); r = np.linspace(1, 11.5, 700); S_ = []; 
    for k, p0 in enumerate(np.radians(np.linspace(-24, 27.4, 7))):
        w = gaussian_filter(np.cumsum(rng.normal(0, .035, 700)), 6)*np.linspace(0, 1, 700)**.8; ph = p0-.075*(r-1)+w/np.maximum(r, 2)*1.6; q = OXIDO if k in (4, 5) else '#6c83f7'; ax.plot(.1+r*np.cos(ph), 2.7+r*np.sin(ph), color=q, lw=1.2 if k in (4, 5) else .7); S_.append((.1+r*np.cos(ph), 2.7+r*np.sin(ph)))
    x = np.linspace(3.2, 8.4, 700); ax.plot(x, 4.55-.02*x+.17*np.sin(13*x)*np.linspace(1, .55, 700)-.05*(x-3), color=AZUL, lw=.9); flecha(ax, (8.3, 4.18), (8.9, 4.12), color=AZUL, lw=1); ax.text(6.1, 5.0, r'$\kappa_\parallel=v\lambda_\parallel/3$:  giro, enfoque y dispersión en ángulo de paso', fontsize=8.3, color=AZUL, ha='center', bbox=dict(fc='white', ec='none', pad=1), zorder=9); flecha(ax, (6.2, 2.35), (6.55, 1.0), color=VERDE, lw=1.6); ax.text(8.6, 3.3, r'$\kappa_\perp\ll\kappa_\parallel$ y vagabundeo'+'\nde las líneas de campo', fontsize=8.3, color=VERDE, bbox=dict(fc='white', ec='none', pad=1)); 
    for k, i, t in ((6, 520, 'A'), (2, 270, 'B')): x_, y = S_[k][0][i], S_[k][1][i]; ax.plot(x_, y, 'o', ms=8, color=AZUL, mec='white', zorder=8); ax.text(x_+(.25 if t == 'A' else -.25), y+(.12 if t == 'A' else -.12), t, va='center', ha='left' if t == 'A' else 'right', fontsize=9.5, fontweight='bold')
    guarda(fig, 'transporte_sep')
def dbm(v0, w, g, R0=20*Rs, R1=UA):
    s = 1 if v0 > w else -1; f = lambda t: s/g*np.log(1+s*g*(v0-w)*t)+w*t+R0-R1; T = brentq(f, 1, 3e7); return T, (v0-w)/(1+s*g*(v0-w)*T)+w
@figura
def arrastre():
    fig, ax = plt.subplots(1, 2, figsize=(W, 2.7), gridspec_kw=dict(wspace=.27)); t = np.linspace(0, 6, 400)*86400; w = 4e5
    for v0, q in ((2.5e6, OXIDO), (1.5e6, ORO), (8e5, VERDE), (2.5e5, AZUL)): s = 1 if v0 > w else -1; g = .5e-10; v = (v0-w)/(1+s*g*(v0-w)*t)+w; r = s/g*np.log(1+s*g*(v0-w)*t)+w*t+20*Rs; m = r < UA; ax[0].plot(r[m]/UA, v[m]/1e3, color=q, label=f'{v0/1e3:.0f}'); ax[0].plot(1, dbm(v0, w, g)[1]/1e3, 'o', color=q, ms=4, clip_on=False)
    ax[0].axhline(400, color=GRIS, ls=':', lw=1); ax[0].text(.12, 440, 'viento ambiente', fontsize=7.5, color=GRIS); ax[0].set(xlabel='Distancia (UA)', ylabel=r'$v$ (km s$^{-1}$)', xlim=(.09, 1)); ax[0].legend(title=r'$v_0$ (km s$^{-1}$)', fontsize=7.5, title_fontsize=7.5); letra(ax[0], 'a', x=.3); V = np.linspace(410, 3000, 80)*1e3
    for g, q in ((.1e-10, AZUL), (.2e-10, VERDE), (.5e-10, ORO), (1e-10, OXIDO)): ax[1].plot(V/1e3, [dbm(v, w, g)[0]/3600 for v in V], color=q, label=fr'{g/1e-10:g}')
    ax[1].set(xlabel=r'$v_0$ a 20 $R_\odot$ (km s$^{-1}$)', ylabel='Tiempo de tránsito a 1 UA (h)', ylim=(0, 100)); ax[1].legend(title=r'$\Gamma$ ($10^{-7}$ km$^{-1}$)', fontsize=7.5, title_fontsize=7.5, loc='lower left', ncols=2, columnspacing=1); letra(ax[1], 'b', x=.9); print([dbm(v*1e3, w, .2e-10)[0]/3600 for v in (800, 1500, 2500)]); guarda(fig, 'arrastre')
@figura
def rh_perpendicular():
    b = np.geomspace(.03, 30, 100); fig, ax = plt.subplots(1, 2, figsize=(W, 2.6), gridspec_kw=dict(wspace=.27)); g = 5/3
    def X(M, be): p = [2*(2-g), 2*be*g+(g-1)*be*g*M**2+2*g*0+2*g, -g*(g+1)*be*M**2]; A, B, C = 2*(2-g), g*(2*(1+be)+(g-1)*be*M**2), -g*(g+1)*be*M**2; return (-B+np.sqrt(B*B-4*A*C))/2/A
    Mf = np.linspace(1, 12, 200)
    for be, q in ((.05, OXIDO), (.5, ORO), (5, AZUL)): M = Mf*np.sqrt(1+2/(g*be)); r_ = X(M, be); ax[0].plot(Mf, r_, color=q, label=fr'$\beta={be:g}$'); print(be, r_[-1], X(np.sqrt(1+2/(g*be)), be))
    ax[0].axhline(4, color=GRIS, ls=':'); ax[0].set(xlabel=r'Número de Mach magnetosónico $M_{ms}$', ylabel=r'Compresión $X=\rho_2/\rho_1$', ylim=(1, 4.2), xlim=(1, 12)); ax[0].legend(fontsize=7.5, loc='lower right'); letra(ax[0], 'a'); r_ = np.linspace(1.3, 4, 100); ax[1].plot(r_, 3*r_/(r_-1), color=TINTA, label=r'$q=3X/(X-1)$'); ax[1].plot(r_, (r_+2)/(r_-1)/2, color=OXIDO, ls='--', label=r'$\gamma_J=(X+2)/[2(X-1)]$, no relativista'); ax[1].set(xlabel=r'$X$', ylabel='Índice espectral', ylim=(0, 12), xlim=(1.3, 4)); ax[1].legend(fontsize=7.2); letra(ax[1], 'b', x=.05, y=.12); guarda(fig, 'rh_perpendicular')
if __name__ == '__main__': main()
