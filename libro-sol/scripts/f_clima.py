"""Caps. 3, 5, 6, 15-18 y apéndices: instrumentos, geoespacio, predicción y métodos."""
from estilo import *
from scipy.ndimage import gaussian_filter
VAR = lambda s: s
@figura
def cadena_impactos():
    fig, ax = plt.subplots(figsize=(W, 3.0)); F = [('Fotones: X y EUV', 8.3/60, 8.4/60*1.02, .25, 3, OXIDO), ('Protones y electrones relativistas', .16, .5, 1, 12, ORO), ('SEP de 10–100 MeV', .5, 6, 12, 120, '#ff7000'), ('CME rápida (2000 km/s inicial)', 21, 40, 24, 72, VIOLETA), ('CME típica', 48, 100, 24, 72, AZUL), ('Corriente de viento rápido', 48, 80, 48, 168, VERDE)]
    E_ = ['Apagón de radio HF, densidad de la termosfera', 'Electrónica, dosis en aviación polar (GLE)', 'Astronautas, satélites, absorción polar', 'Tormenta: GIC, arrastre, GNSS', 'Tormenta: GIC, arrastre, GNSS', 'Tormenta recurrente']
    for i, ((n, a, b, d0, d1, q), e_) in enumerate(zip(F, E_)): y = len(F)-1-i; ax.barh(y, b-a if b/a > 1.05 else a*.12, left=a, height=.34, color=q); ax.text(a*.86, y, n, ha='right', va='center', fontsize=7.8); ax.text(max(b, a*1.12)*1.2, y, e_, ha='left', va='center', fontsize=7.4, color=GRIS)
    ax.set(xscale='log', xlim=(2e-4, 6e4), ylim=(-.7, 5.7), yticks=[], xlabel='Tiempo de llegada a la Tierra desde la erupción (h)'); ax.set_xticks([.1, 1, 10, 100], ['0.1', '1', '10', '100']); ax.minorticks_off(); [ax.axvline(x, color=GRISCC, lw=.8, zorder=0) for x in (.1, 1, 10, 100)]; guarda(fig, 'cadena_impactos')
@figura
def hmi_esquema():
    fig, ax = lienzo(W, 3.0, (0, 14)); ax.set_ylim(.2, 6.65); y = 5.1
    C = [('Ventana y\ntelescopio\n14 cm', 1.7, '#ececec'), ('Selector de\npolarización\n(retardadores)', 1.9, '#e0f7fc'), ('Bloqueador\ny filtro Lyot\nsintonizable', 1.9, '#fbe4fb'), ('Michelson\nde banda\nancha', 1.7, '#fbe4fb'), ('Michelson\nde banda\nestrecha', 1.7, '#fbe4fb'), ('Dos cámaras\nCCD\n4096×4096', 1.9, '#e8e8e8')]; x = .9
    ax.plot([0, 13.5], [y, y], color=ORO, lw=2.2, zorder=1); flecha(ax, (0, y), (.8, y), color=ORO, lw=2.2, ms=13)
    for t, w, q in C: caja(ax, x, y-.75, w, 1.5, t, fc=q, fs=7.2, ls=1.15); x += w+.42
    a = fig.add_axes([.07, .13, .40, .37]); l = np.linspace(-250, 250, 600); a.plot(l, 1-.62*np.exp(-(l/62)**2), color=TINTA, lw=1.4)
    for k in range(6): c_ = -172.5+69*k; a.fill_between(l, np.exp(-((l-c_)/(76/1.665))**2)*.42, color=CICLO[k], alpha=.35, lw=0); a.axvline(c_, color=CICLO[k], lw=.6, ls=':')
    a.set(xlabel=r'$\lambda-6173.3$ Å (mÅ)', ylabel='$I/I_c$', ylim=(0, 1.12), xlim=(-250, 250)); a.xaxis.label.set_size(8); letra(a, 'b', y=.2)
    ax.text(.02, 6.45, '(a)', fontweight='bold', va='center'); X = 7.3
    for i, (t, q) in enumerate((('Doppler: corrimiento del centroide', 'velocidad y oscilaciones cada 45 s'), (r'$V(\lambda)$: separación de $I\pm V$', 'campo longitudinal cada 45 s'), (r'$I,Q,U,V$ en 6 longitudes de onda', 'campo vectorial cada 720 s'))): yy = 2.95-i*.95; ax.add_patch(Rectangle((X, yy-.33), .09, .74, fc=ORO, ec='none')); ax.text(X+.25, yy+.2, t, fontsize=8.3, va='center'); ax.text(X+.25, yy-.17, q, fontsize=7.5, va='center', color=GRIS)
    guarda(fig, 'hmi_esquema')
@figura
def gregoriano():
    fig = plt.figure(figsize=(W, 3.35))
    for k in range(2):
        a = fig.add_axes([.5*k, 0, .5, 1]); a.set(xlim=(-3.2, 3.6), ylim=(-1.15, 5.85)); a.axis('off'); a.set_aspect('equal'); f1 = 3.; x = np.linspace(-1.5, 1.5, 200) if k == 0 else np.linspace(.55, 2.35, 200)
        m = lambda x: x**2/4/f1; a.fill_between(x, m(x), m(x)-.2, color='#a2b1fa', ec=TINTA, lw=.8, zorder=4)
        if k == 0: a.add_patch(Rectangle((-.2, -.35), .4, .5, fc='white', ec='none', zorder=4.5))
        F = (0, f1); xs = (-1.35, -.55, .55, 1.35) if k == 0 else (.72, 1.45, 2.18); d2 = f1+.75; p2 = []
        for x0 in xs:
            a.plot([x0, x0], [5.25, m(x0)], color=ORO, lw=1.1, zorder=2); flecha(a, (x0, 5.2), (x0, 4.6), color=ORO, lw=1.1, ms=8); s = (d2-m(x0))/(f1-m(x0)); x2 = x0*(1-s); a.plot([x0, 0, x2], [m(x0), f1, d2-.6*x2**2], color=ORO, lw=1.1, zorder=2); fx = 0 if k == 0 else -.0
            a.plot([x2, 0], [d2-.6*x2**2, -.85], color=OXIDO, lw=1, zorder=5)
        if k == 0: X2 = np.linspace(-.5, .5, 60)
        else: X2 = np.linspace(-.72, -.08, 60)
        a.fill_between(X2, d2-.6*X2**2, d2-.6*X2**2+.15, color='#a2b1fa', ec=TINTA, lw=.8, zorder=4)
        for s in (1, -1): a.add_patch(Rectangle((.03 if s > 0 else -.10, f1-.06), .07, .12, fc=TINTA, zorder=6))
        a.annotate('tope de calor en $F_1$', (-.11 if k else .11, f1), (-1.95 if k else 2.35, f1+.0), fontsize=7.8, ha='center', va='center', arrowprops=dict(arrowstyle='-', lw=.6), zorder=9, bbox=dict(fc='white', ec='none', pad=1)); a.text(1.75 if k == 0 else 2.5, .15, 'M1', fontsize=9); a.text(.62 if k == 0 else -1.2, d2+.1, 'M2', fontsize=9); a.text(.12, -1.0, 'a los instrumentos', fontsize=7.8, color=OXIDO, va='center')
        a.set_title(('(a) Gregoriano en eje (GREGOR)', '(b) Fuera de eje, sin obstrucción (GST, DKIST)')[k], fontsize=8.6, loc='center', y=.945)
    guarda(fig, 'gregoriano')
