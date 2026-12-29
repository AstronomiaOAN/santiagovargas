"""Caps. 1, 7 y 8: escalas, estructura interna, neutrinos y heliosismología (cálculos propios sobre el modelo BS05)."""
from estilo import *
from scipy.integrate import quad, cumulative_trapezoid, solve_ivp
from scipy.interpolate import interp1d, PchipInterpolator
from scipy.ndimage import gaussian_filter1d as gf
def modelo():
    d = np.loadtxt(DATOS+'/bs05.dat'); _, i = np.unique(d[:, 1], return_index=True); d = d[i]; r = np.linspace(d[0, 1], d[-1, 1], 3000)
    f = lambda j, l=False: (np.exp(PchipInterpolator(d[:, 1], np.log(d[:, j]))(r)) if l else PchipInterpolator(d[:, 1], d[:, j])(r))
    return dict(m=f(0), r=r, T=f(2, 1), rho=f(3, 1)*1e3, P=f(4, 1)*.1, L=f(5), X=f(6), Y=f(7), He3=f(8))
def deriv(M):
    lP = np.log(M['P']); na = gf(np.gradient(np.log(M['T']), M['r']), 6)/gf(np.gradient(lP, M['r']), 6); return na
@figura
def escalas_tiempo():
    td = np.sqrt(Rs**3/G/Ms); a = 3.156e7; it = [('Oscilaciones de 5 min', 300), ('Vida de un gránulo', 480), (r'$t_{\rm din}=(R^3/GM)^{1/2}$', td), ('Supergranulación', 1.7*86400), ('Rotación (ecuador)', 24.5*86400), ('Ciclo de actividad', 11*a), (r'Difusión de fotones', 1.7e5*a), (r'$t_{\rm KH}=GM^2/RL$', G*Ms**2/Rs/Ls), ('Edad del Sol', 4.57e9*a), (r'$t_{\rm nuc}$', 7e-4*Ms*c**2/Ls)]
    fig, ax = plt.subplots(figsize=(W*.92, 2.7)); cl = [AZUL]*3+[VERDE]*3+[ORO]*2+[OXIDO]*2
    for i, ((n, t), q) in enumerate(zip(it, cl)):
        y = i; ax.plot([60, t], [y, y], color=GRISCC, lw=4, solid_capstyle='butt'); ax.plot(t, y, 'o', color=q, ms=6); ax.text(t*2.2, y, n, va='center', fontsize=8.3)
    ax.set(xscale='log', xlim=(60, 1e22), ylim=(-.7, 9.7), yticks=[], xlabel='Tiempo (s)'); ax.invert_yaxis(); s = ax.secondary_xaxis('top', functions=(lambda x: x/a, lambda x: x*a)); s.set_xlabel('Tiempo (años)'); ax.tick_params(top=False)
    ax.set_xticks([1e2, 1e5, 1e8, 1e11, 1e14, 1e17]); s.set_xticks([1e-6, 1e-3, 1, 1e3, 1e6, 1e9]); print(td, G*Ms**2/Rs/Ls/a/1e6, 7e-4*Ms*c**2/Ls/a/1e9); guarda(fig, 'escalas_tiempo')
@figura
def modelo_solar():
    M = modelo(); r = M['r']; fig, ax = plt.subplots(2, 2, figsize=(W, 4.5), sharex=True, gridspec_kw=dict(wspace=.27, hspace=.08)); a, b, q, k = ax.ravel()
    a.plot(r, M['T']/1e6, color=OXIDO); a.set(ylabel=r'$T$ (10$^6$ K)', ylim=(0, 16.5)); b.semilogy(r, M['rho'], color=AZUL); b.set(ylabel=r'$\rho$ (kg m$^{-3}$)')
    q.plot(r, M['L'], color=ORO, label=r'$L(r)/L_\odot$'); q.plot(r, M['m'], color=TINTA, label=r'$m(r)/M_\odot$'); q.set(ylabel='Fracción', ylim=(0, 1.07), xlabel=r'$r/R_\odot$'); q.legend(loc='center right')
    k.plot(r, M['X'], color=AZUL, label='X (hidrógeno)'); k.plot(r, M['Y'], color=OXIDO, label='Y (helio)'); k.plot(r, M['He3']*100, color=VERDE, ls='--', label=r'$^3$He $\times 100$'); k.set(ylabel='Fracción de masa', ylim=(0, .85), xlabel=r'$r/R_\odot$'); k.legend(loc='upper right', bbox_to_anchor=(1, .82), fontsize=7.3)
    for x, s in zip((a, b, q, k), 'abcd'): x.axvspan(0, .25, color=ORO, alpha=.1, lw=0); x.axvspan(.728, 1, color=AZUL, alpha=.07, lw=0); letra(x, s, x={'a': .87, 'b': .87, 'c': .02, 'd': .02}[s]); x.set_xlim(0, 1)
    a.text(.125, 1.2, 'núcleo', ha='center', fontsize=8); a.text(.49, 1.2, 'zona radiativa', ha='center', fontsize=8); a.text(.86, 9.4, 'zona\nconvectiva', ha='center', fontsize=8); guarda(fig, 'modelo_solar')
