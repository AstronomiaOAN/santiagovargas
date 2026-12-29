"""Ventana principal de JHelioviewer con sus partes rotuladas en español."""
from estilo import *
from PIL import Image
I = Image.open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'images', 'fotos', 'jhv_interfaz.jpg')); W, H = I.size
def interfaz():
    izq, inf = 640, 250; an = 6.5; fig = plt.figure(figsize=(an, an*(H+inf)/(W+izq))); ax = fig.add_axes([0, 0, 1, 1]); ax.set(xlim=(-izq, W), ylim=(H+inf, 0)); ax.axis('off'); ax.imshow(I, extent=(0, W, H, 0), aspect='auto', interpolation='lanczos')
    for y0, y1, s in ((52, 124, 'Barra de\nherramientas'), (160, 245, 'Control de\nla película'), (265, 350, 'Intervalo\nde tiempo'), (360, 692, 'Capas de\nimagen'), (712, 1100, 'Opciones de la\ncapa elegida'), (1130, 1500, 'Capas de series\ntemporales'), (1520, 1665, 'Catálogo\nde eventos')):
        ax.plot([-16, -34, -34, -16], [y0, y0, y1, y1], color='k', lw=.9); ax.text(-56, (y0+y1)/2, s, ha='right', va='center', fontsize=7.2, linespacing=.95)
    kw = dict(fontsize=8.5, color='k', ha='center', va='center', fontweight='bold', bbox=dict(boxstyle='circle,pad=.25', fc='white', ec='k', lw=.7))
    for x, y, s in ((1010, 560, '1'), (2170, 900, '2'), (760, 1500, '3'), (1190, 1694, '4')): ax.text(x, y, s, **kw)
    for x, s in ((40, '1  Lienzo de imágenes'), (850, '2  Ficha de un evento'), (1650, '3  Lienzo de series temporales')): ax.text(x, H+75, s, fontsize=8, va='center')
    ax.text(40, H+175, '4  Estado de la vista y posición del cursor', fontsize=8, va='center'); guarda(fig, 'jhv_interfaz')
if __name__ == '__main__': interfaz()