@figura
def dkist_esquema():
    fig, ax = lienzo(W, 3.55, (0, 14)); ax.set_ylim(0, 7.6)
    x = np.linspace(.6, 3.0, 80); m = lambda x: .45+.055*x**2; ax.fill_between(x, m(x), m(x)-.22, color='#a2b1fa', ec=TINTA, lw=.8, zorder=5); F = (.35, 4.9); 
    for x0 in (.8, 1.8, 2.8): ax.plot([x0, x0], [7.4, m(x0)], color=ORO, lw=1.2); flecha(ax, (x0, 7.3), (x0, 6.4), color=ORO, ms=8); ax.plot([x0, F[0]], [m(x0), F[1]], color=ORO, lw=1.2); 
    M2 = np.array([-.0+.12, 5.75]); ax.plot([F[0], .17], [F[1], 5.75], color=ORO, lw=1.2); ax.add_patch(Rectangle((-.0+.02, 5.75), .45, .16, fc='#a2b1fa', ec=TINTA, lw=.8, zorder=5)); ax.plot([.2, 3.9], [5.75, 2.3], color=OXIDO, lw=1.2, zorder=3); ax.add_patch(Rectangle((.05, 4.84), .24, .12, fc=TINTA, zorder=6)); ax.add_patch(Rectangle((.42, 4.84), .24, .12, fc=TINTA, zorder=6))
    ax.annotate('tope de calor\n(rechaza casi toda la luz)', (.66, 4.9), (4.6, 6.55), fontsize=7.8, ha='center', arrowprops=dict(arrowstyle='-', lw=.6), bbox=dict(fc='white', ec='none', pad=.5)); ax.text(2.1, .02, 'M1: 4 m, fuera de eje', ha='center', fontsize=8); ax.text(.27, 6.05, 'M2', fontsize=8, ha='center')
    P = [(3.9, 2.3), (4.9, 3.4), (5.7, 1.4), (6.8, 2.6), (7.9, 2.6)]; ax.plot(*np.array(P).T, color=OXIDO, lw=1.2, zorder=3)
    for (p, q), an in zip(P[:-1], (100, 60, 95, 50)): d = np.array([np.cos(np.radians(an)), np.sin(np.radians(an))])*.3; ax.plot([p-d[0], p+d[0]], [q-d[1], q+d[1]], color=TINTA, lw=3, zorder=5)
    ax.text(4.35, 4.0, 'M3–M9', fontsize=7.8, ha='center'); ax.annotate('espejo deformable\n(M10, 1600 actuadores)', (6.8, 2.75), (6.6, 4.45), fontsize=7.8, ha='center', arrowprops=dict(arrowstyle='-', lw=.6)); caja(ax, 7.0, .35, 1.75, .8, 'sensor de\nfrente de onda', fc='#e0f7fc', fs=7.2); flecha(ax, (7.9, 2.55), (7.9, 1.2), color=OXIDO, ms=8); flecha(ax, (6.95, .75), (6.45, 2.4), color=VIOLETA, rad=-.35, ls='--', ms=8); ax.text(5.45, .62, 'lazo de control', fontsize=7.5, color=VIOLETA, ha='right')
    I = [('VBI', 'imagen de banda ancha', '393–706 nm'), ('ViSP', 'espectropolarímetro de rendija', '380–900 nm'), ('VTF', 'filtro sintonizable, imagen 2D', '520–860 nm'), ('DL-NIRSP', 'unidad de campo integral', '500–1800 nm'), ('Cryo-NIRSP', 'infrarrojo criogénico, corona', '1000–5000 nm')]; ax.plot([9.2, 9.2], [2.6, 6.35], color=OXIDO, lw=1.2); ax.plot([7.9, 9.2], [2.6, 2.6], color=OXIDO, lw=1.2)
    for i, (n, t, b) in enumerate(I): y = 5.9-i*1.18; flecha(ax, (9.2, y+.45), (9.65, y+.45), color=OXIDO, ms=8) if i < 4 else None; ax.add_patch(Rectangle((9.7, y), 4.2, .92, fc='#f6f6f6', ec=TINTA, lw=.7)); ax.add_patch(Rectangle((9.7, y), .1, .92, fc=CICLO[i], ec='none')); ax.text(9.95, y+.62, n, fontsize=8.3, fontweight='bold', va='center'); ax.text(13.8, y+.62, b, fontsize=7.4, va='center', ha='right', color=GRIS); ax.text(9.95, y+.24, t, fontsize=7.4, va='center')
    ax.plot([5.7, 5.7, 9.2, 9.2], [1.4, .17, .17, 1.63], color=OXIDO, lw=1.1, ls=(0, (4, 2)), zorder=2); flecha(ax, (9.15, 1.63), (9.65, 1.63), color=OXIDO, ms=8); ax.text(9.35, .17, 'Cryo-NIRSP: sin óptica adaptativa', fontsize=7.4, color=OXIDO, va='center')
    guarda(fig, 'dkist_esquema')
@figura
def aperturas():
    fig, ax = lienzo(W, 2.35, (0, 19.9)); ax.set_ylim(-1.05, 6.3); x = .75
    for n, d, y, ob, off, q in (('Hinode/SOT', .5, 2006, .17, 0, GRIS), ('DST', .76, 1969, 0, 0, GRIS), ('SST', .97, 2002, 0, 0, AZUL), ('GREGOR', 1.44, 2012, .4, 0, VERDE), ('GST', 1.6, 2009, 0, 0, ORO), ('DKIST', 4.0, 2019, 0, 0, OXIDO), ('EST (diseño)', 4.2, None, .8, 0, VIOLETA)):
        c_ = x+max(d/2, .62); ax.add_patch(Circle((c_, d/2+.85), d/2, fc=q, alpha=.85 if y else .35, ec=TINTA, lw=.8, ls='-' if y else '--')); 
        if ob: ax.add_patch(Circle((c_, d/2+.85), ob/2, fc='white', ec=TINTA, lw=.5))
        ax.text(c_, .55, n, ha='center', fontsize=7.6, fontweight='bold'); ax.text(c_, .42, f'{d:g} m'+(f'\n{y}' if y else '')+('\nrefractor' if n == 'SST' else '\nreflector'), ha='center', va='top', fontsize=7.2, color=GRIS); x = c_+max(d/2, .62)+.48
    ax.plot([.5, 1.5], [5.6, 5.6], color=TINTA, lw=1.4); ax.text(1, 5.75, '1 m', ha='center', fontsize=8); guarda(fig, 'aperturas')
@figura
def orbitas():
    fig = plt.figure(figsize=(W, 3.35)); a = fig.add_axes([0, 0, .52, 1]); a.set_aspect('equal'); a.axis('off'); a.set(xlim=(-1.12, 1.12), ylim=(-1.12, 1.12)); t = np.linspace(0, 2*np.pi, 500)
    for R, n in ((.387, 'Mercurio'), (.723, 'Venus'), (1, 'Tierra')): a.plot(R*np.cos(t), R*np.sin(t), color=GRISC, lw=.8, ls='--'); a.text(R*np.cos(4.25), R*np.sin(4.25), n, fontsize=7, color=GRIS, ha='center', bbox=dict(fc='white', ec='none', pad=.5))
    def ell(q, Q, w): e_ = (Q-q)/(Q+q); A = (Q+q)/2; r = A*(1-e_**2)/(1+e_*np.cos(t)); return r*np.cos(t+w), r*np.sin(t+w)
    a.plot(*ell(.046, .73, 2.6), color=OXIDO, lw=1.6); a.plot(*ell(.29, .85, -.9), color=VERDE, lw=1.6); esfera(a, 0, 0, .035, z=6); a.plot(1, 0, 'o', color=AZUL, ms=7, mec='w', zorder=7); a.plot(.9, 0, 'D', color=VIOLETA, ms=4, zorder=7); a.text(.86, -.09, 'L1', color=VIOLETA, fontsize=8, ha='center')
    a.text(.62, -.60, 'Parker Solar Probe', color=OXIDO, fontsize=8, rotation=0, ha='center', bbox=dict(fc='white', ec='none', pad=.5)); a.text(-.62, .62, 'Solar Orbiter', color=VERDE, fontsize=8, ha='center', bbox=dict(fc='white', ec='none', pad=.5)); a.text(-1.1, 1.03, '(a)', fontweight='bold')
    b = fig.add_axes([.61, .60, .38, .36]); enc = [1, 4, 6, 8, 10, 17, 22]; q = [35.6, 27.8, 20.3, 15.9, 13.28, 11.44, 9.86]; fe = [2018.85, 2020.08, 2020.74, 2021.32, 2021.89, 2023.74, 2024.98]; b.step(np.r_[fe, 2026.5], np.r_[q, 9.86], where='post', color=OXIDO); b.plot(fe, q, 'o', color=OXIDO, ms=3.5); b.axhline(18.8, color=GRIS, ls=':', lw=1); b.text(2026.4, 20.2, r'18.8 $R_\odot$: primer cruce de Alfvén', fontsize=6.8, color=GRIS, ha='right'); b.set(ylabel=r'Perihelio ($R_\odot$)', ylim=(0, 40), xlim=(2018.4, 2026.5)); b.set_xticks([2019, 2021, 2023, 2025]); letra(b, 'b', x=.9)
    d = fig.add_axes([.61, .115, .38, .34]); y = [2025.13, 2026.98, 2029.44]; i = [17, 24, 33]; d.step([2022.0]+y+[2031], [7]+i+[33], where='post', color=VERDE); d.plot(y, i, 'o', color=VERDE, ms=3.5); d.set(ylabel='Latitud máx. (°)', ylim=(0, 38), xlim=(2022, 2031), xlabel='Año'); d.axvline(2026.98, color=GRISC, lw=.8, ls=':'); d.text(2027.1, 4, 'planificado', fontsize=7, color=GRIS); letra(d, 'c'); guarda(fig, 'orbitas')