@figura
def gradientes():
    M = modelo(); r = M['r']; na = deriv(M); m = M['m']*Ms; g = G*m/(r*Rs)**2; kr = 16*np.pi*aR*c*G*m*M['T']**4*na/(3*M['L']*Ls*M['P'])
    fig, ax = plt.subplots(1, 3, figsize=(W, 2.5), gridspec_kw=dict(wspace=.42)); u = (r > .01) & (r < .97); ax[0].plot(r[u], na[u], color=OXIDO, label=r'$\nabla$ del modelo'); ax[0].axhline(.4, color=TINTA, ls='--', lw=1, label=r'$\nabla_{\rm ad}=2/5$'); ax[0].set(ylim=(.1, .5), ylabel=r'$\nabla=d\ln T/d\ln P$'); ax[0].legend(fontsize=7, loc='lower left', bbox_to_anchor=(-.02, .01)); 
    z = (r > .02) & (r < .70); ax[1].semilogy(r[z], kr[z], color=AZUL); ax[1].axhline(.02*(1+.72), color=GRIS, ls=':', lw=1); ax[1].text(.05, .0235, 'Thomson', fontsize=7.5, color=GRIS); ax[1].set(ylabel=r'$\kappa_R$ (m$^2$ kg$^{-1}$)', ylim=(.02, 4))
    dl = gf(np.gradient(np.log(M['rho']), r*Rs), 6); dp = gf(np.gradient(np.log(M['P']), r*Rs), 6); N2 = g*(.6*dp-dl); v = (r > .01) & (r < .72); ax[2].plot(r[v], np.sqrt(np.clip(N2[v], 0, None))/2/np.pi*1e6, color=VERDE); ax[2].set(ylabel=r'$N/2\pi$ ($\mu$Hz)', ylim=(0, 520))
    for x, s in zip(ax, 'abc'): x.set(xlabel=r'$r/R_\odot$', xlim=(0, 1)); x.axvspan(.728, 1, color=AZUL, alpha=.07, lw=0); letra(x, s, x=.03)
    print('kappa .1,.3,.5,.7', np.interp([.1, .3, .5, .7], r, kr), 'Nmax', np.sqrt(N2[v].max())/2/np.pi*1e6); guarda(fig, 'gradientes')
