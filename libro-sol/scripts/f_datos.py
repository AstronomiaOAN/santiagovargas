"""Figuras construidas con observaciones reales (SDO, GOES, RHESSI, CALLISTO, PSP, SILSO, ASTM)."""
from estilo import *
from astropy.io import fits
import warnings; warnings.filterwarnings('ignore')
def lee(n, e=-1):
    with fits.open(os.path.join(DATOS, n)) as hh: hdu = hh[e]; return np.asarray(hdu.data, float), hdu.header
def aia(n):
    d, H = lee(n); return d/H.get('EXPTIME', 1), H
def rot(d, H):
    from scipy.ndimage import rotate
    a = H.get('CROTA2', 0); return rotate(np.nan_to_num(d), a, reshape=False, order=1) if abs(a) > .5 else d
CM = {94: ['#02100a', '#1d5a45', '#6fc3a0', '#f2fff9'], 131: ['#02100f', '#0f5f66', '#5bc4c4', '#f1ffff'], 171: ['#0d0800', '#7a5200', '#e0ab30', '#fffbe0'],
      193: ['#0c0703', '#6b4423', '#cf9a60', '#fff8ea'], 211: ['#0c0410', '#5f2f63', '#c183bd', '#fff1ff'], 304: ['#100200', '#8a1f08', '#e8652c', '#fff1e0'],
      335: ['#02060f', '#1f4380', '#7da6dd', '#f1f7ff'], 1600: ['#0a0a02', '#66661e', '#c3c06a', '#fffff0']}
def cmap(w): return LinearSegmentedColormap.from_list(str(w), CM[w])
@figura
def sol_multicanal():
    A = [(1600, 'AIA20110607_063305_1600_lowres.fits', r'1600 Å · fotosfera alta y RT', (20, 400)), (304, 'AIA20110607_063334_0304_lowres.fits', r'304 Å · He II, $10^{4.7}$ K', (1, 250)),
         (171, 'AIA20110607_063302_0171_lowres.fits', r'171 Å · Fe IX, $10^{5.8}$ K', (15, 3000)), (193, 'AIA20110607_063307_0193_lowres.fits', r'193 Å · Fe XII, $10^{6.2}$ K', (20, 4000)),
         (211, 'AIA20110607_063302_0211_lowres.fits', r'211 Å · Fe XIV, $10^{6.3}$ K', (5, 1800)), (335, 'AIA20110607_063303_0335_lowres.fits', r'335 Å · Fe XVI, $10^{6.4}$ K', (.3, 90)),
         (94, 'AIA20110607_063305_0094_lowres.fits', r'94 Å · Fe XVIII, $10^{6.8}$ K', (.25, 40))]
    fig, axs = plt.subplots(2, 4, figsize=(W, 3.62)); axs = axs.ravel()
    d, H = lee('HMI20110607_063211_los_lowres.fits'); d = rot(d, H); s = H['CDELT1']*d.shape[0]/2
    axs[0].imshow(d, cmap='gray', vmin=-90, vmax=90, origin='lower', extent=(-s, s, -s, s)); axs[0].set_title('HMI · campo longitudinal', fontsize=7.3, pad=2.5)
    for ax, (w, n, t, (a, b)) in zip(axs[1:], A):
        d, H = aia(n); s = H['CDELT1']*d.shape[0]/2
        n_ = d.shape[0]; yy, xx = np.mgrid[:n_, :n_]; dk = d[np.hypot(yy-n_/2, xx-n_/2)*H['CDELT1'] < 900]; a, b = (np.percentile(dk, 1)*.35, np.percentile(dk, 99.93)) if w != 1600 else (np.percentile(dk, .5)*.45, np.percentile(dk, 99.9)); ax.imshow(np.clip(d, a, b), cmap=cmap(w), norm=PowerNorm(.35 if w not in (1600, 304) else .5, max(a, 0), b), origin='lower', extent=(-s, s, -s, s)); ax.set_title(t, fontsize=7.3, pad=2.5)
    for ax in axs: ax.set(xlim=(-1180, 1180), ylim=(-1180, 1180), xticks=[], yticks=[]); ax.set_facecolor('k'); [q.set_visible(False) for q in ax.spines.values()]
    axs[0].set_facecolor('#808080')
    fig.subplots_adjust(0, 0, 1, .95, wspace=.02, hspace=.11); guarda(fig, 'sol_multicanal')
