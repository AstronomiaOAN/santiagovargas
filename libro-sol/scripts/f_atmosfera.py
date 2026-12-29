"""Caps. 2, 4, 6, 9 y 10: atmósfera, óptica, transporte radiativo y polarimetría."""
from estilo import *
from scipy.special import wofz, exp1, expn
from scipy.ndimage import gaussian_filter
def falc():
    L = open(DATOS+'/falc.atmos').read().split('\n'); q = [l for l in L if not l.startswith('*')]; i = [k for k, l in enumerate(q) if len(l.split()) == 5][0]; a = np.array([list(map(float, l.split())) for l in q[i:i+82]])
    nh = np.array([list(map(float, l.split())) for l in q[i+82:] if len(l.split()) == 6][:82]).sum(1); m = 10**a[:, 0]*10; T, ne, vt = a[:, 1], a[:, 2]*1e6, a[:, 4]*1e3; rho = nh*1e6*1.44*1.6735e-27; z = np.zeros(82); dm = np.diff(m); z[1:] = -np.cumsum(dm*.5*(1/rho[1:]+1/rho[:-1])); return z, T, ne, nh*1e6, rho, vt, m
def Bnu(T, l): return 2*h*c/l**3/np.expm1(h*c/l/kB/T)
def Hmenos(T, ne, nH, l=500e-9):
    """Opacidad continua (m^-1): H- ligado-libre (ajuste de Gray) + dispersión Thomson. Válida a 500 nm."""
    th = 5040/T; Pe = ne*kB*T*10; a = 1.99654-1.18267e-1*0; L = l*1e10; A = [1.99654, -1.18267e-5, 2.64243e-6, -4.40524e-10, 3.23992e-14, -1.39568e-18, 2.78701e-23]; al = sum(x*L**k for k, x in enumerate(A)); k = 4.158e-10*al*1e-18*1e0*Pe*th**2.5*10**(.754*th); return (k*nH*1e-6*(T < 12000)+6.65e-25*ne*1e-6)*100
@figura
def atmosfera_falc():
    z, T, ne, nH, rho, vt, m = falc(); k = Hmenos(T, ne, nH); tau = np.r_[0, np.cumsum(-np.diff(z)*.5*(k[1:]+k[:-1]))]; z0 = np.interp(1, tau, z); z = (z-z0)/1e6; fig, a = plt.subplots(figsize=(W*.9, 3.5))
    zc = np.geomspace(2.35, 60, 80); a.semilogy(z, T, color=OXIDO, lw=1.7); a.set(xlim=(-.12, 2.45), ylim=(3e3, 2e5), xlabel=r'Altura sobre $\tau_{500}=1$ (Mm)', ylabel='Temperatura (K)'); b = a.twinx(); b.semilogy(z, rho, color=AZUL, lw=1.4); b.semilogy(z, ne*mp, color=AZUL, lw=1.1, ls='--'); b.set_ylabel(r'$\rho$ y $m_p n_e$ (kg m$^{-3}$)', color=AZUL); a.yaxis.label.set_color(OXIDO); a.tick_params(right=False); b.tick_params(axis='y', colors=AZUL)
    i = np.argmin(T); a.annotate(f'mínimo de temperatura\n{T[i]:.0f} K', (z[i], T[i]), (z[i]+.12, 3350), fontsize=8, arrowprops=dict(arrowstyle='-', lw=.6)); 
    for x0, x1, t, q in ((-.12, .5, 'fotosfera', ORO), (.5, z[np.argmin(abs(T-1e4))], 'cromosfera', OXIDO), (z[np.argmin(abs(T-1e4))], 2.45, 'RT', AZUL)): a.axvspan(x0, x1, color=q, alpha=.07, lw=0); a.text((x0+x1)/2 if t != 'fotosfera' else .36, 1.35e5, t, ha='center', fontsize=8.5)
    a.text(1.22, 8.6e3, r'$T$', color=OXIDO, fontsize=11); b.text(1.0, 5e-9*1.8, r'$\rho$', color=AZUL, fontsize=11); b.text(.10, 1.2e-9, r'$m_p n_e$', color=AZUL, fontsize=10); print('zmin', z[i], T[i], 'zTR', z[0]); guarda(fig, 'atmosfera_falc')
