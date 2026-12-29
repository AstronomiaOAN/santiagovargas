"""Bandas fotográficas que abren los capítulos: recorte panorámico de una imagen real, oscurecido para que el título se lea."""
import os, numpy as np
from PIL import Image
I = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'images'); os.makedirs(I+'/bandas', exist_ok=True); W, H = 2125, 830
# capítulo: archivo, recorte horizontal (inicio, ancho) y centro vertical, en fracciones; claridad
C = {'1': ('fotos/aia304_2019.jpg', 0, 1, .5, 1.0), '2': ('fotos/scheiner_manchas.jpg', 0, 1, .5, 1.0), '3': ('fotos/aurora.jpg', 0, 1, .42, 1.1), '4': ('fotos/red_difraccion.jpg', .1, .9, .33, 1.0),
     '5': ('fotos/psp_ilustracion.jpg', 0, 1, .5, 1.3), '6': ('fotos/dkist_telescopio.jpg', 0, .93, .34, 1.05), '7': ('fotos/hmi_2019.jpg', .1, .9, .28, .9), '8': ('fotos/hmi_doppler.jpg', 0, 1, .5, .95),
     '9': ('fotos/espectro_kpno.jpg', 0, 1, .42, 1.0), '10': ('fotos/zeeman_espectro.jpg', 0, 1, None, 1.0), '11': ('fotos/mancha_hinode.jpg', 0, 1, .36, .85), '12': ('fotos/dkist_gran_banda.jpg', .12, .87, .5, .92), '13': ('fotos/eclipse2026.jpg', 0, 1, .5, 1.1),
     '14': ('fotos/sdo2012.jpg', 0, 1, .66, 1.0), '15': ('fotos/cme2024.jpg', 0, 1, .42, 1.1), '16': ('fotos/magnetosfera_calculada.jpg', 0, 1, .5, 1.0), '17': ('fotos/swpc.jpg', 0, 1, .62, .95),
     '18': ('fotos/red_neuronal.jpg', 0, 1, .5, 1.1), '19': ('fotos/dkist_mancha.jpg', 0, 1, .42, .95), 'A': ('fotos/hmi_2024.jpg', .05, .9, .58, .7)}
yy, xx = np.mgrid[:H, :W]; som = 1-.72*np.exp(-((xx/W-.30)/.58)**4)*np.clip((yy/H+.45)/1.0, 0, 1)
S = {'10': .5, '16': .3, '18': .3, '5': .6, '2': .80}        # intensidad de la sombra, .72 por defecto
for n, (f, x0, w, yc, k) in C.items():
    im = Image.open(os.path.join(I, f)).convert('RGB'); a, b = im.size; ww = w*a; hh = ww*H/W if yc else b; yc = yc or .5;  # sin centro: espectro completo, ejes independientes
    y0 = min(max(yc*b-hh/2, 0), b-hh); im = im.crop((int(x0*a), int(y0), int(x0*a+ww), int(y0+hh))).resize((W, H), Image.LANCZOS)
    Image.fromarray(np.clip(np.asarray(im)*((1-(1-som)*S.get(n, .72)/.72)*k)[..., None], 0, 255).astype(np.uint8)).save(f'{I}/bandas/cap{n}.jpg', quality=88, dpi=(250, 250))