@figura
def hmi_region():
    d, H = lee('HMI20110607_063211_los_lowres.fits'); d = rot(d, H); s = H['CDELT1']; n = d.shape[0]; E = s*n/2
    from scipy.ndimage import gaussian_filter
    Y, X = np.mgrid[:n, :n]; r = np.hypot(X-n/2, Y-n/2)*s; m = np.where(r < 800, np.abs(np.nan_to_num(d)), 0)
    iy, ix = np.unravel_index(np.argmax(gaussian_filter(m, 12)), m.shape); x0, y0 = (ix-n/2)*s, (iy-n/2)*s; L = 130
    fig = plt.figure(figsize=(W, 3.1)); a1 = fig.add_axes([.07, .12, .41, .86]); a2 = fig.add_axes([.575, .12, .41, .86])
    im = a1.imshow(d, cmap='gray', vmin=-110, vmax=110, origin='lower', extent=(-E, E, -E, E)); a1.add_patch(Rectangle((x0-L, y0-L), 2*L, 2*L, fc='none', ec=ORO, lw=1.2))
    a1.set(xlim=(-1080, 1080), ylim=(-1080, 1080), xlabel='X (segundos de arco)', ylabel='Y (segundos de arco)'); letra(a1, 'a')
    im = a2.imshow(d, cmap=DIV, vmin=-1200, vmax=1200, origin='lower', extent=(-E, E, -E, E), interpolation='bicubic'); a2.set(xlim=(x0-L, x0+L), ylim=(y0-L, y0+L), xlabel='X (segundos de arco)')
    for q in a2.spines.values(): q.set(color=ORO, lw=1.4)
    cb = fig.colorbar(im, ax=a2, fraction=.045, pad=.02); cb.set_label(r'$B_{\rm LOS}$ (G)'); letra(a2, 'b'); guarda(fig, 'hmi_region')
    print('zoom', x0, y0, 'max', np.nanmax(d), np.nanmin(d))
@figura
def erupcion_193():
    N = ['AIA20110607_063307_0193_cutout.fits', 'AIA20110607_063931_0193_cutout.fits', 'AIA20110607_064555_0193_cutout.fits', 'AIA20110607_065843_0193_cutout.fits']; T = ['06:33:07', '06:39:31', '06:45:55', '06:58:43']
    fig, axs = plt.subplots(1, 4, figsize=(W, 2.0))
    for ax, n, t in zip(axs, N, T):
        d, H = aia(n); ny, nx = d.shape; ax.imshow(np.clip(d, 15, 4000), cmap=cmap(193), norm=LogNorm(25, 4000), origin='lower'); ax.set(xticks=[], yticks=[]); ax.text(.04, .95, t+' UT', transform=ax.transAxes, color='w', fontsize=7.5, va='top')
        [q.set_visible(False) for q in ax.spines.values()]
    L = 100/.0725/H['CDELT1']/10*1  # 100 Mm en px: 1 arcsec=0.725 Mm
    L = 100/.725/H['CDELT1']; axs[0].plot([.06*nx, .06*nx+L], [.07*ny]*2, color='w', lw=2); axs[0].text(.06*nx, .1*ny, '100 Mm', color='w', fontsize=7)
    fig.subplots_adjust(0, 0, 1, 1, wspace=.02); guarda(fig, 'erupcion_193')
