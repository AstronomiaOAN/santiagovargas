"""Estilo gráfico común a todas las figuras de «El libro del Sol»."""
import os, sys, numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.patches import (FancyArrowPatch, Circle, Rectangle, Polygon, Wedge, Ellipse,
                                Arc, FancyBboxPatch, PathPatch)
from matplotlib.path import Path
from matplotlib.colors import LinearSegmentedColormap, LogNorm, Normalize, PowerNorm
D = '/usr/share/texmf/fonts/opentype/public/tex-gyre/'
for f in ('regular', 'italic', 'bold', 'bolditalic'):
    p = D + f'texgyrepagella-{f}.otf'
    if os.path.exists(p): fm.fontManager.addfont(p)
AQUI = os.path.dirname(os.path.abspath(__file__))
DATOS = os.environ.get('LIBRO_DATOS', os.path.join(AQUI, '..', 'datos'))
SALIDA = os.path.join(AQUI, '..', 'figures')
# paleta: negro, magenta, rojo, azul, verde, cian y grises (los nombres designan el papel de cada color)
TINTA, ORO, OXIDO, AZUL, VERDE = '#000000', '#c000c0', '#e00000', '#0000d0', '#008000'
GRIS, GRISC, GRISCC, VIOLETA, PAPEL = '#5a5a5a', '#b4b4b4', '#ebebeb', '#0098b8', '#ffffff'
CICLO = [TINTA, OXIDO, AZUL, VERDE, ORO, VIOLETA]
SOLCM = matplotlib.colormaps['afmhot']
DIV = matplotlib.colormaps['seismic']
SEC = matplotlib.colormaps['viridis_r']
plt.rcParams.update({
 'font.family': 'TeX Gyre Pagella', 'mathtext.fontset': 'custom', 'mathtext.rm': 'TeX Gyre Pagella',
 'mathtext.it': 'TeX Gyre Pagella:italic', 'mathtext.bf': 'TeX Gyre Pagella:bold', 'mathtext.fallback': 'stix',
 'font.size': 9, 'axes.labelsize': 9, 'axes.titlesize': 9, 'legend.fontsize': 8, 'xtick.labelsize': 8, 'ytick.labelsize': 8,
 'axes.linewidth': .7, 'axes.edgecolor': TINTA, 'axes.labelcolor': TINTA, 'text.color': TINTA, 'xtick.color': TINTA, 'ytick.color': TINTA,
 'xtick.direction': 'in', 'ytick.direction': 'in', 'xtick.major.size': 3.5, 'ytick.major.size': 3.5, 'xtick.minor.size': 2, 'ytick.minor.size': 2,
 'xtick.major.width': .6, 'ytick.major.width': .6, 'xtick.minor.width': .4, 'ytick.minor.width': .4, 'xtick.top': True, 'ytick.right': True,
 'lines.linewidth': 1.4, 'legend.frameon': False, 'axes.prop_cycle': matplotlib.cycler(color=CICLO), 'axes.titlelocation': 'left',
 'savefig.bbox': 'tight', 'savefig.pad_inches': .03, 'figure.dpi': 130, 'savefig.dpi': 300, 'pdf.fonttype': 42,
 'axes.formatter.use_mathtext': True, 'axes.unicode_minus': True})
W = 6.5
c, G, kB, h, sSB = 2.99792458e8, 6.6743e-11, 1.380649e-23, 6.62607015e-34, 5.670374e-8
mp, me, e, mu0, eps0 = 1.6726219e-27, 9.1093837e-31, 1.602176634e-19, 4e-7*np.pi, 8.8541878e-12
Ms, Rs, Ls, UA = 1.9885e30, 6.957e8, 3.828e26, 1.495978707e11
aR = 4*sSB/c
FIGS = {}
def figura(f): FIGS[f.__name__] = f; return f
def guarda(fig, nombre):
    fig.savefig(os.path.join(SALIDA, nombre + '.pdf'))
    os.makedirs('/tmp/prev', exist_ok=True); fig.savefig('/tmp/prev/' + nombre + '.png', dpi=100); plt.close(fig)
def letra(ax, s, x=.02, y=.97, **k):
    ax.text(x, y, f'({s})', transform=ax.transAxes, va='top', ha='left', fontweight='bold', fontsize=9.5, **k)
def lienzo(w=W, h=3, xlim=(0, 10), ylim=None):
    """Lienzo para esquemas, con unidades isotrópicas."""
    fig = plt.figure(figsize=(w, h)); ax = fig.add_axes([0, 0, 1, 1])
    ylim = ylim or (0, (xlim[1]-xlim[0])*h/w); ax.set(xlim=xlim, ylim=ylim); ax.axis('off'); return fig, ax
def flecha(ax, a, b, color=TINTA, lw=1.1, est='-|>', ms=9, rad=0, z=5, **k):
    p = FancyArrowPatch(a, b, arrowstyle=est, mutation_scale=ms, lw=lw, color=color, connectionstyle=f'arc3,rad={rad}', shrinkA=0, shrinkB=0, zorder=z, **k)
    ax.add_patch(p); return p
def caja(ax, x, y, w, h, t='', fc='white', ec=TINTA, lw=.8, fs=8, tc=None, tit=None, tfc=None, ha='center', z=3, ls=1.25):
    """Caja técnica de esquinas rectas; con «tit» lleva una banda de título."""
    ax.add_patch(Rectangle((x, y), w, h, fc=fc, ec=ec, lw=lw, zorder=z))
    yt = y+h/2
    if tit:
        n = tit.count('\n')+1; u = (ax.get_ylim()[1]-ax.get_ylim()[0])/ax.figure.get_figheight()/72
        b = (n*(fs+.5)*1.25+5)*u
        ax.add_patch(Rectangle((x, y+h-b), w, b, fc=tfc or TINTA, ec=ec, lw=lw, zorder=z+.1))
        ax.text(x+w/2, y+h-b/2, tit, ha='center', va='center', fontsize=fs+.3, color='white', fontweight='bold', zorder=z+.2, linespacing=1.15)
        yt = y+(h-b)/2
    if t:
        xt = x+w/2 if ha == 'center' else x+.1*(ax.get_xlim()[1]-ax.get_xlim()[0])/10
        ax.text(xt, yt, t, ha=ha, va='center', fontsize=fs, color=tc or TINTA, zorder=z+.2, linespacing=ls)
def esfera(ax, x, y, r, base='#ffc800', claro='#ffffd8', borde='#e04000', n=200, z=2, u=.75, extent_clip=None):
    """Disco solar con oscurecimiento hacia el limbo físico I = 1-u+u*mu."""
    g = np.linspace(-1, 1, 2*n); X, Y = np.meshgrid(g, g); q = X**2+Y**2; m = np.sqrt(np.clip(1-q, 0, 1)); I = 1-u+u*m
    cm = LinearSegmentedColormap.from_list('d', [borde, base, claro]); rgba = cm((I-(1-u))/u); rgba[..., 3] = np.clip((1-np.sqrt(q))*n, 0, 1)
    return ax.imshow(rgba, extent=(x-r, x+r, y-r, y+r), origin='lower', zorder=z, interpolation='bilinear', aspect=ax.get_aspect())
def main():
    q = sys.argv[1:] or list(FIGS)
    for k in q:
        try: FIGS[k](); print('ok', k)
        except Exception as ex:
            import traceback; print('ERROR', k); traceback.print_exc()