@figura
def estructura_corte():
    M = modelo(); fig, ax = lienzo(W, 4.1, (0, 13)); X0, Y0, R = 4.1, 4.1, 3.75
    n = 700; g = np.linspace(-1, 1, n); x, y = np.meshgrid(g, g); q = np.hypot(x, y); th = np.degrees(np.arctan2(y, x)); T = np.interp(q, M['r'], np.log10(M['T'])); cm = LinearSegmentedColormap.from_list('i', ['#780000', '#d80000', '#ff7800', '#ffd800', '#ffffd0']); im = cm((T-5)/(7.2-5))
    rng = np.random.default_rng(3); from scipy.ndimage import gaussian_filter
    ph = (th % 360)/360; cel = np.sin(34*np.pi*ph)*np.sin(np.pi*np.clip((q-.72)/.28, 0, 1)); im[..., :3] *= (1+.13*cel*(q > .72))[..., None]
    ex = gaussian_filter(rng.normal(size=(n, n)), 2.2); ex /= ex.std(); cie = (th > -62) & (th < 118); sup = np.array([.93, .62, .2]); mu = np.sqrt(np.clip(1-q**2, 0, 1)); pz = sup*(.45+.55*mu)[..., None]*(1+.035*ex)[..., None]
    im[..., :3] = np.where(~cie[..., None], pz, im[..., :3]); im = np.clip(im, 0, 1); im[..., 3] = np.clip((1-q)*n/2, 0, 1); ax.imshow(im, extent=(X0-R, X0+R, Y0-R, Y0+R), origin='lower', zorder=2); ax.set(xlim=(0, 13), ylim=(0, 8.2))
    for a in (-62, 118): ax.plot([X0, X0+R*np.cos(np.radians(a))], [Y0, Y0+R*np.sin(np.radians(a))], color='#000000', lw=.9, zorder=4)
    for rr, l in ((.25, '-'), (.713, '--')): ax.add_patch(Arc((X0, Y0), 2*R*rr, 2*R*rr, theta1=-62, theta2=118, color='#000000', lw=1, ls=l, zorder=4))
    rn = np.random.default_rng(8); p = np.array([X0+.95*np.cos(.5), Y0+.95*np.sin(.5)]); P = [p]
    for i in range(260): 
        an = rn.uniform(0, 2*np.pi); p = p+.13*np.array([np.cos(an), np.sin(an)])+[.006, .003]; d = p-[X0, Y0]
        if .25*R < np.hypot(*d) < .7*R and np.dot(d, [np.cos(np.radians(28)), np.sin(np.radians(28))]) > 0: P.append(p)
        else: p = P[-1]
    P = np.array(P); ax.plot(P[:, 0], P[:, 1], color=TINTA, lw=.45, zorder=5)
    I = [(.0, 28, 7.5, 'Núcleo  (0–0.25 $R_\\odot$)', r'$T_c\simeq1.55\times10^7$ K,  $\rho_c\simeq1.5\times10^5$ kg m$^{-3}$; el 99 % de $L_\odot$'), (.5, 24, 5.75, 'Zona radiativa  (0.25–0.71 $R_\\odot$)', r'Difusión de fotones durante $\sim10^5$ años'), (.713, -2, 4.0, 'Tacoclina  ($\\simeq0.7\\,R_\\odot$)', r'Cizalla entre rotación rígida y diferencial'), (.86, -22, 2.35, 'Zona convectiva  (0.713–1 $R_\\odot$)', r'$T$: de $2.2\times10^6$ K a $\sim6\times10^3$ K; dínamo y mezcla'), (1.0, -42, .75, 'Fotosfera', r'$T_{\rm ef}=5772$ K;  espesor de algunos cientos de km')]
    for rr, a, yt, t, s in I:
        px, py = X0+R*rr*np.cos(np.radians(a)), Y0+R*rr*np.sin(np.radians(a)); ax.plot([px, 8.05, 8.25], [py, yt, yt], color=TINTA, lw=.7, zorder=6); ax.plot(px, py, 'o', ms=3, color=TINTA, zorder=6); ax.text(8.35, yt+.05, t, fontsize=9, fontweight='bold', va='bottom'); ax.text(8.35, yt-.03, s, fontsize=7, va='top', color='#333333')
    guarda(fig, 'estructura_corte')