@figura
def limbo():                                  # el corte vertical del disco queda a la izquierda y el observador, a la derecha
    fig = plt.figure(figsize=(W, 3.0)); a = fig.add_axes([0, 0, .53, 1]); a.set(xlim=(-.55, 5.85), ylim=(-2.9, 2.75)); a.set_aspect('equal'); a.axis('off'); X, R, t = .0, 2.35, .4; q = np.linspace(-np.pi/2, np.pi/2, 200)
    for k in range(12): r = R-t*k/12; a.fill(np.r_[X+r*np.cos(q), X], np.r_[r*np.sin(q), 0], color=SOLCM(.55+.035*k), lw=0)
    a.plot(X+R*np.cos(q), R*np.sin(q), color=OXIDO, lw=1); a.plot(X+(R-t)*np.cos(q), (R-t)*np.sin(q), color=TINTA, lw=.8, ls='--')
    for y, ec, L, n in ((-.0, AZUL, t, r'$\mu=1$'), (1.95, OXIDO, t, r'$\mu<1$')):
        xs = X+np.sqrt(R**2-y**2); a.plot([xs, 4.25], [y, y], color=ec, lw=1.2); flecha(a, (xs+.1, y), (4.25, y), color=ec, lw=1.2); a.plot([xs-L, xs], [y, y], color=ec, lw=3.5, solid_capstyle='butt'); a.text(4.2, y+.12, n, fontsize=9, color=ec, ha='right')
    y = 1.95; xs = X+np.sqrt(R**2-y**2); nn = np.array([xs-X, y])/R; a.plot([xs, xs+nn[0]*.95], [y, y+nn[1]*.95], color=TINTA, lw=.8, ls=':'); a.add_patch(Arc((xs, y), 1.1, 1.1, theta1=0, theta2=np.degrees(np.arctan2(nn[1], nn[0])), lw=.8)); a.text(xs+.5, y+.36, r'$\theta$', fontsize=9); a.text(.0, -2.7, r'Trazo grueso: camino $\Delta\tau=1$ desde la superficie', fontsize=8); a.text(.86, -.55, 'capas profundas,\nmás calientes', fontsize=7.5, color='#000000', ha='center'); a.text(-.5, 2.5, '(a)', fontweight='bold')
    b = fig.add_axes([.63, .155, .36, .8]); z, T, ne, nH, rho, vt, m = falc(); k0 = Hmenos(T, ne, nH); mu = np.linspace(.05, 1, 60)
    b.plot(mu, .4+.6*mu, color=TINTA, ls='--', lw=1.1, label='Eddington gris')
    for l, q in ((450e-9, AZUL), (650e-9, ORO), (850e-9, OXIDO)): # gris: T^4 = 3/4 Teff^4 (tau+2/3), S=B_lambda
        x = np.linspace(0, 40, 8000); S = Bnu((.75*5772**4*(x+2/3))**.25, l); I = np.array([np.trapezoid(S*np.exp(-x/u)/u, x) for u in mu]); b.plot(mu, I/I[-1], color=q, label=f'{l*1e9:.0f} nm')
    b.set(xlabel=r'$\mu=\cos\theta$', ylabel=r'$I(\mu)/I(1)$', xlim=(0, 1), ylim=(0, 1.04)); b.legend(fontsize=7.5, loc='lower right'); letra(b, 'b'); guarda(fig, 'limbo')
@figura
def geometria_rte():
    fig, ax = lienzo(W*.8, 2.7, (0, 10)); ax.set_ylim(0, 5.2)
    for i in range(24): ax.add_patch(Rectangle((.4, .3+i*.15), 7.3, .15, fc=SOLCM(.93-.028*i), ec='none', alpha=.35+.02*(24-i)))
    ax.plot([.4, 7.7], [3.9, 3.9], color=TINTA, lw=1.1); ax.text(.5, 4.0, r'superficie:  $\tau_\nu=0$', fontsize=8.5); ax.plot([.4, 7.7], [1.7, 1.7], color=TINTA, lw=.8, ls='--'); ax.text(.5, 1.8, r'$\tau_\nu$', fontsize=9); ax.plot([.4, 7.7], [1.25, 1.25], color=TINTA, lw=.8, ls='--'); ax.text(.5, .92, r'$\tau_\nu+d\tau_\nu$', fontsize=9)
    flecha(ax, (3.2, .8), (3.2, 4.95), lw=.9); ax.text(3.32, 4.75, 'normal, $z$', fontsize=8.5); th = np.radians(38); p = np.array([3.2, 1.25]); u = np.array([np.sin(th), np.cos(th)]); flecha(ax, p, p+u*4.4, color=OXIDO, lw=1.8, ms=12); ax.text(*(p+u*4.35+[.12, -.12]), r'$I_\nu(0,\mu)$', color=OXIDO, fontsize=10); ax.add_patch(Arc(p, 2.1, 2.1, theta1=52, theta2=90, lw=.9)); ax.text(3.45, 2.42, r'$\theta$', fontsize=10); a, b = p, p+u*.45/np.cos(th); ax.plot([a[0], b[0]], [a[1], b[1]], color=AZUL, lw=4, solid_capstyle='butt', zorder=7); ax.text(3.75, 1.38, r'$ds=-dz_\tau/\mu$', fontsize=8.5, color=AZUL) if 0 else ax.text(3.72, 1.38, r'$ds=dz/\mu$', fontsize=8.5, color=AZUL)
    flecha(ax, (8.5, 3.9), (8.5, .4), lw=.9); ax.text(8.65, 2.1, 'profundidad\nóptica crece\nhacia adentro:\n'+r'$d\tau_\nu=-\chi_\nu\,dz$', fontsize=8.5, va='center'); guarda(fig, 'geometria_rte')