@figura
def goes_rhessi():
    with fits.open(DATOS+'/go1520110607.fits') as hh: r = hh[2].data; t = r['TIME'][0]/3600; F = r['FLUX'][0]
    with fits.open(DATOS+'/hsi_obssumm_20110607_025.fits') as hh:
        # Tasas de cuentas del 'observing summary' (bandas estándar, 4 s), comprimidas en un byte
        q = hh['HSI_OBSSUMMRATEDATA'].data['COUNTRATE'].astype(int); info = hh['HSI_OBSSUMMRATEINFO'].data; E = info['ENERGY_EDGES'][0]; base = np.arange(16); tabla = np.zeros(256, int); s_ = 0
        for i in range(16):
            tabla[16*i:16*(i+1)] = base*2**i+s_
            s_ = tabla[16*(i+1)-1]+2**i
        R = tabla[q]; tr = (np.arange(len(R))+.5)*4/3600
    fig, ax = plt.subplots(2, 1, figsize=(W*.8, 3.7), sharex=True, gridspec_kw=dict(height_ratios=[2, 1], hspace=.06))
    ok = (t > 5.9) & (t < 8.5); l, s = F[:, 0], F[:, 1]
    ax[0].semilogy(t[ok], l[ok], color=OXIDO, label='1–8 Å'); ax[0].semilogy(t[ok], np.clip(s[ok], 1e-9, None), color=AZUL, label='0.5–4 Å')
    for y, k in zip([1e-7, 1e-6, 1e-5], 'BCM'): ax[0].axhline(y, color=GRISC, lw=.6); ax[0].text(8.47, y*1.15, k, ha='right', fontsize=8, color=GRIS)
    ax[0].set(ylim=(1e-8, 1e-4), ylabel=r'Flujo (W m$^{-2}$)'); ax[0].legend(loc='upper right', ncols=2)
    dl = np.gradient(np.convolve(l, np.ones(15)/15, 'same'), t*3600); ax[1].plot(t[ok], dl[ok]*1e8, color=TINTA, lw=1, label='$dF/dt$, 1–8 Å'); ax[1].axhline(0, color=GRISC, lw=.6); k = 3; m = (tr > 6) & (tr < 8.4); b2 = ax[1].twinx(); b2.plot(tr[m], R[m, k], color=ORO, lw=.8, label=f'RHESSI {E[k]:.0f}–{E[k+1]:.0f} keV'); b2.set_ylabel('Cuentas s$^{-1}$ det.$^{-1}$', color=ORO); h1, l1 = ax[1].get_legend_handles_labels(); h2, l2 = b2.get_legend_handles_labels(); ax[1].legend(h1+h2, l1+l2, loc='upper right', fontsize=7.5)
   
    ax[1].set(ylabel='$dF/dt$\n(10$^{-8}$ W m$^{-2}$ s$^{-1}$)', xlabel='Hora UT, 7 de junio de 2011', xlim=(6, 8.4)); letra(ax[0], 'a'); letra(ax[1], 'b', y=.93)
    i = np.argmax(np.where(ok, l, 0)); print('pico', t[i], l[i], E); guarda(fig, 'goes_rhessi')
@figura
def callisto():
    with fits.open(DATOS+'/BIR_20110607_062400_10.fit') as hh: d = np.array(hh[0].data, float); H = hh[0].header; ax_ = hh[1].data; print(repr(ax_.dtype.names), H.get('DATE-OBS'), H.get('TIME-OBS'), H.get('CDELT1'))
    fq = np.ravel(ax_['FREQUENCY']); tm = np.ravel(ax_['TIME'])/60+24
    d = d-np.median(d[:, :400], axis=1, keepdims=True); d = np.clip(d, 0, np.percentile(d, 99.7))
    fig, ax = plt.subplots(figsize=(W, 2.9)); o = np.argsort(fq); im = ax.pcolormesh(tm[::4], fq[o], d[o][:, ::4], cmap=SEC.reversed() if 0 else 'inferno', rasterized=True, shading='nearest')
    ax.set(xlabel='Minutos después de las 06:00 UT, 7 de junio de 2011', ylabel='Frecuencia (MHz)'); ax.invert_yaxis(); cb = fig.colorbar(im, pad=.015); cb.set_label('Intensidad sobre el fondo (unidades relativas)', fontsize=8); guarda(fig, 'callisto')
@figura
def psp_campo():
    import cdflib, glob
    f = cdflib.CDF(glob.glob(DATOS+'/psp_fld*')[0]); B = f.varget('psp_fld_l2_mag_RTN_1min'); t = cdflib.cdfepoch.to_datetime(f.varget('epoch_mag_RTN_1min')); m = (t-t[0])/np.timedelta64(1, 'm'); print(t[0], t[-1], np.abs(B).max())
    fig, axs = plt.subplots(1, 3, figsize=(W, 2.5), sharey=True, gridspec_kw=dict(wspace=.06)); cortes = [0]+list(np.where(np.diff(m) > 5)[0]+1)+[len(m)]
    for ax, i0, i1 in zip(axs, cortes[:-1], cortes[1:]):
        x = m[i0:i1]-m[i0]; b = B[i0:i1]
        for i, (k, q) in enumerate(zip('RTN', [OXIDO, AZUL, VERDE])): ax.plot(x, b[:, i], color=q, lw=1.1, label=f'$B_{k}$')
        ax.plot(x, np.linalg.norm(b, axis=1), color=TINTA, lw=1.4, label=r'$|\mathbf{B}|$'); ax.axhline(0, color=GRISC, lw=.6); ax.set(xlim=(0, x[-1]), ylim=(-13, 14)); ax.set_xticks([0, 10, 20, 30]); ax.set_xlabel(f'Minutos desde las {str(t[i0])[11:16]} UT')
    axs[0].set_ylabel('Campo magnético (nT)'); axs[1].legend(ncols=4, loc='lower center', bbox_to_anchor=(.5, 1)); guarda(fig, 'psp_campo')