@figura
def cadena_pp():
    fig, ax = lienzo(W, 4.6, (0, 13)); ax.set_ylim(.2, 9.6)
    def nuc(x, y, p, n, t='', r=.17, dy=-.55):
        tot = p+n; pos = {1: [(0, 0)], 2: [(-.13, 0), (.13, 0)], 3: [(-.14, -.09), (.14, -.09), (0, .15)], 4: [(-.14, -.13), (.14, -.13), (-.14, .14), (.14, .14)]}[tot]; ty = ['p']*p+['n']*n; ty = [ty[i] for i in ([0, 1, 2, 3][:tot] if tot < 4 else [0, 2, 3, 1])]
        for (dx, dyy), k in zip(pos, ty):
            q = OXIDO if k == 'p' else '#949494'
            for f, al in ((1, 1), (.72, .25), (.45, .3)): ax.add_patch(Circle((x+dx-(1-f)*.05, y+dyy+(1-f)*.05), r*f, fc=q if f == 1 else 'white', alpha=al, ec='#3a1008' if (f == 1 and k == 'p') else ('#464646' if f == 1 else 'none'), lw=.5, zorder=6))
        if t: ax.text(x, y+dy, t, ha='center', va='center', fontsize=8)
    for x0 in (2.1, 6.3):
        nuc(x0-.75, 8.3, 1, 0, r'$^1$H', dy=.45); nuc(x0+.75, 8.3, 1, 0, r'$^1$H', dy=.45); flecha(ax, (x0-.62, 8.12), (x0-.1, 7.15)); flecha(ax, (x0+.62, 8.12), (x0+.1, 7.15)); nuc(x0, 6.85, 1, 1, ''); ax.text(x0-.55, 6.85, r'$^2$H', fontsize=8, ha='right', va='center')
        flecha(ax, (x0+.3, 7.15), (x0+1.25, 7.55), color=AZUL, lw=1); ax.text(x0+1.32, 7.62, r'$\nu_e\;(\leq 0.420$ MeV)', fontsize=6.8, color=AZUL, va='center'); flecha(ax, (x0+.35, 6.95), (x0+1.25, 6.95), color=ORO, lw=1); ax.text(x0+1.32, 6.95, r'$e^+$', fontsize=8.5, color='#900090', va='center')
        nuc(x0-1.15, 5.95, 1, 0, r'$^1$H', dy=-.4); flecha(ax, (x0-.95, 5.88), (x0-.3, 5.4)); flecha(ax, (x0, 6.55), (x0, 5.55)); nuc(x0, 5.15, 2, 1, ''); ax.text(x0-.5, 5.05, r'$^3$He', fontsize=8, ha='right', va='center')
        X = np.linspace(x0+.4, x0+1.15, 80); ax.plot(X, 5.3+.05*np.sin((X-x0)*40), color=VERDE, lw=1); ax.text(x0+1.25, 5.32, r'$\gamma$ (5.49 MeV)', fontsize=7.5, color=VERDE, va='center')
    flecha(ax, (2.25, 4.85), (4.0, 3.55), rad=.12); flecha(ax, (6.15, 4.85), (4.4, 3.55), rad=-.12); nuc(4.2, 3.25, 2, 2, ''); ax.text(4.2, 2.62, r'$^4$He', fontsize=9, ha='center'); 
    for dx, a in ((-1, (2.6, 2.75)), (1, (5.8, 2.75))): flecha(ax, (4.2+dx*.4, 3.15), (a[0]+.1*dx*-1, a[1]+.08)); nuc(a[0]-dx*0-.0, a[1], 1, 0, r'$^1$H', dy=-.4)
    ax.text(4.2, 1.72, r'$^3$He + $^3$He $\rightarrow$ $^4$He + 2 $^1$H  (12.86 MeV)', ha='center', fontsize=8); ax.text(.1, 9.35, 'Rama pp-I', fontsize=9.5, fontweight='bold', va='center')
    x = 9.55; ax.plot([9.2, 9.2], [.4, 8.9], color=GRISC, lw=.8); ax.text(x, 8.75, 'Ramas alternativas', fontsize=9, fontweight='bold', va='center'); T = [(8.2, 'pp-II', TINTA), (7.75, r'$^3$He($^4$He,$\,\gamma$)$^7$Be', None), (7.35, r'$^7$Be($e^-,\nu_e$)$^7$Li', AZUL), (6.95, r'$^7$Li($p,\,^4$He)$^4$He', None), (6.55, r'líneas de 0.862 y 0.384 MeV', AZUL), (5.75, 'pp-III', TINTA), (5.3, r'$^7$Be($p,\gamma$)$^8$B', None), (4.9, r'$^8$B $\rightarrow$ $^8$Be$^*$ + $e^+$ + $\nu_e$', AZUL), (4.5, r'$^8$Be$^*$ $\rightarrow$ 2 $^4$He', None), (4.1, r'continuo hasta $\sim$15 MeV', AZUL), (3.3, 'pep y hep', TINTA), (2.85, r'$p+e^-+p\rightarrow\,^2$H + $\nu_e$ (1.44 MeV)', AZUL), (2.45, r'$^3$He + $p\rightarrow\,^4$He + $e^+$ + $\nu_e$', AZUL)]
    for y, t, q in T: ax.text(x, y, t, fontsize=8.2 if q == TINTA else 7.4, fontweight='bold' if q == TINTA else 'normal', color=q or '#333333', va='center')
    ax.add_patch(Rectangle((.6, .45), 8.2, .85, fc=PAPEL, ec=ORO, lw=.8)); ax.text(4.7, .87, r'Balance:  4 $^1$H + 2$e^-$ $\rightarrow$ $^4$He + 2$\nu_e$ + 26.73 MeV', ha='center', va='center', fontsize=9.3); guarda(fig, 'cadena_pp')
def beta(E, Q, Z):  # espectro de neutrino permitido con factor de Fermi puntual no apantallado
    m = .511; Te = Q-E; W_ = Te+m; p = np.sqrt(np.clip(W_**2-m**2, 0, None)); et = -Z/137.036*W_/np.clip(p, 1e-6, None); F = 2*np.pi*et/(-np.expm1(-2*np.pi*et)); return np.where(Te > 0, F*p*W_*E**2, 0)