@figura
def contribucion():
    z, T, ne, nH, rho, vt, m = falc(); k = Hmenos(T, ne, nH); s = z < 1.0e6+np.interp(1, np.r_[0, np.cumsum(-np.diff(z)*.5*(k[1:]+k[:-1]))], z); zz = np.linspace(z.min(), z.max()-2e5, 6000)[::-1]; f = lambda y: np.exp(np.interp(-zz, -z, np.log(y))); TT, kc = f(T), f(k); th = 5040/TT; chi = 4.3; w = kc*3e3*10**(-(th-5040/5000)*(chi-4.0))*(f(rho)/2e-4)**.15
    fig, ax = plt.subplots(1, 2, figsize=(W, 2.75), gridspec_kw=dict(wspace=.25)); lam = np.linspace(-.35, .35, 141); I = []; Zf = []; dz = -np.gradient(zz); z1 = np.interp(1, np.cumsum(kc*dz), zz)
    for i, x in enumerate(lam):
        a = kc*(1+2.2e1*np.exp(-(x/.045)**2)+.6/(1+(x/.05)**2)); tau = np.cumsum(a*dz); S = Bnu(TT, 500e-9); C = S*np.exp(-tau)*a; I.append(np.sum(C*dz)); Zf.append(np.sum(C*zz*dz)/np.sum(C*dz))
        for x0, q, t in ((0, OXIDO, 'núcleo'), (.07, ORO, 'ala, 0.07 Å'), (.35, AZUL, 'continuo')):
            if abs(x-x0) < 1e-3: ax[0].plot((zz-z1)/1e3, C/C.max(), color=q, label=t); ax[0].axvline((np.interp(1, tau, zz)-z1)/1e3, color=q, lw=.7, ls=':')
    ax[0].set(xlabel=r'Altura sobre $\tau_c=1$ (km)', ylabel=r'$C_I(z)$ normalizada', xlim=(-80, 520), ylim=(0, 1.18)); ax[0].legend(fontsize=7.5); letra(ax[0], 'a'); I = np.array(I)/I[-1]; ax[1].plot(lam, I, color=TINTA); ax[1].set(xlabel=r'$\Delta\lambda$ (Å)', ylabel=r'$I/I_c$', ylim=(0, 1.18)); b = ax[1].twinx(); b.plot(lam, (np.array(Zf)-z1)/1e3, color=VERDE, ls='--'); b.set_ylabel('Altura media de formación (km)', color=VERDE); b.tick_params(axis='y', colors=VERDE); ax[1].tick_params(right=False); letra(ax[1], 'b'); print('I0', I.min()); guarda(fig, 'contribucion')
@figura
def nlte_dos_niveles():
    x = np.r_[0, np.geomspace(1e-3, 1e8, 300)]; n = len(x); fig, ax = plt.subplots(1, 2, figsize=(W, 2.65), gridspec_kw=dict(wspace=.28)); mus, wm = np.polynomial.legendre.leggauss(4); mus = .5*(mus+1); wm = .5*wm; v = np.linspace(-5, 5, 41); ph = np.exp(-v**2)/np.sqrt(np.pi); wv = ph*(v[1]-v[0]); wv /= wv.sum()
    L = np.zeros((n, n)) # operador Lambda para perfil Doppler: Feautrier por frecuencia y ángulo
    for p, w1 in zip(ph, wv):
        if w1 < 1e-9: continue
        for mu, w2 in zip(mus, wm):
            t = x*p*np.sqrt(np.pi)/np.sqrt(np.pi)/mu; d = np.diff(t); A = np.zeros((n, n)); 
            for i in range(1, n-1): a = 2/(d[i-1]*(d[i-1]+d[i])); cc = 2/(d[i]*(d[i-1]+d[i])); A[i, i-1] = -a; A[i, i+1] = -cc; A[i, i] = 1+a+cc
            A[0, 0] = 1+2/d[0]+2/d[0]**2; A[0, 1] = -2/d[0]**2; A[-1, -1] = 1; L += w1*w2*np.linalg.inv(A)
    for eps, q in ((1e-1, ORO), (1e-2, OXIDO), (1e-4, AZUL), (1e-6, TINTA)): S = np.linalg.solve(np.eye(n)-(1-eps)*L, eps*np.ones(n)); ax[0].loglog(x[1:], S[1:], color=q, label=fr'$\epsilon=10^{{{int(np.log10(eps))}}}$'); print(eps, S[0]/np.sqrt(eps)); ax[0].plot(1.2e-3, np.sqrt(eps), '<', color=q, ms=5)
    ax[0].set(xlabel=r'Profundidad óptica media de la línea $\bar\tau$', ylabel=r'$S/B$', xlim=(1e-3, 1e7), ylim=(6e-4, 2)); ax[0].legend(fontsize=7.5, loc='lower right'); letra(ax[0], 'a')
    u = np.linspace(-6, 6, 400)
    for a, q in ((0, TINTA), (.05, AZUL), (.3, OXIDO)): H = wofz(u+1j*a).real; ax[1].semilogy(u, H, color=q, label=fr'$a={a:g}$')
    ax[1].set(xlabel=r'$u=(\nu-\nu_0)/\Delta\nu_D$', ylabel=r'$H(a,u)$', ylim=(1e-5, 2), xlim=(-6, 6)); ax[1].legend(fontsize=7.5, loc='upper right'); letra(ax[1], 'b'); guarda(fig, 'nlte_dos_niveles')