@figura
def soho_l1():
    fig, ax = lienzo(W, 2.5, (0, 14)); ax.set_ylim(0, 5.4); esfera(ax, 1.2, 2.75, 1.05); ax.set(xlim=(0, 14), ylim=(0, 5.4)); ax.plot([2.3, 13.4], [2.75, 2.75], color=GRISC, lw=.8, ls='--'); ax.plot(12.4, 2.75, 'o', color=AZUL, ms=13, mec='w', zorder=5); ax.text(12.4, 1.95, 'Tierra', ha='center', fontsize=8.5); th = np.linspace(0, 2*np.pi, 200); ax.plot(9.6+.38*np.cos(th), 2.75+1.15*np.sin(th), color=OXIDO, lw=1.2); ax.plot(9.6, 2.75, '+', color=TINTA, ms=9); ax.text(9.05, 2.95, 'L1', fontsize=9, ha='right'); p = (9.6+.38*np.cos(.9), 2.75+1.15*np.sin(.9)); ax.add_patch(Rectangle((p[0]-.12, p[1]-.12), .24, .24, fc=GRIS, ec=TINTA, lw=.6, zorder=6)); [ax.add_patch(Rectangle((p[0]-.0+s*.38-.24, p[1]-.07), .48, .14, fc=AZUL, ec=TINTA, lw=.5, zorder=6)) for s in (1, -1)]; ax.text(10.2, 4.3, 'órbita de halo', fontsize=8.3, color=OXIDO)
    ax.annotate('', (9.6, .85), (12.4, .85), arrowprops=dict(arrowstyle='<->', lw=.9)); ax.text(11, .4, r'$1.5\times10^6$ km', ha='center', fontsize=8.5); ax.annotate('', (1.2, .85), (9.6, .85), arrowprops=dict(arrowstyle='<->', lw=.9)); ax.text(5.4, .4, r'$1.48\times10^8$ km (0.99 UA; no está a escala)', ha='center', fontsize=8.5); 
    for y0 in np.linspace(1.75, 3.75, 6): flecha(ax, (2.7, y0), (7.9, y0), color=ORO, lw=.9, ms=8)
    ax.text(5.3, 4.55, 'viento solar: 30–60 min de L1 a la magnetopausa', ha='center', fontsize=8.3, color='#900090'); guarda(fig, 'soho_l1')
@figura
def carga_util():
    fig, ax = lienzo(W, 3.75, (0, 14)); ax.set_ylim(0, 8.1); C = [('Solar Orbiter (2020)', VERDE, [('EUI', 'corona EUV, alta resolución', 1), ('PHI', 'campo vectorial y velocidad', 1), ('SPICE', 'espectros EUV', 1), ('Metis', 'coronógrafo visible y UV', 1), ('SoloHI', 'heliosfera, luz blanca', 1), ('STIX', 'rayos X duros', 1), ('MAG', 'campo magnético', 0), ('SWA', 'protones, electrones, iones', 0), ('RPW', 'ondas de radio y plasma', 0), ('EPD', 'partículas energéticas', 0)]), ('Parker Solar Probe (2018)', OXIDO, [('WISPR', 'imagen de luz blanca', 1), ('FIELDS', 'campos E y B, ondas', 0), ('SWEAP', 'electrones, protones, alfas', 0), (r'IS$\odot$IS', 'partículas energéticas', 0)])]
    x = .15
    for (n, q, L), w in zip(C, (8.7, 4.9)):
        ax.add_patch(Rectangle((x, 7.35), w, .6, fc=q, ec='none')); ax.text(x+w/2, 7.65, n, color='w', fontweight='bold', ha='center', va='center', fontsize=9); nc = 2 if len(L) > 4 else 1; cw = w/nc
        for k, (a, b, r) in enumerate(L): i, j = divmod(k, 5) if nc == 2 else (0, k); X = x+i*cw; Y = 6.25-j*1.12; ax.add_patch(Rectangle((X+.03, Y), cw-.1, .98, fc='#fbe4fb' if r else '#e4e8ff', ec=GRISC, lw=.6)); ax.text(X+.18, Y+.66, a, fontsize=8.6, fontweight='bold', va='center'); ax.text(X+.18, Y+.27, b, fontsize=7.6, va='center', color='#333333')
        x += w+.15
    for X, q, t in ((.3, '#fbe4fb', 'teledetección'), (3.3, '#e4e8ff', r'medida $\mathit{in\ situ}$')): ax.add_patch(Rectangle((X, .35), .45, .4, fc=q, ec=GRISC, lw=.6)); ax.text(X+.6, .55, t, fontsize=8.2, va='center')
    y0 = 1.0; ax.text(9.2, 1.75, 'Escudo de Parker: compuesto de carbono,\n2.3 m de diámetro y 11.4 cm de espesor', fontsize=7.6, va='center'); guarda(fig, 'carga_util')
@figura
def dungey():
    fig, ax = lienzo(W, 3.5, (-15.6, 27)); ax.set_ylim(-11.45, 11.45); ax.set(xlim=(-15.6, 27)); t = np.linspace(-1.95, 1.95, 200); r = 10*(2/(1+np.cos(t)))**.58; ax.plot(-r*np.cos(t), r*np.sin(t), color=TINTA, lw=1.4, ls='--', zorder=3); ax.fill(-r*np.cos(t), r*np.sin(t), color='#f2f2f2', zorder=0); rb = 13.5*(1.7)/(1+.7*np.cos(t)); ax.plot(-rb*np.cos(t), rb*np.sin(t), color=GRIS, lw=1, zorder=1)
    th = np.linspace(.01, np.pi-.01, 300)
    for L in (2.5, 4, 6, 8): r = L*np.sin(th)**2; m = r > 1; ax.plot(np.where(m, -r*np.sin(th)*(.95), np.nan), r*np.cos(th), color=AZUL, lw=.9); ax.plot(np.where(m, r*np.sin(th)*(1+.05*L**1.05), np.nan), r*np.cos(th)*(1 if L < 7 else .92), color=AZUL, lw=.9)
    x = np.linspace(0, 1, 100)
    for k, (h_, c_) in enumerate(((6.8, 0), (8.0, 0), (5.4, 0), (3.6, 0), (1.6, 0))):
        for s in (1, -1): X = .3+x*26.5; Y = s*(1+(h_-1)*(1-np.exp(-x*7))*(1-.05*x)); ax.plot(X, Y, color=OXIDO, lw=1)
    for s in (1, -1): flecha(ax, (12, s*8.55), (15.5, s*8.7), color=VERDE, lw=1.5); flecha(ax, (17, s*3.0), (17, s*1.2), color=VERDE, lw=1.4)
    for X in (-10.6, -10.1): ax.plot([X, X], [-9, 9], color=ORO, lw=1.3) if 0 else None
    for X in (-15.2, -14.3): ax.plot([X]*2, [-10.6, 10.6], color=ORO, lw=1.1); flecha(ax, (X, 6.5), (X, 5.0), color=ORO, ms=9)
    for X in (-6.5, -3): 
        for s in (1, -1): ax.plot([X-1.2, X], [s*9.9, s*(7.9 if X > -4 else 6.1)], color=OXIDO, lw=0)
    c = Circle((0, 0), 1, fc='#677ff7', ec=TINTA, lw=.8, zorder=6); ax.add_patch(c); w = Wedge((0, 0), 1, -90, 90, fc=TINTA, zorder=7); ax.add_patch(w)
    for X, n in ((-9.3, '1'), (19.5, '2')): ax.plot(X, 0, 'X', color=OXIDO, ms=9, mec='w', zorder=9)
    flecha(ax, (18.2, 0), (9.5, 0), color=VERDE, lw=1.6); flecha(ax, (20.6, 0), (25, 0), color=VERDE, lw=1.6); flecha(ax, (-2, 0), (-7.8, 0), color=VERDE, lw=1.2); ax.text(-9.1, 1.0, 'reconexión\ndiurna', fontsize=7.6, bbox=dict(fc='white', ec='none', pad=.4, alpha=.9), zorder=10); ax.text(19.5, 1.0, 'reconexión en la cola', ha='center', fontsize=7.6, bbox=dict(fc='white', ec='none', pad=.4, alpha=.9), zorder=10); ax.text(25.6, -6.8, 'lóbulo sur', ha='right', fontsize=7.8, bbox=dict(fc='#f2f2f2', ec='none', pad=.4)); ax.text(25.6, 6.6, 'lóbulo norte', ha='right', fontsize=7.8, bbox=dict(fc='#f2f2f2', ec='none', pad=.4)); ax.text(-14.1, -10.9, 'IMF sur', fontsize=8, color='#900090'); ax.annotate('choque\nde proa', (-11.5, 9.5), (-8.6, 10.3), fontsize=7.6, color=GRIS, ha='center', va='center', arrowprops=dict(arrowstyle='-', lw=.6)); ax.annotate('magnetopausa', (-6.7, 9.4), (-.6, 10.3), fontsize=7.6, va='center', arrowprops=dict(arrowstyle='-', lw=.6)); ax.text(10.6, -9.6, 'arrastre de líneas abiertas', fontsize=7.6, color=VERDE); ax.text(13.2, -.95, 'retorno de plasma', ha='center', fontsize=7.6, color=VERDE); guarda(fig, 'dungey')