@figura
def espectro_solar():
    d = np.genfromtxt(DATOS+'/astm.csv', delimiter=',', skip_header=2); l, F = d[:, 0], d[:, 1]; L = l*1e-9; B = 2*h*c**2/L**5/np.expm1(h*c/L/kB/5772); BB = np.pi*B*(Rs/UA)**2*1e-9
    fig, ax = plt.subplots(figsize=(W*.86, 3.1)); ax.fill_between(l, d[:, 3], color=GRISC, lw=0, alpha=.7, label='A nivel del mar (masa de aire 1.5)'); ax.plot(l, F, color=ORO, lw=.9, label='Fuera de la atmósfera'); ax.plot(l, BB, color=TINTA, lw=1.2, ls='--', label='Cuerpo negro, 5772 K')
    ax.set(xlim=(280, 2500), ylim=(0, 2.3), xlabel='Longitud de onda (nm)', ylabel=r'Irradiancia espectral (W m$^{-2}$ nm$^{-1}$)')
    for x, y, t in [(940, .42, r'H$_2$O'), (1130, .25, r'H$_2$O'), (1400, .1, r'H$_2$O'), (1870, .06, r'H$_2$O'), (762, .5, r'O$_2$')]: ax.annotate(t, (x, y*.4), (x, y+.55), fontsize=7.5, ha='center', color=GRIS, arrowprops=dict(arrowstyle='-', color=GRIS, lw=.5))
    ax.legend(loc='upper right'); print('integral', np.trapezoid(F, l)); guarda(fig, 'espectro_solar')
CIC = [(1755.13, 14.0, 1761.46, 144.1), (1766.46, 18.6, 1769.71, 193.0), (1775.46, 12.0, 1778.38, 264.2), (1784.71, 15.9, 1788.13, 235.3), (1798.29, 5.3, 1805.13, 82.0), (1810.54, 0.0, 1816.38, 81.2), (1823.38, .1, 1829.88, 119.2), (1833.88, 12.2, 1837.21, 244.9), (1843.54, 17.6, 1848.13, 219.9), (1855.96, 6.0, 1860.13, 186.2), (1867.21, 9.9, 1870.63, 234.0), (1878.96, 3.7, 1883.96, 124.4), (1890.21, 8.3, 1894.04, 146.5), (1902.04, 4.5, 1906.13, 107.1), (1913.54, 2.5, 1917.63, 175.7), (1923.63, 9.3, 1928.29, 130.2), (1933.71, 5.8, 1937.29, 198.6), (1944.13, 12.9, 1947.38, 218.7), (1954.29, 5.1, 1958.21, 285.0), (1964.79, 14.3, 1968.88, 156.6), (1976.21, 17.8, 1979.96, 232.9), (1986.71, 13.5, 1989.88, 212.5), (1996.63, 11.2, 2001.88, 180.3), (2008.96, 2.2, 2014.29, 116.4), (2019.96, 1.8, 2024.79, 160.9)]
@figura
def ciclos():
    C = np.array(CIC); fig = plt.figure(figsize=(W, 4.3)); g = fig.add_gridspec(2, 2, height_ratios=[1.1, 1], hspace=.42, wspace=.3); a = fig.add_subplot(g[0, :]); b = fig.add_subplot(g[1, 0]); q = fig.add_subplot(g[1, 1])
    for i, (t0, m0, t1, M) in enumerate(C):
        a.fill([t0, t1, C[i+1, 0] if i < 24 else t1], [m0, M, C[i+1, 1] if i < 24 else 1.8], color=ORO if i % 2 else '#ffe064', lw=0, alpha=.9); a.text(t1, M+8, i+1, ha='center', fontsize=7)
    a.axvspan(1790, 1830, color=AZUL, alpha=.08, lw=0); a.text(1810, 292, 'Mínimo de Dalton', ha='center', fontsize=7.5, color=AZUL); a.set(xlim=(1750, 2028), ylim=(0, 318), xlabel='Año', ylabel='Número de manchas suavizado (V2)'); letra(a, 'a')
    rise = C[:, 2]-C[:, 0]; amp = C[:, 3]; b.plot(rise, amp, 'o', color=OXIDO, ms=4); p = np.polyfit(rise, amp, 1); x = np.linspace(2.7, 7, 9); b.plot(x, np.polyval(p, x), color=TINTA, lw=1); r = np.corrcoef(rise, amp)[0, 1]; b.set(xlabel='Tiempo de ascenso (años)', ylabel='Amplitud', ylim=(60, 310)); b.text(.94, .86, f'$r={r:.2f}$', transform=b.transAxes, ha='right'); letra(b, 'b')
    L = np.diff(C[:, 0]); q.hist(L, bins=np.arange(8.5, 14.1, .5), color=AZUL, ec='white'); q.axvline(L.mean(), color=TINTA, lw=1.1, ls='--'); q.text(L.mean()+.12, 6.4, f'media {L.mean():.2f} a', fontsize=8); q.set(xlabel='Duración (años)', ylabel='Número de ciclos', ylim=(0, 7)); letra(q, 'c'); print(r, p, L.mean(), L.std(ddof=1)); guarda(fig, 'ciclos')