@figura
def curva_crecimiento():
    fig, ax = plt.subplots(1, 2, figsize=(W, 2.6), gridspec_kw=dict(wspace=.28)); u = np.linspace(-60, 60, 12001); H = wofz(u+1j*.02).real; B0, B1 = 1, 1.5; e_ = np.geomspace(.03, 1e5, 60); ul = np.r_[np.linspace(0, 60, 12001), np.geomspace(60.01, 1e6, 20000)]; Hl = wofz(ul+1j*.02).real; WW = lambda x: 2*np.trapezoid(1-(B0+B1/(1+x*Hl))/(B0+B1), ul); Wq = [WW(x) for x in e_]; ax[1].loglog(e_, Wq, color=TINTA)
    for x, q in ((.3, VERDE), (1, AZUL), (10, ORO), (100, OXIDO), (3e3, VIOLETA)): I = (B0+B1/(1+x*H))/(B0+B1); ax[0].plot(u, I, color=q, label=fr'$\eta_0={x:g}$'); ax[1].plot(x, WW(x), 'o', color=q)
    ax[0].set(xlim=(-10, 10), ylim=(.3, 1.03), xlabel=r'$u$', ylabel=r'$I/I_c$'); ax[0].legend(fontsize=6.5, loc='lower right', bbox_to_anchor=(1.03, -.02), handlelength=1.2, labelspacing=.25); letra(ax[0], 'a', y=.3); ax[1].set(xlabel=r'$\eta_0$ (razón línea–continuo)', ylabel=r'Anchura equivalente / $\Delta\lambda_D$'); ax[1].text(.17, .07, r'$\propto\eta_0$', fontsize=9); ax[1].text(20, 1.3, r'$\propto\sqrt{\ln\eta_0}$', fontsize=9); ax[1].text(6e3, 8, r'$\propto\sqrt{\eta_0}$', fontsize=9); letra(ax[1], 'b'); guarda(fig, 'curva_crecimiento')
def ME(lam, B, inc, az, l0=6302.4936, g=2.5, dl=.03, a=.1, eta0=12, S0=.25, S1=.75, v=0):
    dB = 4.67e-13*g*l0**2*B; u0 = (lam-l0-l0*v/c*1e3)/dl; F = lambda s: wofz(u0-s*dB/dl+1j*a)/np.sqrt(np.pi); p, r, b = F(0), F(1), F(-1); s2, ci = np.sin(inc)**2, np.cos(inc); e_ = eta0
    hI = 1+.5*e_*(p.real*s2+.5*(b.real+r.real)*(1+ci**2)); hq = .5*e_*(p.real-.5*(b.real+r.real))*s2; hV = .5*e_*(r.real-b.real)*ci; rq = .5*e_*(p.imag-.5*(b.imag+r.imag))*s2; rV = .5*e_*(r.imag-b.imag)*ci
    hQ, hU, rQ, rU = hq*np.cos(2*az), hq*np.sin(2*az), rq*np.cos(2*az), rq*np.sin(2*az); T = hQ*rQ+hU*rU+hV*rV; De = hI**2*(hI**2-hQ**2-hU**2-hV**2+rQ**2+rU**2+rV**2)-T**2
    I = S0+S1/De*hI*(hI**2+rQ**2+rU**2+rV**2); Q = -S1/De*(hI**2*hQ+hI*(hV*rU-hU*rV)+rQ*T); U = -S1/De*(hI**2*hU+hI*(hQ*rV-hV*rQ)+rU*T); V = -S1/De*(hI**2*hV+hI*(hU*rQ-hQ*rU)+rV*T); return np.array([I, Q, U, V])
@figura
def stokes_me():
    lam = np.linspace(6301.9, 6303.1, 500); x = lam-6302.4936; fig, ax = plt.subplots(2, 2, figsize=(W, 4.0), sharex=True, gridspec_kw=dict(wspace=.27, hspace=.1))
    for B, i, az, q, t in ((200, 45, 20, VERDE, '200 G, 45°'), (1200, 45, 20, AZUL, '1200 G, 45°'), (2800, 20, 20, OXIDO, '2800 G, 20°'), (2800, 80, 20, ORO, '2800 G, 80°')):
        S = ME(lam, B, np.radians(i), np.radians(az))
        for k, y in zip(ax.ravel(), S): k.plot(x, y*(1 if k is ax[0, 0] else 100), color=q, lw=1.2, label=t)
    for k, n, s in zip(ax.ravel(), ('$I/I_c$', '$Q/I_c$ (%)', '$U/I_c$ (%)', '$V/I_c$ (%)'), 'abcd'): k.set_ylabel(n); letra(k, s); k.set_xlim(-.6, .6)
    ax[0, 0].legend(fontsize=7, loc='lower right', bbox_to_anchor=(1.03, -.02), handlelength=.9, labelspacing=.2); [k.set_xlabel(r'$\lambda-6302.49$ (Å)') for k in ax[1]]; guarda(fig, 'stokes_me')