@figura
def corrientes_mi():
    fig, ax = lienzo(W, 3.4, (0, 14)); ax.set_ylim(0, 7.3); c_ = (3.2, 3.45); ax.add_patch(Circle(c_, 3.05, fc='#f6f6f6', ec=GRISC, lw=.8)); [ax.add_patch(Circle(c_, r, fc='none', ec=GRISCC, lw=.7)) for r in (1, 2)]; t = np.linspace(0, 2*np.pi, 300)
    for r0, r1, s in ((2.35, 1.95, 1), (1.85, 1.45, -1)):
        for a0, a1, k in ((15, 165, 1), (195, 345, -1)): q = AZUL if s*k > 0 else OXIDO; ax.add_patch(Wedge(c_, r0, a0+90, a1+90, width=r0-r1, fc=q, alpha=.75, ec='none')) 
    for a, tx in ((90, '12'), (0, '06'), (270, '00'), (180, '18')): ax.text(c_[0]+3.28*np.cos(np.radians(a)), c_[1]+3.28*np.sin(np.radians(a)), tx, ha='center', va='center', fontsize=8)
    for s in (1, -1): th = np.linspace(-80, 60, 60); X = c_[0]+s*1.90*np.cos(np.radians(th-0)); Y = c_[1]+1.90*np.sin(np.radians(th)); ax.plot(X, Y, color=VERDE, lw=3, alpha=.8); flecha(ax, (X[5], Y[5]), (X[2], Y[2]), color=VERDE, lw=3, ms=15) if s else None
    flecha(ax, (c_[0]+.8, c_[1]), (c_[0]-.8, c_[1]), color=ORO, lw=2, est='<|-', ms=12) if 0 else flecha(ax, (c_[0]+.85, c_[1]), (c_[0]-.85, c_[1]), color=ORO, lw=2, ms=12); ax.text(c_[0], c_[1]+.22, r'$\mathbf{E}$ polar', ha='center', fontsize=8, color='#900090')
    L = [(6.35, AZUL, 'Corriente alineada hacia la ionosfera', 'R1 al amanecer, R2 al atardecer'), (5.35, OXIDO, 'Corriente alineada hacia afuera', 'R1 al atardecer, R2 al amanecer'), (4.35, VERDE, 'Electrochorros aurorales (Hall)', r'$\Delta B$ intenso: índices AU y AL'), (3.35, ORO, 'Campo eléctrico de convección', 'de amanecer a atardecer; corriente de Pedersen')]
    for y, q, a, b in L: ax.add_patch(Rectangle((7.15, y-.28), .45, .56, fc=q, ec='none')); ax.text(7.85, y+.14, a, fontsize=8.6, fontweight='bold', va='center'); ax.text(7.85, y-.22, b, fontsize=7.7, va='center', color='#333333')
    ax.add_patch(Rectangle((7.15, .45), 6.6, 1.95, fc=PAPEL, ec=ORO, lw=.8)); ax.text(10.45, 1.42, r'$\mathbf{J}_\perp=\Sigma_P\mathbf{E}_\perp+\Sigma_H\,\hat{\mathbf{b}}\times\mathbf{E}_\perp$'+'\n'+r'$j_\parallel=\nabla_\perp\cdot\mathbf{J}_\perp$,   $P_J=\int\Sigma_PE_\perp^2\,dA$', ha='center', va='center', fontsize=9.3, linespacing=1.8); guarda(fig, 'corrientes_mi')
def tormenta():
    t = np.arange(0, 96, .05); rng = np.random.default_rng(6); Bz = gaussian_filter(rng.normal(0, 1, len(t)), 12)*9; V = 380+8*gaussian_filter(rng.normal(0, 1, len(t)), 20)*3; n = 5+0*t; s = (t > 18) & (t < 27); c_ = (t >= 27) & (t < 51); V = np.where(t > 18, 380+320*np.exp(-np.clip(t-27, 0, None)/45), V); Bz = np.where(s, gaussian_filter(rng.normal(0, 1, len(t)), 4)*42, Bz); Bz = np.where(c_, -20*np.cos(np.pi*(t-27)/24)*np.sin(np.pi*np.clip((t-27)/24, 0, 1))**.3, Bz); n = np.where(s, 24, np.where(c_, 5, 5)); return t, Bz, V, n
@figura
def tormenta_modelo():
    t, Bz, V, n = tormenta(); P = 1.67e-6*n*V**2*1.2; Ey = V*np.clip(-Bz, 0, None)*1e-3; Vb = V*np.clip(-Bz, 0, None)*1e-3; Q = np.where(Vb > .49, -4.4*(Vb-.49), 0); tau = 2.4*np.exp(9.74/(4.69+Vb)); D_ = np.zeros_like(t); dt = t[1]-t[0]
    for i in range(1, len(t)): D_[i] = D_[i-1]+dt*(Q[i-1]-D_[i-1]/tau[i-1])
    Dst = D_+7.26*np.sqrt(P)-11; fig, ax = plt.subplots(4, 1, figsize=(W*.92, 4.4), sharex=True, gridspec_kw=dict(hspace=.08, height_ratios=[1, 1, 1, 1.5])); ax[0].plot(t, V, color=TINTA); ax[0].set_ylabel('$V$\n(km/s)'); ax[1].plot(t, P, color=VERDE); ax[1].set_ylabel(r'$P_{\rm din}$'+'\n(nPa)'); ax[2].plot(t, Bz, color=AZUL, lw=1); ax[2].fill_between(t, np.minimum(Bz, 0), 0, color=OXIDO, alpha=.35, lw=0); ax[2].axhline(0, color=GRIS, lw=.6); ax[2].set_ylabel('$B_z$\n(nT)'); ax[3].plot(t, Dst, color=TINTA, label='Dst'); ax[3].plot(t, D_, color=OXIDO, ls='--', lw=1.1, label=r'Dst$^*$'); ax[3].set(ylabel='Dst (nT)', xlabel='Tiempo (h)', xlim=(0, 96)); ax[3].legend(fontsize=7.5, loc='lower right')
    for a in ax: a.axvspan(18, 27, color=ORO, alpha=.14, lw=0); a.axvspan(27, 51, color=VIOLETA, alpha=.09, lw=0)
    ax[0].text(22.5, 725, 'envoltura', ha='center', fontsize=7.8); ax[0].text(39, 725, 'nube magnética', ha='center', fontsize=7.8); ax[0].set_ylim(340, 800); i = np.argmin(Dst); ax[3].annotate(f'mínimo −{abs(Dst[i]):.0f} nT', (t[i], Dst[i]), (t[i]+9, Dst[i]+12), fontsize=8, arrowprops=dict(arrowstyle='-', lw=.6)); ax[3].text(17.2, 34, 'comienzo\nsúbito', fontsize=7, ha='right', va='center'); ax[3].text(62, -88, 'recuperación', fontsize=8); ax[3].set_ylim(Dst.min()*1.12, 62); print(Dst.min(), D_.min(), P.max()); guarda(fig, 'tormenta_modelo')
@figura
def corrientes_dst():
    fig = plt.figure(figsize=(W, 2.9)); a = fig.add_axes([0, 0, .5, 1]); a.set_aspect('equal'); a.axis('off'); a.set(xlim=(-11.5, 12.5), ylim=(-11.5, 11.5)); t = np.linspace(-1.75, 1.75, 200); r = 9.8*(2/(1+np.cos(t)))**.58; a.fill(-r*np.cos(t), r*np.sin(t), color='#f2f2f2'); a.plot(-r*np.cos(t), r*np.sin(t), color=AZUL, lw=2.4); a.add_patch(Wedge((0, 0), 6.3, 0, 360, width=2.6, fc=OXIDO, alpha=.55, ec='none')); a.add_patch(Wedge((0, 0), 1, 90, 270, fc='#677ff7', ec=TINTA, lw=.7)); a.add_patch(Wedge((0, 0), 1, -90, 90, fc=TINTA, ec=TINTA, lw=.7)); q = np.radians(np.linspace(40, 150, 40)); a.plot(5*np.cos(q), 5*np.sin(q), color='white', lw=0)
    flecha(a, (5*np.cos(1.9), 5*np.sin(1.9)), (5*np.cos(1.2), 5*np.sin(1.2)), color='white', lw=2, rad=-.15, ms=14, z=8); flecha(a, (5*np.cos(-1.2), 5*np.sin(-1.2)), (5*np.cos(-1.9), 5*np.sin(-1.9)), color='white', lw=2, rad=-.15, ms=14, z=8); [flecha(a, (x, 7.5), (x, -7.5), color=VERDE, lw=1.4, ms=11) for x in (8.6, 10.6)]; flecha(a, (-9.55, 3), (-9.55, -3), color=AZUL, lw=2.4, ms=15); a.text(-11.4, 10.6, '(a)', fontweight='bold'); a.text(9.6, 8.2, 'corriente\nde cola', ha='center', fontsize=7.8, color=VERDE); a.text(0, -8.2, 'anillo de corriente', ha='center', fontsize=8, color=OXIDO); a.text(-4.0, -10.8, 'magnetopausa', fontsize=8, color=AZUL); a.text(-10.4, 0.0, '', fontsize=8); flecha(a, (-11.4, 7.6), (-8.2, 7.6), color=ORO, lw=1.5); a.text(-11.4, 8.1, 'viento\nsolar', fontsize=7.8, color='#900090')
    b = fig.add_axes([.60, .16, .39, .8]); E_ = np.linspace(0, 1.2e16, 50); E_ = np.linspace(0, 2e16, 50); D_ = -mu0/(2*np.pi)/3.1e-5/6.371e6**3*E_*1e9; b.plot(E_/1e15, D_, color=OXIDO); b.set(xlabel=r'Energía de las partículas (10$^{15}$ J)', ylabel=r'$\Delta B$ en el ecuador (nT)', xlim=(0, 20)); print(D_[-1]/20, np.interp(100, -D_, E_), np.interp(412, -D_, E_)); 
    for v, n in ((100, 'umbral de tormenta intensa'), (412, 'mayo de 2024'), (589, 'marzo de 1989')): b.axhline(-v, color=GRIS, ls=':', lw=.8); b.text(19.7 if v == 100 else .3, -v-8, n, ha='right' if v == 100 else 'left', va='top', fontsize=7.3, color=GRIS)
    b.set_ylim(-680, 0); letra(b, 'b', x=.88); guarda(fig, 'corrientes_dst')
