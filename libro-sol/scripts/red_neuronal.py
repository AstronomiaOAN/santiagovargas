"""Banda del Capítulo 18: magnetograma real de SDO/HMI con regiones activas detectadas por umbral y una red de capas conectadas."""
import os, numpy as np, cairocffi as cairo
from PIL import Image
from scipy.ndimage import gaussian_filter, label, find_objects
I = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'images', 'fotos'); W, H = 2125, 830; rng = np.random.default_rng(5)
M = np.asarray(Image.open(I+'/hmi_2024_mag.png').convert('L')).astype(float); cx, cy, r = 547.8, 547.5, 502.
yy, xx = np.mgrid[:1096, :1096]; dentro = np.hypot(xx-cx, yy-cy) < .93*r; A = gaussian_filter(np.where(dentro, abs(M-128), 0), 9); L, n = label(A > 30); caj = [o for i, o in enumerate(find_objects(L), 1) if (L == i).sum() > 900]
R = 335.; X0, Y0 = 1762., 415.; S = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(S); g = cairo.LinearGradient(0, 0, W, 0); g.add_color_stop_rgb(0, .02, .05, .10); g.add_color_stop_rgb(1, .055, .11, .18); c.set_source(g); c.paint()
P = [(X0+((o[1].start+o[1].stop)/2-cx)/r*R, Y0+((o[0].start+o[0].stop)/2-cy)/r*R) for o in caj]
capas = [[(x, H*(i+.5)/m) for i in range(m)] for x, m in ((1392, 10), (1235, 7), (1080, 4))]
def une(a, b, col, k):
    for p in a:
        for q in b: w = rng.random()**3; c.set_source_rgba(*col, .10+k*w); c.set_line_width(.8+2.2*w); c.move_to(*p); c.curve_to((p[0]+q[0])/2, p[1], (p[0]+q[0])/2, q[1], *q); c.stroke()
une(P, capas[0], (1, .75, .3), .45); [une(capas[i], capas[i+1], (.45, .75, 1), .6) for i in range(2)]
for k in capas:
    for x, y in k: v = rng.random(); G = cairo.RadialGradient(x, y, 0, x, y, 30); G.add_color_stop_rgba(0, .5, .8, 1, .55*v); G.add_color_stop_rgba(1, .5, .8, 1, 0); c.set_source(G); c.arc(x, y, 30, 0, 7); c.fill(); c.arc(x, y, 11, 0, 7); c.set_source_rgb(.2+.8*v, .5+.45*v, 1); c.fill()
v = np.frombuffer(bytes(S.get_data()), np.uint8).reshape(H, W, 4).astype(float).copy(); X = np.arange(W); fa = np.clip((X-960)/440, 0, 1)**1.5*.88+.12; fondo = v[:, :1]*0+np.array([22, 15, 8, 0.]); v = np.where(X[None, :, None] < 1400, fondo+(v-fondo)*fa[None, :, None], v); S = cairo.ImageSurface.create_for_data(bytearray(np.clip(v, 0, 255).astype(np.uint8).tobytes()), cairo.FORMAT_RGB24, W, H); c = cairo.Context(S)
al = np.clip((r-np.hypot(xx-cx, yy-cy)), 0, 1); b = np.zeros((1096, 1096, 4), np.uint8); b[..., :3] = (M*al)[..., None]; b[..., 3] = al*255; D = cairo.ImageSurface.create_for_data(bytearray(b.tobytes()), cairo.FORMAT_ARGB32, 1096, 1096)
c.save(); c.translate(X0-cx*R/r, Y0-cy*R/r); c.scale(R/r, R/r); c.set_source_surface(D, 0, 0); c.paint_with_alpha(.93); c.restore()
for o in caj:
    x, y = X0+(o[1].start-cx)/r*R, Y0+(o[0].start-cy)/r*R; c.set_source_rgb(1, .75, .2); c.set_line_width(4); c.rectangle(x, y, (o[1].stop-o[1].start)*R/r, (o[0].stop-o[0].start)*R/r); c.stroke()
Image.fromarray(np.frombuffer(bytes(S.get_data()), np.uint8).reshape(H, W, 4)[..., 2::-1].copy()).save(I+'/red_neuronal.jpg', quality=93); print(len(caj), 'regiones')