@figura
def espectro_neutrinos():
    fig, ax = plt.subplots(figsize=(W*.88, 3.9)); E = np.geomspace(.05, 20, 4000)
    S = [('pp', .4203, 1, 5.98e10, OXIDO), (r'$^{13}$N', 1.1982, 6, 2.78e8, VERDE), (r'$^{15}$O', 1.7327, 7, 2.05e8, '#26d434'), (r'$^{17}$F', 1.7364, 8, 5.29e6, '#7de886'), ('hep', 18.773, 2, 7.98e3, VIOLETA)]
    for n, Q, Z, F, q in S:
        y = beta(E, Q, Z); y *= F/np.trapezoid(y, E); ax.loglog(E, np.where(y > 0, y, np.nan), color=q, lw=1.4)
    Ex = np.linspace(.5, 14, 400); w = (1.5/2)**2/((Ex-3.03)**2+.75**2); y = sum(wi*beta(E, 16.96-x, 4)*1 for wi, x in zip(w, Ex) if 16.96-x > .1); y *= 5.46e6/np.trapezoid(y, E); ax.loglog(E, np.where(y > 0, y, np.nan), color=AZUL, lw=1.4)
    for x, F, n in ((.862, 4.93e9*.897, r'$^7$Be'), (.384, 4.93e9*.103, r'$^7$Be'), (1.442, 1.44e8, 'pep')): ax.plot([x, x], [1e2, F], color=TINTA, lw=1.3); ax.text(x*1.03, F*1.25, n, fontsize=8.5, ha='left' if n != 'pep' else 'left')
    for x, y, t, q in ((.13, 2.6e11, 'pp', OXIDO), (.2, 2.6e8, r'$^{13}$N', VERDE), (.2, 6e6, r'$^{15}$O', '#1da228'), (.2, 1.2e5, r'$^{17}$F', '#26d434'), (6, 1.4e6, r'$^8$B', AZUL), (5, 2.2e3, 'hep', VIOLETA)): ax.text(x, y, t, color=q, fontsize=10)
    ax.set(xlim=(.1, 20), ylim=(1e2, 6e13), xlabel=r'Energía del neutrino $E_\nu$ (MeV)', ylabel=r'Flujo en la Tierra (cm$^{-2}$ s$^{-1}$ [MeV$^{-1}$])'); ax.set_xticks([.1, .2, .5, 1, 2, 5, 10, 20], ['0.1', '0.2', '0.5', '1', '2', '5', '10', '20'])
    for i, (x, t) in enumerate([(.233, 'Ga'), (.814, 'Cl'), (3.5, 'Super-K')]): y = 2e13/3.6**i; ax.annotate('', (20, y), (x, y), arrowprops=dict(arrowstyle='-|>', color=GRIS, lw=1)); ax.plot([x, x], [y/1.5, y*1.5], color=GRIS, lw=1); ax.text(x/1.06, y, t, ha='right', va='center', fontsize=8, color=GRIS)
    guarda(fig, 'espectro_neutrinos')
def Pee(E, ne, th=np.radians(33.6), dm=7.5e-5, s13=.0220):  # ne en mol/cm3
    A = 1.527e-4*ne*E*1e-3*1e3/1e0*1e0  # 2*sqrt2*G_F*n_e*E en eV^2: 1.527e-4 (ne/mol cm-3)(E/GeV)
    A = 1.527e-4*ne*(E*1e-3)*(1-s13); C = np.cos(2*th); S = np.sin(2*th); b = A/dm; cm = (C-b)/np.sqrt((C-b)**2+S**2); P2 = .5+.5*cm*C; return (1-s13)**2*P2+s13**2, cm