@figura
def manchas_1700():
    d = np.genfromtxt(DATOS+'/ssn.csv', delimiter=',', skip_header=1); t, R = d.T; from numpy.fft import rfft, rfftfreq
    fig, ax = plt.subplots(1, 2, figsize=(W, 2.5), gridspec_kw=dict(width_ratios=[2.2, 1], wspace=.28)); ax[0].fill_between(t, R, color=ORO, lw=0, alpha=.85); ax[0].plot(t, R, color=OXIDO, lw=.6); ax[0].set(xlim=(1700, 2008), ylim=(0, 205), xlabel='Año', ylabel='Número anual de manchas (V1)'); letra(ax[0], 'a')
    y = (R-R.mean())*np.hanning(len(R)); P = np.abs(rfft(y, 4096))**2; f = rfftfreq(4096, 1); m = (f > 1/60) & (f < .25); ax[1].plot(1/f[m], P[m]/P[m].max(), color=AZUL); ax[1].set(xlabel='Período (años)', ylabel='Potencia espectral normalizada', xlim=(4, 30), ylim=(0, 1.08)); print('pico', 1/f[m][np.argmax(P[m])]); letra(ax[1], 'b', x=.80); guarda(fig, 'manchas_1700')
@figura
def sol_quieto():
    d, H = lee('HMI20110607_063211_los_lowres.fits'); d = rot(d, H); s = H['CDELT1']; n = d.shape[0]; from scipy.ndimage import gaussian_filter
    Y, X = np.mgrid[:n, :n]; r = np.hypot(X-n/2, Y-n/2)*s; A = gaussian_filter(np.abs(np.nan_to_num(d)), 28); A[r > 420] = 1e9; iy, ix = np.unravel_index(np.argmin(A), A.shape); L = int(125/s); z = d[iy-L:iy+L, ix-L:ix+L]
    fig, ax = plt.subplots(1, 2, figsize=(W, 2.95), gridspec_kw=dict(width_ratios=[1, 1.05], wspace=.33)); q = L*s*.725; im = ax[0].imshow(z, cmap=DIV, vmin=-60, vmax=60, origin='lower', extent=(-q, q, -q, q), interpolation='bicubic'); ax[0].set(xlabel='x (Mm)', ylabel='y (Mm)'); cb = fig.colorbar(im, ax=ax[0], fraction=.046, pad=.03); cb.ax.set_title('G', fontsize=8); letra(ax[0], 'a')
    b = np.linspace(-300, 300, 121); disk = d[(r < 600)]; hq, _ = np.histogram(z, b, density=True); hd, _ = np.histogram(disk, b, density=True); x = .5*(b[1:]+b[:-1]); sg = 1.4826*np.median(np.abs(z-np.median(z)))
    ax[1].semilogy(x, np.where(hq > 0, hq, np.nan), color=AZUL, label='Sol en calma (panel a)'); ax[1].semilogy(x, hd, color=OXIDO, label=r'Disco, $r<600$ arcsec'); ax[1].semilogy(x, np.exp(-x**2/2/sg**2)/sg/np.sqrt(2*np.pi), color=GRIS, ls='--', lw=1, label=fr'Gaussiana, $\sigma={sg:.0f}$ G'); ax[1].set(ylim=(1e-6, .3), xlabel=r'$B_{\rm LOS}$ (G)', ylabel='Densidad de probabilidad'); ax[1].legend(fontsize=7, loc='lower center', bbox_to_anchor=(.5, 1)); letra(ax[1], 'b'); print('sig', sg, 'centro', (ix-n/2)*s, (iy-n/2)*s, np.abs(z).mean()); guarda(fig, 'sol_quieto')
if __name__ == '__main__': main()
