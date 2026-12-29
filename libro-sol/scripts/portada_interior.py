"""Portada interior (página 5): la composición de la cubierta en negro sobre blanco, con el borde de la Tierra y el Sol dibujados en línea. El nombre del autor lo compone LaTeX."""
import os, numpy as np, cairocffi as cairo, cv2
from PIL import Image
AQUI = os.path.dirname(os.path.abspath(__file__)); IMG = os.path.join(AQUI, '..', 'images'); PW, PH = 612., 792.
P = Image.open(os.path.join(IMG, 'portada_original.jpg')).convert('RGB'); e = PW/P.width; Y0 = (P.height-PH/e)/2; u = 1500/P.width
X = lambda x: x/u*e                             # las medidas se tomaron sobre dos recortes reducidos a 1500 px de ancho
Y1 = lambda y: (250+y/u-Y0)*e
Y2 = lambda y: (4300+(y-514)/u-Y0)*e
def sup(rgb, a):
    a = np.clip(a, 0, 255).astype(np.uint16); rgb = rgb.astype(np.uint16); m = np.dstack([rgb[..., 2]*a//255, rgb[..., 1]*a//255, rgb[..., 0]*a//255, a]).astype(np.uint8)
    return cairo.ImageSurface.create_for_data(bytearray(m.tobytes()), cairo.FORMAT_ARGB32, a.shape[1], a.shape[0])
def pega(c, s, x, y, w): k = w/s.get_width(); c.save(); c.translate(x, y); c.scale(k, k); c.set_source_surface(s); c.get_source().set_filter(cairo.FILTER_BEST); c.paint(); c.restore()
def horizonte(c, xs=1035, R=17):
    """Borde de la Tierra, un trazo fino que se adelgaza hacia los extremos, y el Sol que asoma sobre él con sus rayos. Todo en negro."""
    xx = np.linspace(80, 1400, 700); u_ = (xx-740)/660; yy = 402+34*np.abs(u_)**1.9; g = 1.25*np.clip(1-np.abs(u_)**3, 0, 1)**.9; pt = lambda x, y: (X(x), Y1(y)); c.set_source_rgb(0, 0, 0)
    ys = float(np.interp(xs, xx, yy)); th = np.arctan(np.gradient(yy, xx)[np.argmin(abs(xx-xs))])                      # el Sol se apoya en la tangente del horizonte
    c.save(); c.move_to(*pt(xx[0], yy[0]-400)); c.line_to(*pt(xx[-1], yy[-1]-400)); [c.line_to(*pt(a, b)) for a, b in zip(xx[::-1], yy[::-1])]; c.close_path(); c.clip()
    cx, cy = pt(xs, ys+2); c.arc(cx, cy, R*.62, 0, 2*np.pi); c.fill(); n = 25
    for m, a in enumerate(np.linspace(np.pi+.05, 2*np.pi-.05, n)):
        a += th; largo = (R*4.3, R*1.75, R*2.7, R*1.75)[m % 4]; r0 = R*.95; b = .021 if m % 4 == 0 else .017
        c.move_to(cx+r0*np.cos(a-b*1.6), cy+r0*np.sin(a-b*1.6)); c.line_to(cx+largo*np.cos(a), cy+largo*np.sin(a)); c.line_to(cx+r0*np.cos(a+b*1.6), cy+r0*np.sin(a+b*1.6)); c.close_path(); c.fill()
    c.restore(); P1 = [pt(a, b) for a, b in zip(xx, yy)]; c.move_to(*P1[0]); [c.line_to(x, y-w/2) for (x, y), w in zip(P1, g)]; [c.line_to(x, y+w/2) for (x, y), w in zip(P1[::-1], g[::-1])]; c.close_path(); c.fill()
def texto(c, t, x, y, alto, x2, neg=False, it=False, esp=0.):          # alto de mayúscula en puntos; el ancho se ajusta al de la cubierta
    c.select_font_face('Open Sans', cairo.FONT_SLANT_ITALIC if it else cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD if neg else cairo.FONT_WEIGHT_NORMAL); c.set_font_size(alto/.714); c.set_source_rgb(0, 0, 0)
    if esp:                                      # versalitas espaciadas
        w = [c.text_extents(q)[4] for q in t]; g = (x2-x-sum(w))/(len(t)-1); xx = x
        for q, v in zip(t, w): c.move_to(xx, y); c.show_text(q); xx += v+g
        return
    b = c.text_extents(t); k = (x2-x)/b[2]; c.save(); c.translate(x, y); c.scale(k, 1); c.move_to(-b[0], 0); c.show_text(t); c.restore(); print(t, 'escala horizontal', round(k, 3))
S = cairo.PDFSurface(IMG+'/portada_interior.pdf', PW, PH); c = cairo.Context(S); horizonte(c)
texto(c, 'El libro', X(188), Y1(202), 96/u*e, X(605)); texto(c, 'del', X(180), Y1(362), 119*.714/.766/u*e, X(398)); texto(c, 'Sol', X(463), Y1(377), 164*.714/.766/u*e, X(760), neg=True)
texto(c, 'FUNDAMENTOS DE ASTROFÍSICA SOLAR', X(178), Y1(490), 34/u*e, X(1332), esp=1); c.show_page(); S.finish()