@figura
def msw():
    M = modelo(); ne = M['rho']*1e-3*(1+M['X'])/2; r = M['r']; fig, ax = plt.subplots(1, 2, figsize=(W, 2.85), gridspec_kw=dict(wspace=.28, width_ratios=[1, 1.15]))
    for E, q in ((.3, OXIDO), (.862, ORO), (3, VERDE), (10, AZUL)): _, cm = Pee(E, ne); ax[0].plot(r, np.degrees(.5*np.arccos(cm)), color=q, label=f'{E:g} MeV')
    ax[0].axhline(45, color=GRIS, lw=.7, ls=':'); ax[0].text(.98, 46.5, 'resonancia', fontsize=7.5, color=GRIS, ha='right'); ax[0].set(xlabel=r'$r/R_\odot$', ylabel=r'Ángulo de mezcla en materia $\theta_m$ (°)', ylim=(28, 92), xlim=(0, 1)); ax[0].legend(fontsize=7.5); letra(ax[0], 'a', x=.05)
    E = np.geomspace(.1, 18, 300); w = M['rho']*M['T']**4*r**2; 
    def med(E, k): w = {'pp': M['rho']*M['X']**2*M['T']**4, 'B': M['rho']*M['X']*M['T']**20}[k]*M['rho']**0*r**2; return np.array([np.trapezoid(w*Pee(x, ne)[0], r)/np.trapezoid(w, r) for x in E])
    ax[1].semilogx(E, med(E, 'B'), color=AZUL, label=r'producción tipo $^8$B'); ax[1].semilogx(E, med(E, 'pp'), color=OXIDO, ls='--', label='producción tipo pp'); D = [(.267, .57, .09, 'pp'), (.862, .53, .05, r'$^7$Be'), (1.44, .43, .11, 'pep'), (8.1, .37, .08, r'$^8$B')]
    for x, y, s, t in D: ax[1].errorbar(x, y, s, fmt='o', color=TINTA, ms=4, lw=1, capsize=2); ax[1].text(x*1.12, y+(.045 if t != 'pep' else -.05), t, fontsize=8.5)
    ax[1].set(xlabel=r'$E_\nu$ (MeV)', ylabel=r'Probabilidad de supervivencia $P_{ee}$', ylim=(.2, .75)); ax[1].set_xticks([.1, 1, 10], ['0.1', '1', '10']); ax[1].legend(fontsize=7.5, loc='lower left'); letra(ax[1], 'b', x=.88); print('Pee', med(np.array([.27, .86, 10]), 'pp'), med(np.array([10]), 'B')); guarda(fig, 'msw')
def csonido():
    M = modelo(); r = M['r']; cs = np.sqrt(5/3*M['P']/M['rho']); gs = G*Ms/Rs**2; rr = np.linspace(.983, 1-7e-4, 600); z = (1-rr)*Rs; c1 = np.interp(.983, r, cs); z1 = .017*Rs; co = np.sqrt(c1**2*(z/z1)); u = r < .983; return np.r_[r[u], rr], np.r_[cs[u], co], M
@figura
def propagacion():
    r, cs, M = csonido(); fig, ax = plt.subplots(figsize=(W*.86, 3.7)); mu = 1e6/2/np.pi
    for l, q in ((1, '#506cf6'), (5, '#0d33f2'), (20, AZUL), (100, '#06176c')): S = np.sqrt(l*(l+1))*cs/(r*Rs)*mu; ax.semilogy(r, S, color=q, lw=1.2); x = {1: .3, 5: .42, 20: .60, 100: .93}[l]; ax.text(x, np.interp(x, r, S)*(1.13 if l < 100 else 1.6), fr'$S_{{{l}}}$', color=q, fontsize=9)
    R = M['r']; g = G*M['m']*Ms/(R*Rs)**2; N2 = g*(.6*gf(np.gradient(np.log(M['P']), R*Rs), 6)-gf(np.gradient(np.log(M['rho']), R*Rs), 6)); v = (R > .004) & (R < .727) & (N2 > 0); ax.semilogy(R[v], np.sqrt(N2[v])*mu, color=OXIDO, lw=1.6); ax.text(.10, 250, r'$N$', color=OXIDO, fontsize=10)
    wc = 5300*np.ones(2); ax.fill_between(R[v], 10, np.minimum(np.sqrt(N2[v]), np.sqrt(2)*np.interp(R[v], r, cs/(r*Rs)))*mu, color=OXIDO, alpha=.12, lw=0); ax.text(.36, 38, r'modos g ($\ell=1$)', color=OXIDO, ha='center')
    S = np.sqrt(20*21)*cs/(r*Rs)*mu; ax.fill_between(r, S, 5300, where=S < 5300, color=AZUL, alpha=.1, lw=0); ax.text(.80, 2050, r'modos p ($\ell=20$)', color=AZUL, ha='center', fontsize=8.5); ax.plot([0, 1], wc, color=GRIS, ls='--', lw=1); ax.text(.345, 5800, 'corte acústico fotosférico, 5.3 mHz', fontsize=7.4, color=GRIS)
    ax.axhline(3000, xmin=np.interp(3000, S[::-1], r[::-1]), xmax=1, color=TINTA, lw=1.3); rt = np.interp(-3000, -S[r > .05], r[r > .05]); ax.plot(rt, 3000, 'o', color=TINTA, ms=5); ax.annotate('punto de giro\nde un modo de 3 mHz', (rt, 3000), (.17, 2300), fontsize=8, ha='center', arrowprops=dict(arrowstyle='-', lw=.6), bbox=dict(fc='white', ec='none', pad=.8), zorder=6); ax.axvline(.713, color=GRISC, lw=.8, ls=':'); ax.set(xlim=(0, 1), ylim=(10, 1e4), xlabel=r'$r/R_\odot$', ylabel=r'Frecuencia ($\mu$Hz)'); T = 2*np.trapezoid(1/cs, r*Rs); print('Dnu', 1e6/T, 'rt', rt); guarda(fig, 'propagacion')