@figura
def acoplamiento():
    th = np.linspace(0, 360, 361); s = np.abs(np.sin(np.radians(th)/2)); fig, ax = plt.subplots(1, 2, figsize=(W, 2.6), gridspec_kw=dict(wspace=.3)); ax[0].plot(th, s**4, color=AZUL, label=r'$\sin^4(\theta/2)$ (Akasofu)'); ax[0].plot(th, s**(8/3), color=OXIDO, label=r'$\sin^{8/3}(\theta/2)$ (Newell)'); ax[0].plot(th, np.clip(-np.cos(np.radians(th)), 0, None), color=GRIS, ls='--', label=r'$VB_s$'); ax[0].set(xlabel=r'Ángulo de reloj del IMF, $\theta$ (°)', ylabel='Acoplamiento relativo', xlim=(0, 360), ylim=(0, 1.42)); ax[0].set_xticks([0, 90, 180, 270, 360]); ax[0].legend(fontsize=7, loc='upper center'); letra(ax[0], 'a', y=.7)
    V = np.linspace(300, 1000, 80); B = np.linspace(0, 40, 80); X, Y = np.meshgrid(V, B); ep = 4*np.pi/mu0*X*1e3*(Y*1e-9)**2*(7*6.371e6)**2/1e12; cs = ax[1].contourf(X, Y, ep, [0, .1, .3, 1, 3, 10, 30, 100], cmap=SEC, norm=matplotlib.colors.PowerNorm(.35, 0, 60)); cb = fig.colorbar(cs, ax=ax[1], pad=.02); cb.set_label(r'$\epsilon$ (TW)'); ax[1].set(xlabel=r'$V$ (km s$^{-1}$)', ylabel=r'$B$ (nT), IMF sur'); letra(ax[1], 'b', color=TINTA); print('eps 400,5', 4*np.pi/mu0*4e5*(5e-9)**2*(7*6.371e6)**2, '700,20', 4*np.pi/mu0*7e5*(20e-9)**2*(7*6.371e6)**2); guarda(fig, 'acoplamiento')
@figura
def gic_red():
    fig, ax = plt.subplots(1, 2, figsize=(W, 2.6), gridspec_kw=dict(wspace=.3)); T = np.geomspace(1, 1e5, 100)
    for r, q in ((10, AZUL), (100, VERDE), (1000, ORO), (10000, OXIDO)): Z = np.sqrt(2*np.pi/T*mu0*r)/mu0; ax[0].loglog(T, Z*1e-9*1e6, color=q, label=fr'{r} $\Omega$ m'); ax[1].loglog(T, np.sqrt(2*r*T/2/np.pi/mu0)/1e3, color=q)
    ax[0].set(xlabel='Período (s)', ylabel=r'$|E|/|B|$ (mV km$^{-1}$ nT$^{-1}$)'); ax[0].legend(fontsize=7.3); letra(ax[0], 'a', y=.12); ax[1].set(xlabel='Período (s)', ylabel='Profundidad de penetración (km)'); letra(ax[1], 'b'); print(np.sqrt(2*np.pi/300*mu0*1000)/mu0*1e-3); guarda(fig, 'gic_red')
@figura
def puntos_lagrange():
    fig = plt.figure(figsize=(W, 2.9)); a = fig.add_axes([0, 0, .47, 1]); a.set_aspect('equal'); a.axis('off'); a.set(xlim=(-1.25, 1.3), ylim=(-1.2, 1.2)); t = np.linspace(0, 2*np.pi, 300); a.plot(np.cos(t), np.sin(t), color=GRISC, lw=.8, ls='--'); esfera(a, 0, 0, .13, z=5); a.plot(1, 0, 'o', color=AZUL, ms=8, mec='w', zorder=6); a.text(1.08, .0, 'Tierra', fontsize=8, va='center'); 
    for an, n, q in ((60, 'L4', VERDE), (-60, 'L5', OXIDO)): x, y = np.cos(np.radians(an)), np.sin(np.radians(an)); a.plot(x, y, 'D', color=q, ms=6, zorder=6); a.text(x+.08, y+.04*np.sign(y), n, fontsize=9, color=q); a.plot([0, x], [0, y], color=q, lw=.7, ls=':')
    a.plot(.93, 0, 'D', color=VIOLETA, ms=4.5, zorder=7); a.text(.84, .07, 'L1', fontsize=8.5, color=VIOLETA, ha='center'); w = np.radians(np.linspace(-19, 19, 40)); a.fill(np.r_[.17, .66*np.cos(w)], np.r_[0, .66*np.sin(w)], color=ORO, alpha=.45, lw=0, zorder=3); a.text(.50, -.025, 'CME', fontsize=8, ha='center', zorder=8); flecha(a, (.26, .15), (.13, .27), rad=.35, lw=1); a.text(-1.22, 1.08, '(a)', fontweight='bold'); a.text(-.95, -.35, 'rotación:\nL5 ve las regiones\n4–5 días antes', fontsize=7.6, color=OXIDO)
    b = fig.add_axes([.58, .17, .41, .77]); vr = np.array([600, 1000, 2000]); ph = np.linspace(0, 60, 100); s1 = 1/np.maximum(np.sin(np.radians(ph)), 1e-3)*0; b.plot(ph, np.sin(np.radians(ph)), color=VIOLETA, label='desde L1'); b.plot(ph, np.abs(np.sin(np.radians(60+ph))), color=OXIDO, label='desde L5'); b.plot(ph, np.abs(np.sin(np.radians(60-ph))), color=VERDE, label='desde L4'); b.set(xlabel='Longitud heliográfica de la CME (° oeste)', ylabel='Fracción de velocidad proyectada', ylim=(0, 1.35), xlim=(0, 60)); b.legend(fontsize=7.5, ncols=3, loc='upper center', columnspacing=.8, handlelength=1.1); letra(b, 'b', y=.82); guarda(fig, 'puntos_lagrange')
@figura
def cadena_incertidumbre():
    fig, ax = lienzo(W, 2.75, (0, 14)); ax.set_ylim(0, 5.9); N = [('Sol', 'campo coronal,\nerupción', AZUL, 'energía libre, topología'), ('Heliosfera', 'propagación,\ninteracción', VERDE, 'velocidad, $B_z$ interno'), ('Magnetosfera', 'reconexión,\nanillo de corriente', ORO, 'precondición, saturación'), ('Ionosfera y suelo', r'TEC, $dB/dt$,'+'\ndensidad neutra', OXIDO, 'conductividad local'), ('Usuario', 'umbral, costo,\nacción', VIOLETA, 'función de pérdida')]; w = 2.45
    for i, (t, s, q, u) in enumerate(N):
        x = .1+i*2.82; caja(ax, x, 2.75, w, 1.95, s, tit=t, tfc=q, ec=q, fs=7.7); ax.text(x+w/2, 1.95, u, ha='center', fontsize=7.2, color=GRIS, style='italic'); 
        if i < 4: flecha(ax, (x+w, 3.5), (x+2.82, 3.5), lw=1.4)
        g = np.linspace(-1.1, 1.1, 100); sg = .12+.085*i; ax.fill_between(x+w/2+g, .55, .55+.95*np.exp(-(g/sg)**2/2)*(.12/sg)**.35, color=q, alpha=.55, lw=0); ax.plot([x+.1, x+w-.1], [.55, .55], color=GRIS, lw=.6)
    [ax.text(.1+i*2.82+w/2, 5.3, h_, ha='center', va='center', fontsize=8, fontweight='bold') for i, h_ in enumerate(('horas a días', '1–4 días', '30–60 min', 'minutos', 'decisión'))]; ax.text(7, .12, 'La distribución del pronóstico se ensancha en cada eslabón si no se asimilan observaciones', ha='center', fontsize=7.6); guarda(fig, 'cadena_incertidumbre')