@figura
def campo_debil():
    lam = np.linspace(6302.2, 6302.8, 601); C = 4.67e-13*2.5*6302.4936**2; Bs = np.geomspace(20, 4000, 40); E = []; fig, ax = plt.subplots(1, 2, figsize=(W, 2.6), gridspec_kw=dict(wspace=.3))
    for B in Bs: I, Q, U, V = ME(lam, B, 0, 0); d = np.gradient(I, lam); E.append(-np.sum(V*d)/np.sum(d*d)/C)
    ax[1].loglog(Bs, E, color=OXIDO, label='estimado por campo débil'); ax[1].loglog(Bs, Bs, color=GRIS, ls='--', lw=1, label='identidad'); ax[1].set(xlabel=r'$B_\parallel$ verdadero (G)', ylabel=r'$B_\parallel$ inferido (G)'); ax[1].legend(fontsize=7.5, loc='upper left', bbox_to_anchor=(0, .9)); letra(ax[1], 'b'); print(np.interp([500, 1000, 2000], Bs, np.array(E)))
    for B, q in ((300, AZUL), (1500, OXIDO)): I, Q, U, V = ME(lam, B, 0, 0); ax[0].plot(lam-6302.4936, V*100, color=q, label=f'{B} G'); ax[0].plot(lam-6302.4936, -C*B*np.gradient(I, lam)*100, color=q, ls=':', lw=1.3)
    ax[0].set(xlabel=r'$\Delta\lambda$ (Å)', ylabel=r'$V/I_c$ (%)', xlim=(-.3, .3)); ax[0].legend(fontsize=7.5); letra(ax[0], 'a'); guarda(fig, 'campo_debil')
@figura
def poincare():
    fig = plt.figure(figsize=(W*.55, 3.1)); ax = fig.add_axes([0, 0, 1, 1]); ax.set_aspect('equal'); ax.axis('off'); az, el = np.radians(28), np.radians(18); ux = np.array([-np.sin(az), np.cos(az), 0]); uy = np.array([-np.cos(az)*np.sin(el), -np.sin(az)*np.sin(el), np.cos(el)]); vw = np.array([np.cos(az)*np.cos(el), np.sin(az)*np.cos(el), np.sin(el)]); P = lambda v: (np.dot(v, ux), np.dot(v, uy))
    n = 300; g = np.linspace(-1, 1, 2*n); X, Y = np.meshgrid(g, g); q = X**2+Y**2; Z = np.sqrt(np.clip(1-q, 0, 1)); s = np.clip(-.45*X+.55*Y+.7*Z, 0, 1); im = np.ones((2*n, 2*n, 4)); im[..., :3] = np.array([.88, .92, .96])*(.72+.3*s[..., None]); im[..., 3] = .85*np.clip((1-np.sqrt(q))*n/2, 0, 1); ax.imshow(np.clip(im, 0, 1), extent=(-1, 1, -1, 1), origin='lower', zorder=1); t = np.linspace(0, 2*np.pi, 400)
    def cur(f, **k):
        v = np.array([f(a) for a in t]); xy = np.c_[v@ux, v@uy]; d = v@vw; F = np.where(d[:, None] >= 0, xy, np.nan); Bk = np.where(d[:, None] < 0, xy, np.nan); ax.plot(*F.T, zorder=3, **k); ax.plot(*Bk.T, zorder=2, ls=':', color=k.get('color'), lw=.7)
    for b in (-60, -30, 0, 30, 60): cur(lambda a: np.array([np.cos(np.radians(b))*np.cos(a), np.cos(np.radians(b))*np.sin(a), np.sin(np.radians(b))]), color=TINTA if b == 0 else '#4e6af6', lw=1.2 if b == 0 else .5)
    for l in range(0, 180, 30): cur(lambda a: np.array([np.cos(a)*np.cos(np.radians(l)), np.cos(a)*np.sin(np.radians(l)), np.sin(a)]), color='#4e6af6', lw=.5)
    for v, tx, d in (((1, 0, 0), '$Q/I$', (-.08, -.1)), ((0, 1, 0), '$U/I$', (.08, 0)), ((0, 0, 1), '$V/I$', (.13, .02))): a, b = P(np.array(v)*1.42); flecha(ax, P(np.array(v)*0), (a, b), lw=1); ax.text(a+d[0], b+d[1], tx, ha='center', va='center', fontsize=10)
    ps, ch = np.radians(62), np.radians(38); v = np.array([np.cos(ch)*np.cos(ps), np.cos(ch)*np.sin(ps), np.sin(ch)]); flecha(ax, (0, 0), P(v), color=OXIDO, lw=1.8); ax.text(P(v)[0]+.03, P(v)[1]+.07, r'$\mathbf{s}$', color=OXIDO, fontsize=12); f = v*[1, 1, 0]; ax.plot(*zip(P(f), P(v)), color=OXIDO, lw=.8, ls='--', zorder=5); ax.plot(*zip((0, 0), P(f)), color=OXIDO, lw=.8, ls='--', zorder=5); a_ = np.linspace(0, ps, 40); ax.plot(*np.array([P(.42*np.array([np.cos(k), np.sin(k), 0])) for k in a_]).T, color=OXIDO, lw=.9, zorder=5); ax.text(-.03, -.27, r'$2\chi$', fontsize=9, color=OXIDO); a_ = np.linspace(0, ch, 30); fh = f/np.linalg.norm(f); ax.plot(*np.array([P(.5*(np.cos(k)*fh+np.sin(k)*np.array([0, 0, 1]))) for k in a_]).T, color=OXIDO, lw=.9, zorder=5); ax.text(.36, .16, r'$2\beta$', fontsize=9, color=OXIDO)
    ax.set(xlim=(-1.35, 1.6), ylim=(-1.12, 1.52)); guarda(fig, 'poincare')