@figura
def rayos():
    r, cs, M = csonido(); fig = plt.figure(figsize=(W, 2.95)); a = fig.add_axes([0, 0, .44, 1]); b = fig.add_axes([.57, .15, .41, .8]); a.set(xlim=(-1.06, 1.06), ylim=(-1.08, 1.08)); a.set_aspect('equal'); a.axis('off')
    t = np.linspace(0, 2*np.pi, 300); a.fill(np.cos(t), np.sin(t), fc='#fff4c0', ec=ORO, lw=1.2); a.plot(.713*np.cos(t), .713*np.sin(t), color=GRISC, lw=.7, ls='--')
    for l, q, t0 in ((2, OXIDO, 90), (20, AZUL, 90), (75, VERDE, 90)):
        w = 2*np.pi*3e-3; k = np.sqrt(l*(l+1)); i = np.argmin(np.abs(np.where(r > .01, w-k*cs/(r*Rs), 1e9))); rg = np.linspace(np.interp(0, (w-k*cs/(r*Rs))[r > .02], r[r > .02])+1e-5, r[-1], 60000); C = np.interp(rg, r, cs); dth = k/(rg)/np.sqrt(np.clip(w**2*(rg*Rs)**2/C**2-k**2, 1e-9, None)); TH = cumulative_trapezoid(dth, rg, initial=0)*rg[0]**0; A = 2*TH[-1]; th = np.radians(t0)
        for j in range({2: 4, 20: 7, 75: 12}[l]):
            X = np.r_[(th-TH[-1]+TH[::-1][::1]*1)[::1]*0+th-(TH[-1]-TH[::-1])][::40]; a.plot(rg[::-1][::40]*np.cos(X), rg[::-1][::40]*np.sin(X), color=q, lw=1); X2 = th-TH[-1]-TH[::40]; a.plot(rg[::40]*np.cos(X2), rg[::40]*np.sin(X2), color=q, lw=1); th -= A
        print(l, rg[0], np.degrees(A))
    a.text(-1.03, 1.05, '(a)', fontweight='bold', va='top')
    for i, (l, q) in enumerate(((2, OXIDO), (20, AZUL), (75, VERDE))): a.text(-.98+.0, -.86-.09*i, fr'$\ell={l}$', color=q, fontsize=8.5)
    L = np.geomspace(1, 1500, 300); nu = np.array([2e-3, 3e-3, 4e-3]); z = r > .02
    for n, s in zip(nu, ('-', '--', ':')): b.semilogx(L, [np.interp(np.sqrt(l*(l+1)), (2*np.pi*n*r*Rs/cs)[z], r[z]) for l in L], color=TINTA, ls=s, lw=1.2, label=f'{n*1e3:g} mHz')
    b.axhline(.713, color=ORO, lw=.8); b.text(1.2, .73, 'base de la zona convectiva', fontsize=6.8, color='#900090'); b.set(xlabel=r'Grado $\ell$', ylabel=r'Radio del punto de giro $r_t/R_\odot$', ylim=(0, 1.03), xlim=(1, 1500)); b.legend(loc='lower right'); letra(b, 'b'); guarda(fig, 'rayos')