@figura
def asimilacion():
    rng = np.random.default_rng(3); N = 40; dt = .01; f = lambda x: np.array([10*(x[1]-x[0]), x[0]*(28-x[2])-x[1], x[0]*x[1]-8/3*x[2]])
    def rk(x): k1 = f(x); k2 = f(x+dt/2*k1); k3 = f(x+dt/2*k2); k4 = f(x+dt*k3); return x+dt/6*(k1+2*k2+2*k3+k4)
    x = np.array([1., 1, 20]); [x := rk(x) for _ in range(1000)]; E = x[:, None]+rng.normal(0, 2, (3, N)); L = E.copy(); X, M1, M2, O = [], [], [], []; R = 2.
    for i in range(1200):
        x = rk(x); E = rk(E); L = rk(L); X.append(x[0]); 
        if i % 25 == 24: y = x[0]+rng.normal(0, R); O.append((i*dt, y)); A = E-E.mean(1, keepdims=True); K = A@A[0]/(N-1)/(A[0]@A[0]/(N-1)+R**2); E = E+K[:, None]*(y+rng.normal(0, R, N)-E[0]); E = E.mean(1, keepdims=True)+1.04*(E-E.mean(1, keepdims=True))
        M1.append(E[0].copy()); M2.append(L[0].copy())
    t = np.arange(1200)*dt; M1, M2 = np.array(M1), np.array(M2); fig, ax = plt.subplots(2, 1, figsize=(W, 3.35), sharex=True, gridspec_kw=dict(hspace=.09))
    for a, M, q, n in ((ax[0], M2, AZUL, 'Ensamble libre'), (ax[1], M1, OXIDO, 'Con asimilación (EnKF, 40 miembros)')): a.plot(t, M[:, ::2], color=q, lw=.35, alpha=.35); a.plot(t, M.mean(1), color=q, lw=1.4, label='media del ensamble'); a.plot(t, X, color=TINTA, lw=1.2, ls='--', label='estado verdadero'); a.set(ylabel='$x$', ylim=(-24, 33), xlim=(0, 12)); a.text(.012, .9, n, transform=a.transAxes, va='center', fontsize=8.2)
    ax[1].plot(*np.array(O).T, '.', color=ORO, ms=4, label='observaciones', zorder=6); ax[0].plot([], [], '.', color=ORO, label='observaciones'); ax[0].legend(ncols=4, fontsize=7.4, loc='lower right', bbox_to_anchor=(1.01, .98)); ax[1].set_xlabel('Tiempo (unidades del modelo de Lorenz)'); print(np.sqrt(np.mean((M1.mean(1)[300:]-X[300:])**2)), np.sqrt(np.mean((M2.mean(1)[300:]-X[300:])**2))); guarda(fig, 'asimilacion')
@figura
def verificacion():
    rng = np.random.default_rng(8); n = 6000; z = rng.normal(size=n); p = 1/(1+np.exp(-(-2.6+1.5*z))); o = rng.random(n) < p; f = np.clip(1/(1+np.exp(-(-1.2+2.3*z))), 0, 1); fig, ax = plt.subplots(1, 3, figsize=(W, 2.5), gridspec_kw=dict(wspace=.42)); b = np.linspace(0, 1, 11)
    for q, F, l in ((AZUL, p, 'calibrado'), (OXIDO, f, 'sobreconfiado')): i = np.digitize(F, b)-1; x = [F[i == k].mean() for k in range(10) if (i == k).sum() > 8]; y = [o[i == k].mean() for k in range(10) if (i == k).sum() > 8]; ax[0].plot(x, y, 'o-', color=q, ms=3.5, lw=1, label=l); print(l, np.mean((F-o)**2), o.mean()*(1-o.mean()))
    ax[0].plot([0, 1], [0, 1], color=GRIS, lw=.8, ls='--'); ax[0].set(xlabel='Probabilidad pronosticada', ylabel='Frecuencia observada', xlim=(0, 1), ylim=(0, 1)); ax[0].legend(fontsize=6.9, loc='upper left', bbox_to_anchor=(-.02, .92), handlelength=1.2); letra(ax[0], 'a'); th = np.linspace(0, 1, 300); tp = np.array([(p[o] > t).mean() for t in th]); fp = np.array([(p[~o] > t).mean() for t in th]); ax[1].plot(fp, tp, color=TINTA); k = np.argmax(tp-fp); ax[1].plot(fp[k], tp[k], 'o', color=OXIDO); ax[1].plot([fp[k]]*2, [fp[k], tp[k]], color=OXIDO, lw=1, ls=':'); ax[1].text(.42, .2, f'TSS = {tp[k]-fp[k]:.2f}', fontsize=7.5, color=OXIDO); ax[1].plot([0, 1], [0, 1], color=GRIS, lw=.8, ls='--'); ax[1].set(xlabel='Tasa de falsas alarmas', ylabel='Tasa de detección', xlim=(0, 1), ylim=(0, 1)); letra(ax[1], 'b', x=.85, y=.12)
    s = o.mean(); a = np.linspace(.01, .99, 150)
    for q, F, l in ((AZUL, p, 'umbral óptimo'), ): V = []; 
    for tt, q, l in ((None, AZUL, r'umbral $=C/L$'), (.5, ORO, 'umbral 0.5'), (.1, OXIDO, 'umbral 0.1')):
        V = []
        for r in a: u = r if tt is None else tt; H = (p[o] > u).mean(); Fa = (p[~o] > u).mean(); V.append((min(r, s)-Fa*r*(1-s)+H*s*(1-r)-s)/(min(r, s)-s*r))
        ax[2].plot(a, V, color=q, label=l)
    ax[2].axhline(0, color=GRIS, lw=.7); ax[2].set(xlabel='Costo/pérdida, $C/L$', ylabel='Valor económico relativo', ylim=(-.2, 1.05), xlim=(0, 1)); ax[2].legend(fontsize=6.9, loc='upper right', handlelength=1.2); letra(ax[2], 'c'); guarda(fig, 'verificacion')
@figura
def servicio():
    fig, ax = lienzo(W, 3.2, (0, 14)); ax.set_ylim(0, 6.9); N = [('Observación', 'satélites en L1 y GEO\nmagnetómetros, GNSS\nredundancia y calidad', AZUL), ('Estimación', 'modelos físicos,\nempíricos y de datos\nensambles, asimilación', VERDE), ('Productos', 'probabilidad de excedencia\nescenarios, alertas\nindicadores de impacto', ORO), ('Decisión', 'energía, aviación,\nsatélites, GNSS\nprotocolos y costos', OXIDO)]; w = 3.0
    for i, (t, s, q) in enumerate(N): x = .1+i*3.6; caja(ax, x, 3.0, w, 2.55, s, tit=t, tfc=q, ec=q, fs=7.8, ls=1.4); flecha(ax, (x+w, 4.0), (x+3.6, 4.0), lw=1.6) if i < 3 else None
    ax.add_patch(Rectangle((.1, .5), 13.8, .95, fc='#f1f1f1', ec=GRISC, lw=.7)); ax.text(7, .98, 'Verificación continua: fiabilidad, resolución, latencia, disponibilidad y registro de cambios', ha='center', va='center', fontsize=8.4)
    for i in range(4): x = .1+i*3.6+w/2; flecha(ax, (x-.4, 2.95), (x-.4, 1.5), color=GRIS, lw=1); flecha(ax, (x+.4, 1.5), (x+.4, 2.95), color=GRIS, lw=1)
    flecha(ax, (2.2, 6.25), (11.8, 6.25), color=AZUL, lw=1.3); ax.text(7, 6.42, 'De la investigación a la operación (R2O)', ha='center', fontsize=8.2, color=AZUL); flecha(ax, (11.8, 5.95), (2.2, 5.95), color=OXIDO, lw=1.3); ax.text(7, 5.68, 'De la operación a la investigación (O2R)', ha='center', fontsize=8.2, color=OXIDO); guarda(fig, 'servicio')