@figura
def zeeman():
    fig = plt.figure(figsize=(W, 2.9)); a = fig.add_axes([0, 0, .5, 1]); a.set(xlim=(0, 10), ylim=(0, 9)); a.axis('off'); a.plot([.6, 2.6], [7, 7], color=TINTA, lw=1.4); a.plot([.6, 2.6], [1.6, 1.6], color=TINTA, lw=1.4); a.text(.5, 7.25, r'$J=1$', fontsize=9); a.text(.5, 1.05, r'$J=0$', fontsize=9); a.text(1.6, 8.4, r'$B=0$', ha='center'); a.text(6, 8.7, r'$B\neq0$', ha='center')
    for m, q in ((1, AZUL), (0, TINTA), (-1, OXIDO)): y = 7+m*.95; a.plot([2.6, 3.6], [7, y], color=GRIS, lw=.6, ls=':'); a.plot([3.6, 8.4], [y, y], color=q, lw=1.4); a.text(8.55, y, fr'$m={m:+d}$' if m else r'$m=0$', va='center', fontsize=8.5); x = 6-1.4*m*-1; flecha(a, (x, y), (x, 1.65), color=q, lw=1.2)
    a.plot([2.6, 8.4], [1.6, 1.6], color=TINTA, lw=1.4); a.text(8.55, 1.6, r'$m=0$', va='center', fontsize=8.5); a.text(4.45, 3.6, r'$\sigma_r$', color=OXIDO, ha='right', fontsize=10); a.text(6.12, 3.6, r'$\pi$', fontsize=10); a.text(7.55, 3.6, r'$\sigma_b$', color=AZUL, fontsize=10); flecha(a, (1.6, 6.95), (1.6, 1.65), lw=1.2); a.annotate('', (3.35, 7.95), (3.35, 7), arrowprops=dict(arrowstyle='<->', lw=.7)); a.text(3.2, 7.75, r'$g\mu_BB$', ha='right', fontsize=8); a.text(0, 9, '(a)', fontweight='bold', va='top')
    lam = np.linspace(-.35, .35, 600); 
    for k, (t, ps, s) in enumerate((('Longitudinal', 0, 'b'), ('Transversal', 90, 'c'))):
        b = fig.add_axes([.56+.23*k, .18, .2, .72]); S = ME(lam+6302.4936, 2500, np.radians(ps), 0); b.plot(lam, S[0], color=TINTA); y = S[3] if k == 0 else S[1]; b.plot(lam, .5*y+(.15), color=OXIDO); b.axhline(.15, color=GRISC, lw=.6); b.set(ylim=(-.2, 1.08), yticks=[], xlabel=r'$\Delta\lambda$ (Å)', xlim=(-.35, .35)); b.set_title(f'({s}) {t}', fontsize=8.5); b.text(.32, .9, '$I$', ha='right'); b.text(.32, .2, '$V$' if k == 0 else '$Q$', color=OXIDO, ha='right')
    guarda(fig, 'zeeman')
@figura
def hanle():
    x = np.geomspace(.01, 100, 200); fig, ax = plt.subplots(1, 2, figsize=(W, 2.55), gridspec_kw=dict(wspace=.28)); H = x
    ax[0].semilogx(x, 1/(1+4*H**2*1)**.5, color=OXIDO, label=r'$B$ sobre la visual: $P/P_0$'); ax[0].semilogx(x, 1-.4*(H**2/(1+H**2)+4*H**2/(1+4*H**2)), color=AZUL, label='campo isótropo microturbulento'); ax[0].axhline(.2, color=AZUL, lw=.7, ls=':'); ax[0].set(xlabel=r'$B/B_H$', ylabel='Polarización relativa', ylim=(0, 1.08)); ax[0].legend(fontsize=7, loc='lower left', bbox_to_anchor=(-.02, 1.0), handlelength=1.2); ax[1].semilogx(x, np.degrees(.5*np.arctan(2*H)), color=OXIDO); ax[1].set(xlabel=r'$B/B_H$', ylabel='Rotación del plano (°)', ylim=(0, 48)); ax[1].axhline(45, color=GRIS, lw=.7, ls=':'); letra(ax[0], 'a'); letra(ax[1], 'b'); guarda(fig, 'hanle')
def pantalla(N, D_r0, rng, L):  # pantalla de Kolmogórov por FFT con subarmónicos; L: lado en diámetros
    f = np.fft.fftfreq(N, L/N); fx, fy = np.meshgrid(f, f); fr = np.hypot(fx, fy); fr[0, 0] = 1; A = np.sqrt(.023)*D_r0**(5/6)*fr**(-11/6)/L; A[0, 0] = 0; p = (np.fft.ifft2(A*(rng.normal(size=(N, N))+1j*rng.normal(size=(N, N))))*N*N).real; y, x = np.mgrid[:N, :N]*L/N
    for k in (1, 2, 3):
        for i in (-1, 0, 1):
            for j in (-1, 0, 1):
                if i or j: ff = 1/(L*3**k); q = np.hypot(i, j)*ff; a = np.sqrt(.023)*D_r0**(5/6)*q**(-11/6)*ff*(rng.normal()+1j*rng.normal()); p += (a*np.exp(2j*np.pi*ff*(i*x+j*y))).real
    return p