@figura
def nucleos_sola():
    r, cs, M = csonido(); z = r > .03; R = r[z]; C = cs[z]; x = np.linspace(.05, .995, 700); CC = np.interp(x, R, C); rng = np.random.default_rng(1); K = []; LN = []
    for l in (0, 1, 2, 3, 4, 5, 6, 8, 10, 12, 15, 18, 21, 25, 30, 35, 40, 50, 60, 70, 85, 100, 120, 140):
        for nu in np.linspace(1.6e-3, 4e-3, 13):
            q = 1-l*(l+1)*CC**2/((2*np.pi*nu*x*Rs)**2); k = gf(np.where(q > 0, 1/CC/np.sqrt(np.clip(q, 2e-3, None)), 0), 14); K.append(k/np.trapezoid(k, x)); LN.append((l, nu))
    K = np.array(K); dx = x[1]-x[0]; fig, ax = plt.subplots(1, 2, figsize=(W, 2.7), gridspec_kw=dict(wspace=.25))
    for l, q in ((1, OXIDO), (12, ORO), (35, AZUL), (100, VERDE)): i = min(range(len(LN)), key=lambda j: abs(LN[j][0]-l)+1e3*abs(LN[j][1]-3e-3)); ax[0].plot(x, K[i], color=q, lw=1.1, label=fr'$\ell={l}$')
    ax[0].set(xlabel=r'$r/R_\odot$', ylabel='Núcleo (normalizado)', ylim=(0, 9), xlim=(0, 1)); ax[0].legend(fontsize=7.5, loc='upper center', bbox_to_anchor=(.45, 1)); letra(ax[0], 'a')
    A = K@K.T*dx+3e-3*np.eye(len(K))
    for r0, q, wd in ((.25, OXIDO, .06), (.5, ORO, .05), (.713, AZUL, .035), (.9, VERDE, .02)):
        T = np.exp(-((x-r0)/wd)**2); T /= np.trapezoid(T, x); v = K@T*dx; co = np.linalg.solve(np.block([[A, np.ones((len(K), 1))], [np.ones((1, len(K))), np.zeros((1, 1))]]), np.r_[v, 1])[:-1]; av = co@K; ax[1].plot(x, av/T.max(), color=q, lw=1.3); ax[1].plot(x, T/T.max(), color=q, lw=.7, ls=':')
    ax[1].axhline(0, color=GRISC, lw=.6); ax[1].set(xlabel=r'$r/R_\odot$', ylabel='Núcleo promediado / máx. del objetivo', xlim=(0, 1), ylim=(-.25, 1.25)); letra(ax[1], 'b'); guarda(fig, 'nucleos_sola')
@figura
def rotacion_interna():
    n = 500; g = np.linspace(0, 1, n); X, Y = np.meshgrid(np.linspace(-1, 1, 2*n), g); r = np.hypot(X, Y); mu2 = np.where(r > 0, Y**2/np.maximum(r, 1e-9)**2, 0)
    from scipy.special import erf
    def Om(r, m2): return 432.8+.5*(1+erf(2*(r-.713)/.05))*(460.7-62.69*m2-67.13*m2**2-432.8)
    fig = plt.figure(figsize=(W, 2.6)); a = fig.add_axes([0, .02, .5, .93]); O = np.where((r < 1) & (r > .2), Om(r, mu2), np.nan); im = a.contourf(X, Y, O, np.arange(325, 466, 10), cmap=SOLCM, extend='both'); a.contour(X, Y, O, np.arange(325, 466, 10), colors='k', linewidths=.35); a.set_aspect('equal'); a.axis('off'); t = np.linspace(0, np.pi, 200); a.plot(np.cos(t), np.sin(t), color=TINTA, lw=.8); a.plot(.713*np.cos(t), .713*np.sin(t), 'k--', lw=.8); a.text(-1, .97, '(a)', fontweight='bold')
    cb = fig.colorbar(im, ax=a, orientation='horizontal', fraction=.05, pad=.04, aspect=30); cb.set_label(r'$\Omega/2\pi$ (nHz)'); b = fig.add_axes([.59, .17, .4, .78]); x = np.linspace(.4, 1, 300)
    for lat, q in ((0, OXIDO), (15, ORO), (30, VERDE), (45, AZUL), (60, VIOLETA), (75, GRIS)): y = Om(x, np.sin(np.radians(lat))**2); b.plot(x, y, color=q); b.text(1.008, y[-1], f'{lat}°', color=q, fontsize=8, va='center')
    b.axvspan(.69, .738, color=ORO, alpha=.15, lw=0); b.text(.672, 345, 'tacoclina', fontsize=8, rotation=90, va='bottom', ha='center'); b.set(xlabel=r'$r/R_\odot$', ylabel=r'$\Omega/2\pi$ (nHz)', xlim=(.4, 1.06), ylim=(330, 470)); letra(b, 'b'); guarda(fig, 'rotacion_interna')
if __name__ == '__main__': main()