@figura
def surya():
    fig, ax = lienzo(W, 2.75, (0, 14)); ax.set_ylim(0, 5.9); rng = np.random.default_rng(1)
    for k in range(6): esfera(ax, .95+.13*k, 3.75-.1*k, .72, base=['#22c230', '#e15a00', '#e15a00', '#17afcd', '#0c30e3', '#e45b00'][k], claro='#fff4c0', borde='#700000', z=2+k)
    ax.set(xlim=(0, 14), ylim=(0, 5.9)); ax.text(1.3, 5.05, r'Entrada: $t-\Delta t$ y $t$', ha='center', fontsize=8.2, fontweight='bold'); ax.text(1.3, 2.05, '8 canales AIA\n5 mapas HMI\n4096 × 4096 píxeles', ha='center', fontsize=7.6, va='center'); flecha(ax, (2.55, 3.5), (3.15, 3.5), lw=1.5)
    caja(ax, 3.2, 2.3, 1.75, 2.4, 'parches y\nproyección\nlineal', tit='Tokens', tfc=GRIS, ec=GRIS, fs=7.7); flecha(ax, (4.95, 3.5), (5.45, 3.5), lw=1.5); caja(ax, 5.5, 2.3, 2.15, 2.4, 'filtros globales\naprendidos en\nFourier', tit='Bloques\nespectrales', tfc=AZUL, ec=AZUL, fs=7.7); flecha(ax, (7.65, 3.5), (8.15, 3.5), lw=1.5); caja(ax, 8.2, 2.3, 2.25, 2.4, 'ventanas locales\ny proyección\nde largo alcance', tit='Atención\nlargo–corto', tfc=VERDE, ec=VERDE, fs=7.7); flecha(ax, (10.45, 3.5), (10.95, 3.5), lw=1.5); caja(ax, 11.0, 2.3, 1.15, 2.4, 'decodi-\nficador', fs=7.7, fc='#f6f6f6'); flecha(ax, (12.15, 3.5), (12.55, 3.5), lw=1.5); esfera(ax, 13.25, 3.5, .62, z=4); ax.set(xlim=(0, 14), ylim=(0, 5.9)); ax.text(13.25, 4.4, r'$t+\Delta t$', ha='center', fontsize=9)
    ax.add_patch(Rectangle((3.2, .35), 10.7, 1.2, fc=PAPEL, ec=ORO, lw=.8)); ax.text(8.55, .95, 'Ajuste fino con LoRA: fulguraciones · segmentación de regiones activas · viento solar · espectro EUV', ha='center', va='center', fontsize=7.9); flecha(ax, (9.3, 2.25), (9.3, 1.6), color=ORO, lw=1.4); ax.text(8.0, 5.3, '366 millones de parámetros, entrenados con observaciones de SDO', ha='center', fontsize=8); guarda(fig, 'surya')
@figura
def ml_fulguraciones():
    fig, ax = lienzo(W, 3.0, (0, 14)); ax.set_ylim(0, 6.45)
    for y, t, q, B in ((3.55, 'A. Parámetros físicos', AZUL, [('Magnetograma\nvectorial', 'HMI/SHARP'), ('Descriptores', r'$\Phi$, $\nabla B$, $\alpha$, $R$, $\rho_{\rm exc}$'), ('Clasificador', 'logística, SVM,\nárboles'), ('Probabilidad', 'interpretable')]), (.35, 'B. Aprendizaje de extremo a extremo', OXIDO, [('Secuencias\nHMI + AIA', 'recortes o disco'), ('Representación\naprendida', 'CNN, transformador'), ('Cabeza de\npredicción', 'clase o supervivencia'), ('Probabilidad', 'requiere explicación')])):
        ax.text(.1, y+2.35, t, fontsize=9, fontweight='bold', color=q)
        for i, (a, b) in enumerate(B): x = .1+i*3.6; ax.add_patch(Rectangle((x, y), 2.95, 2.0, fc='white', ec=q, lw=1)); ax.add_patch(Rectangle((x, y), .1, 2.0, fc=q, ec='none')); ax.text(x+1.55, y+1.3, a, ha='center', va='center', fontsize=8.4, fontweight='bold'); ax.text(x+1.55, y+.45, b, ha='center', va='center', fontsize=7.5, color='#333333'); flecha(ax, (x+2.95, y+1), (x+3.6, y+1), color=q, lw=1.4) if i < 3 else None
    guarda(fig, 'ml_fulguraciones')
@figura
def ml_inversion():
    fig, ax = lienzo(W, 3.3, (0, 14)); ax.set_ylim(0, 7.1)
    for x, t, q in ((.1, '(a) Iterativa', AZUL), (4.85, '(b) Amortizada', ORO), (9.6, '(c) Híbrida', OXIDO)): ax.text(x, 6.8, t, fontweight='bold', color=q, va='center')
    b = lambda x, y, t, q, w=1.95, h_=.95: caja(ax, x, y, w, h_, t, ec=q, fs=7.7)
    b(.1, 5.2, r'modelo $\mathbf{x}_k$', AZUL); b(2.4, 5.2, r'síntesis $\mathscr{F}(\mathbf{x}_k)$', AZUL); b(2.4, 3.2, r'residuo $\chi^2$ con $\mathbf{y}$', AZUL); b(.1, 3.2, 'funciones\nrespuesta', AZUL); flecha(ax, (2.05, 5.67), (2.4, 5.67), color=AZUL); flecha(ax, (3.37, 5.2), (3.37, 4.15), color=AZUL); flecha(ax, (2.4, 3.67), (2.05, 3.67), color=AZUL); flecha(ax, (1.07, 4.15), (1.07, 5.2), color=AZUL); ax.text(2.2, 2.45, 'minutos a horas por mapa\nresiduo siempre disponible', ha='center', va='center', fontsize=7.5, color='#333333')
    b(4.85, 5.2, r'simulación y'+'\n'+r'síntesis $(\mathbf{x},\mathbf{y})$', ORO); b(7.15, 5.2, r'entrenar $g_\phi$', ORO); b(4.85, 3.2, r'observación $\mathbf{y}$', ORO); b(7.15, 3.2, r'$\hat{\mathbf{x}}=g_\phi(\mathbf{y})$', ORO); flecha(ax, (6.8, 5.67), (7.15, 5.67), color=ORO); flecha(ax, (8.12, 5.2), (8.12, 4.15), color=ORO); flecha(ax, (6.8, 3.67), (7.15, 3.67), color=ORO); ax.text(6.95, 2.45, 'segundos por mapa\nriesgo: salto de dominio', ha='center', va='center', fontsize=7.5, color='#333333')
    b(9.6, 5.2, r'observación $\mathbf{y}$', OXIDO); b(11.9, 5.2, r'red $g_\phi(\mathbf{y})$', OXIDO); b(11.9, 3.2, r'$\mathscr{F}$ diferenciable', OXIDO); b(9.6, 3.2, r'$\|\mathbf{y}-\mathscr{F}(g_\phi)\|^2$', OXIDO); flecha(ax, (11.55, 5.67), (11.9, 5.67), color=OXIDO); flecha(ax, (12.87, 5.2), (12.87, 4.15), color=OXIDO); flecha(ax, (11.9, 3.67), (11.55, 3.67), color=OXIDO); flecha(ax, (10.57, 5.2), (10.57, 4.15), color=OXIDO); flecha(ax, (11.0, 4.15), (11.95, 5.2), color=OXIDO, ls='--'); ax.text(11.7, 2.45, 'sin etiquetas\nla física actúa como pérdida', ha='center', va='center', fontsize=7.5, color='#333333'); lam = np.linspace(-1, 1, 200)
    for x in (1.0, 5.75, 10.5): 
        for k, (f, q) in enumerate(((lambda l: 1-.7*np.exp(-(l/.25)**2), TINTA), (lambda l: -l*np.exp(-(l/.25)**2)*3, OXIDO))): ax.plot(x+.0+k*1.45+.5*lam, .7+.75*f(lam)*(1 if k == 0 else .9)+(.35 if k else 0), color=q, lw=1)
        ax.text(x, .28, '$I$', ha='center', fontsize=8); ax.text(x+1.45, .28, '$V$', ha='center', fontsize=8)
    guarda(fig, 'ml_inversion')
@figura
def particiones():
    rng = np.random.default_rng(0); fig, ax = plt.subplots(3, 1, figsize=(W, 2.9), sharex=True, gridspec_kw=dict(hspace=.35)); t = np.arange(2010.5, 2025, .02); act = 60*np.exp(-((t-2013.8)/2.2)**2)+95*np.exp(-((t-2024.3)/2.3)**2)+4; ar = (t*52/2).astype(int)
    for a, k in zip(ax, range(3)):
        if k == 0: te = rng.random(len(t)) < .2; n = '(a) Aleatoria: instantes vecinos en ambos conjuntos (fuga)'
        if k == 1: s = rng.random(ar.max()+1) < .2; te = s[ar]; n = '(b) Por región activa: sin fuga morfológica, pero misma fase del ciclo'
        if k == 2: te = t > 2021; n = '(c) Temporal con intervalo de guarda: evalúa un ciclo no visto'
        g = (t > 2020.5) & (t <= 2021) if k == 2 else np.zeros_like(te); a.bar(t[~te & ~g], act[~te & ~g], width=.021, color=AZUL, lw=0); a.bar(t[te], act[te], width=.021, color=OXIDO, lw=0); a.set(yticks=[], xlim=(2010.5, 2025), ylim=(0, 105)); a.set_title(n, fontsize=8.3, pad=2.5); [a.spines[s_].set_visible(False) for s_ in ('top', 'right', 'left')]; a.tick_params(top=False, right=False)
    ax[2].set_xlabel('Año'); ax[0].plot([], [], 's', color=AZUL, label='entrenamiento'); ax[0].plot([], [], 's', color=OXIDO, label='prueba'); fig.legend(*ax[0].get_legend_handles_labels(), loc='upper right', bbox_to_anchor=(.9, .97), fontsize=7.6, ncols=2); guarda(fig, 'particiones')