@figura
def seeing_ao():
    N = 256; L = 4.; rng = np.random.default_rng(4); y, x = np.mgrid[-N//2:N//2, -N//2:N//2]*L/N; pu = (np.hypot(x, y) <= .5).astype(float); psf = lambda p: np.abs(np.fft.fftshift(np.fft.fft2(pu*np.exp(1j*p))))**2; P0 = psf(0*x); mx = P0.max(); r = np.hypot(x, y)*2; th = np.arctan2(y, x)
    from math import factorial as f_
    Z = []
    for n_ in range(1, 9):
        for m_ in range(-n_, n_+1, 2):
            R = sum((-1)**k*f_(n_-k)/(f_(k)*f_((n_+abs(m_))//2-k)*f_((n_-abs(m_))//2-k))*r**(n_-2*k) for k in range((n_-abs(m_))//2+1)); Z.append((R*(np.cos(m_*th) if m_ >= 0 else np.sin(-m_*th)))[pu > 0])
    Z = np.array(Z).T; Zi = np.linalg.pinv(Z); D = 12; one = psf(pantalla(N, D, rng, L)); LE = 0; AO = 0
    for i in range(120):
        p = pantalla(N, D, rng, L); LE = LE+psf(p); v = p[pu > 0]; v = v-v.mean(); q = np.zeros_like(p); q[pu > 0] = v-Z@(Zi@v); AO = AO+psf(q)
    LE /= 120*mx; AO /= 120*mx; one /= mx; P0 /= mx; fig = plt.figure(figsize=(W, 3.55)); s = 40; c0 = N//2; u = np.arange(-s, s+1)/L
    for i, (im, t) in enumerate(((P0, 'Difracción'), (one, 'Exposición corta'), (LE, 'Exposición larga'), (AO, 'AO: 44 modos'))): a = fig.add_axes([.245*i+.005, .5, .235, .43]); a.imshow(im[c0-s:c0+s+1, c0-s:c0+s+1]/im.max(), cmap='inferno', norm=PowerNorm(.45), origin='lower', extent=(-10, 10, -10, 10)); a.set(xticks=[], yticks=[]); a.set_title(f'({"abcd"[i]}) {t}', fontsize=8.5, pad=3); a.text(.05, .06, f'S = {im.max():.2f}' if i != 1 else f'máx. {im.max():.2f}', transform=a.transAxes, color='w', fontsize=8)
    b = fig.add_axes([.09, .115, .86, .315]); b.semilogy(u, P0[c0, c0-s:c0+s+1], color=GRIS, lw=1, label='difracción'); b.semilogy(u, LE[c0, c0-s:c0+s+1], color=OXIDO, label='exposición larga'); b.semilogy(u, AO[c0, c0-s:c0+s+1], color=AZUL, label='con óptica adaptativa'); b.set(ylim=(3e-5, 1.5), xlim=(-10, 10), xlabel=r'Ángulo ($\lambda/D$)', ylabel='PSF'); b.legend(fontsize=7.5, loc='upper right'); letra(b, 'e'); print('S', LE.max(), AO.max(), np.exp(-.2944*44**(-np.sqrt(3)/2)*D**(5/3))); guarda(fig, 'seeing_ao')
@figura
def resolucion():
    D = np.linspace(.2, 5, 200); fig, ax = plt.subplots(figsize=(W*.86, 3.2)); Mm = 725
    for l, q in ((430, AZUL), (500, VERDE), (854, ORO), (1565, OXIDO)): t = 1.22*l*1e-9/D*206265; ax.loglog(D, t*Mm, color=q); ax.text(5.1, t[-1]*Mm*(1.05 if l == 500 else .95 if l == 430 else 1), f'{l} nm', color=q, va='center', fontsize=8)
    for n, d, dy in (('Hinode/SOT 0.5 m', .5, 0), ('SST 1 m', .97, 0), ('GREGOR 1.5 m', 1.45, .0), ('GST 1.6 m', 1.6, 0), ('DKIST 4 m', 4, 0), ('EST 4.2 m', 4.2, 0)): ax.axvline(d, color=GRISC, lw=.8, zorder=0); ax.text(d*(1.02 if n[:2] in ('GS', 'ES', 'Hi', 'SS') else .985), 160 if d >= 4 else 13, n, rotation=90, fontsize=6.6, va='bottom', ha='left' if n[:2] in ('GS', 'ES', 'Hi', 'SS') else 'right', color=GRIS)
    ax.axhspan(95, 145, color=ORO, alpha=.15, lw=0); ax.text(.21, 117, 'escala de altura y\ncamino libre medio', fontsize=6.4, linespacing=1.0, va='center'); r0 = .1; ax.axhline(.98*500e-9/r0*206265*Mm, color=TINTA, ls='--', lw=1); ax.text(.98, 790, r'seeing sin corregir, $r_0=10$ cm (500 nm)', fontsize=7.8)
    s = ax.secondary_yaxis('right', functions=(lambda x: x/Mm, lambda x: x*Mm)); ax.set(xlim=(.2, 7.6), ylim=(12, 1100), xlabel='Diámetro de la apertura (m)', ylabel='Resolución en la fotosfera (km)'); s.set_ylabel('Resolución angular (")'); ax.tick_params(right=False); ax.set_xticks([.2, .5, 1, 2, 4], ['0.2', '0.5', '1', '2', '4']); ax.set_yticks([20, 50, 100, 200, 500, 1000], ['20', '50', '100', '200', '500', '1000']); s.set_yticks([.03, .1, .3, 1], ['0.03', '0.1', '0.3', '1']); ax.minorticks_off(); guarda(fig, 'resolucion')
@figura
def thomson():
    fig, ax = plt.subplots(1, 2, figsize=(W, 2.7), gridspec_kw=dict(wspace=.3)); r = np.linspace(1.01, 30, 400); u = .63; Om = np.arcsin(1/r); s, co = np.sin(Om), np.cos(Om); ln = np.log((1+s)/co); A = co*s**2; B = -.125*(1-3*s**2-co**2/s*(1+3*s**2)*ln); C = 4/3-co-co**3/3; Dd = .125*(5+s**2-co**2/s*(5-s**2)*ln); 
    ch = np.radians(np.linspace(-80, 80, 300))
    for rho_, q in ((3, OXIDO), (10, ORO), (60, AZUL)):
        rr = rho_/np.cos(ch); f = lambda x: np.interp(x, r, 0*r)
        O = np.arcsin(1/rr); s, co = np.sin(O), np.cos(O); ln = np.log((1+s)/co); A = co*s**2; B = -.125*(1-3*s**2-co**2/s*(1+3*s**2)*ln); C = 4/3-co-co**3/3; Dd = .125*(5+s**2-co**2/s*(5-s**2)*ln); K = (1-u)*C+u*Dd; pol = np.cos(ch)**2*((1-u)*A+u*B); tot = 2*K-pol; ax[0].plot(np.degrees(ch), tot/tot[150], color=q, label=fr'$\rho={rho_}\,R_\odot$'); ax[1].plot(np.degrees(ch), pol/tot, color=q)
    ax[0].set(xlabel=r'Ángulo fuera del plano del cielo (°)', ylabel='Brillo por electrón (relativo)', ylim=(0, 1.08)); ax[0].legend(fontsize=7.5, loc='lower center'); ax[1].set(xlabel='Ángulo fuera del plano del cielo (°)', ylabel='Grado de polarización', ylim=(0, 1.08)); letra(ax[0], 'a'); letra(ax[1], 'b'); guarda(fig, 'thomson')
@figura
def doppler_perfil():
    v = np.linspace(-250, 250, 400); fig, ax = plt.subplots(1, 2, figsize=(W, 2.6), gridspec_kw=dict(wspace=.27)); g = lambda a, v0, w: a*np.exp(-(v-v0)**2/w**2); w0 = np.sqrt(2*kB*1.6e6/(55.845*1.6605e-27))/1e3; wi = 33; rng = np.random.default_rng(2)
    T = np.hypot(np.hypot(w0, 25), wi); y = g(1, 0, T); z = g(1, 0, T)+g(.18, -120, T*1.1); o = rng.poisson(900*(z+.06))/900-.06; ax[0].plot(v, z, color=TINTA, label='suma'); ax[0].plot(v, y, color=AZUL, ls='--', label='componente en reposo'); ax[0].fill_between(v, g(.18, -120, T*1.1), color=OXIDO, alpha=.35, lw=0, label='corriente ascendente'); ax[0].plot(v[::7], o[::7], '.', color=GRIS, ms=3); cg = np.trapezoid(v*z, v)/np.trapezoid(z, v); ax[0].axvline(cg, color=ORO, lw=1); ax[0].text(cg-6, 1.02, f'centroide {cg:.0f} km/s', fontsize=7.5, ha='right', color='#900090'); ax[0].set(xlabel=r'Velocidad (km s$^{-1}$)', ylabel='Intensidad relativa', ylim=(0, 1.62)); ax[0].legend(fontsize=7, loc='upper right', handlelength=1.2); letra(ax[0], 'a')
    TT = np.geomspace(1e4, 2e7, 100)
    for n, m_, q in (('H', 1.008, OXIDO), ('He', 4.003, ORO), ('O', 15.999, VERDE), ('Fe', 55.845, AZUL)): ax[1].loglog(TT, np.sqrt(2*kB*TT/m_/1.6605e-27)/1e3, color=q, label=n)
    ax[1].set(xlabel='Temperatura (K)', ylabel=r'$v_{\rm th}$ (km s$^{-1}$)'); ax[1].legend(fontsize=7.5); letra(ax[1], 'b', x=.9, y=.12); print(w0, cg); guarda(fig, 'doppler_perfil')
if __name__ == '__main__': main()