@figura
def numerica():
    fig, ax = plt.subplots(1, 3, figsize=(W, 2.45), gridspec_kw=dict(wspace=.42)); H = 1.; er = [[], []]; hs = np.array([1, .5, .25, .125, .0625, .03125])/2
    for q in hs:
        n = int(5/q); r = 1.; r2 = 1.
        for _ in range(n): r = r*(1-q); r2 = r2*(1-q+q*q/2-q**3/6+q**4/24)
        er[0].append(abs(r/np.exp(-5)-1)); er[1].append(abs(r2/np.exp(-5)-1))
    ax[0].loglog(hs, er[0], 'o-', color=OXIDO, ms=3.5, lw=1, label='Euler'); ax[0].loglog(hs, er[1], 's-', color=AZUL, ms=3.5, lw=1, label='RK4'); ax[0].set(xlabel=r'$\Delta z/H$', ylabel='Error relativo'); ax[0].xaxis.set_minor_formatter(matplotlib.ticker.NullFormatter()); ax[0].set_xlim(.01, 1); ax[0].legend(fontsize=7.3, loc='lower right'); letra(ax[0], 'a'); N = 200; x = (np.arange(N)+.5)/N; u0 = np.where((x > .15) & (x < .35), 1, 0)+np.exp(-((x-.7)/.05)**2)
    def paso(u, m, C): 
        if m == 0: return u-C*(u-np.roll(u, 1))
        if m == 1: return u-.5*C*(np.roll(u, -1)-np.roll(u, 1))+.5*C*C*(np.roll(u, -1)-2*u+np.roll(u, 1))
        d = u-np.roll(u, 1); e_ = np.roll(u, -1)-u; s = np.where(d*e_ > 0, 2*d*e_/np.where(d+e_ == 0, 1, d+e_), 0); F = u+.5*(1-C)*s; return u-C*(F-np.roll(F, 1))
    ax[1].plot(x, u0, color=GRIS, lw=1, label='exacta')
    for m, q, n in ((0, AZUL, 'upwind'), (1, ORO, 'Lax–Wendroff'), (2, OXIDO, 'TVD')):
        u = u0.copy(); 
        for _ in range(int(N/.8)): u = paso(u, m, .8)
        ax[1].plot(x, u, color=q, lw=1.1, label=n)
    ax[1].set(xlabel='$x$', ylabel='$u$ tras un período', ylim=(-.35, 1.9)); ax[1].legend(fontsize=6.7, loc='upper center', ncols=2, columnspacing=.5, handlelength=.8); letra(ax[1], 'b', x=.84, y=.12)
    for C, q in ((.9, VERDE), (1.0, TINTA), (1.05, OXIDO)):
        u = np.exp(-((x-.5)/.05)**2)+1e-6*np.sin(np.pi*N*x*1.0+.3); m = [];
        for _ in range(260): u = paso(u, 0, C); m.append(np.abs(u).max())
        ax[2].semilogy(m, color=q, label=f'C = {C}')
    ax[2].set(xlabel='Paso de tiempo', ylabel=r'máx $|u|$', ylim=(.1, 1e6)); ax[2].legend(fontsize=7.3); letra(ax[2], 'c', x=.85, y=.12); guarda(fig, 'numerica')
@figura
def jhv():
    fig = plt.figure(figsize=(W, 3.0)); a = fig.add_axes([0, .02, .42, .9]); a.axis('off'); a.set(xlim=(0, 10), ylim=(0, 10)); a.text(0, 10.2, '(a) Descomposición en ondículas y niveles', fontsize=8.6, fontweight='bold'); from astropy.io import fits
    with fits.open(DATOS+'/AIA20110607_063302_0171_lowres.fits') as hh: d = np.asarray(hh[-1].data, float)
    d = np.clip(d, 5, 9000)**.35; s = 9.2; x, y = 0, .3; im = d; cm = LinearSegmentedColormap.from_list('g', ['#0d0800', '#7a5200', '#e0ab30', '#fffbe0'])
    for n in range(4):
        m = im.shape[0]//2; b = im[:2*m, :2*m]; LL = .25*(b[::2, ::2]+b[1::2, ::2]+b[::2, 1::2]+b[1::2, 1::2]); LH = .25*(b[::2, ::2]-b[1::2, ::2]+b[::2, 1::2]-b[1::2, 1::2]); HL = .25*(b[::2, ::2]+b[1::2, ::2]-b[::2, 1::2]-b[1::2, 1::2]); HH = .25*(b[::2, ::2]-b[1::2, ::2]-b[::2, 1::2]+b[1::2, 1::2]); h_ = s/2; v = 2.2*LH.std()
        for M, X, Y in ((HL, x+h_, y+h_), (LH, x, y), (HH, x+h_, y)): a.imshow(M, extent=(X, X+h_, Y, Y+h_), origin='lower', cmap='gray', vmin=-v, vmax=v)
        im = LL; y = y+h_; s = h_
    a.imshow(im, extent=(x, x+s, y, y+s), origin='lower', cmap=cm); [a.plot([0, 9.2], [.3+4.6]*2, color='w', lw=.6), a.plot([4.6]*2, [.3, 9.5], color='w', lw=.6)]; a.set(xlim=(0, 10), ylim=(0, 10.6))
    b = fig.add_axes([.46, .02, .54, .96]); b.axis('off'); b.set(xlim=(0, 10), ylim=(0, 8.6)); b.text(.1, 8.25, '(b) Cliente y servidor', fontsize=8.6, fontweight='bold', va='center')
    caja(b, .1, 1.0, 3.3, 6.5, 'archivo JP2\nmetadatos FITS\nen XML\n\nniveles de\nresolución\ny calidad', tit='Servidor', tfc=AZUL, ec=AZUL, fs=8); caja(b, 6.6, 1.0, 3.3, 6.5, 'JHelioviewer\n\ndecodifica solo\nlos bloques\nvisibles y refina\nprogresivamente', tit='Cliente', tfc=OXIDO, ec=OXIDO, fs=8); flecha(b, (6.5, 5.6), (3.5, 5.6), color=OXIDO, lw=1.4); b.text(5, 5.85, 'región, nivel,\ncalidad, tiempo', ha='center', fontsize=7.6, va='bottom'); flecha(b, (3.5, 3.1), (6.5, 3.1), color=AZUL, lw=1.4); b.text(5, 3.3, 'paquetes JPIP\nnecesarios', ha='center', fontsize=7.6, va='bottom'); guarda(fig, 'jhv')
@figura
def rotacion_medida():
    from astropy.io import fits
    fig, ax = plt.subplots(1, 2, figsize=(W, 2.6), gridspec_kw=dict(wspace=.5)); la = np.linspace(0, 80, 100); m = np.sin(np.radians(la))**2; ax[0].plot(la, 14.713-2.396*m-1.787*m**2, color=OXIDO, label='Snodgrass y Ulrich (1990)'); s = ax[0].twinx(); s.set_ylim(9.5/360/86400*1e9*1, 15.5/360/86400*1e9); s.set_ylabel('nHz'); ax[0].axhline(14.18, color=GRIS, ls=':', lw=1); ax[0].text(79, 14.26, 'Carrington (sidérea)', ha='right', fontsize=7.4, color=GRIS); ax[0].set(xlabel='Latitud (°)', ylabel=r'$\Omega$ sidérea (° d$^{-1}$)', ylim=(9.5, 15.5), xlim=(0, 80)); ax[0].tick_params(right=False); ax[0].legend(fontsize=6.6, loc='lower left', handlelength=1); letra(ax[0], 'a', x=.9)
    with fits.open(DATOS+'/HMI20110607_063211_los_lowres.fits') as hh: d = np.nan_to_num(np.array(hh[0].data, float))[::-1, ::-1]
    n = d.shape[0]; H = 2.4; c_ = n//2; w = 64; y0, x0 = c_+110, c_-40; A = d[y0-w:y0+w, x0-w:x0+w]; rng = np.random.default_rng(1); B = np.roll(d, (0, 9), (0, 1))[y0-w:y0+w, x0-w:x0+w]+rng.normal(0, 25, (2*w, 2*w)); FA, FB = np.fft.fft2((A-A.mean())*np.outer(np.hanning(2*w), np.hanning(2*w))), np.fft.fft2((B-B.mean())*np.outer(np.hanning(2*w), np.hanning(2*w))); C = np.fft.fftshift(np.fft.ifft2(FB*np.conj(FA)).real); C /= C.max(); im = ax[1].imshow(C, extent=(-w, w, -w, w), origin='lower', cmap=SEC, vmin=0); p = np.unravel_index(np.argmax(C), C.shape); ax[1].plot(p[1]-w+.5, p[0]-w+.5, '+', color=AZUL, ms=11, mew=1.6); ax[1].set(xlim=(-30, 30), ylim=(-30, 30), xlabel=r'$\Delta x$ (píxeles)', ylabel=r'$\Delta y$ (píxeles)'); fig.colorbar(im, ax=ax[1], fraction=.046, pad=.03).set_label('Correlación'); letra(ax[1], 'b'); print(p[1]-w, p[0]-w); guarda(fig, 'rotacion_medida')
if __name__ == '__main__': main()
