"""Pronóstico WSA-ENLIL del SWPC (NOAA, dominio público) con los rótulos en español. Solo se sustituyen textos."""
import os
from PIL import Image, ImageDraw, ImageFont
P = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'images', 'publicadas'); K = 3
im = Image.open(os.path.join(P, 'originales', 'swpc_enlil.jpg')).convert('RGB'); im = im.resize((im.width*K, im.height*K), Image.LANCZOS); d = ImageDraw.Draw(im)
f = lambda n, b='': ImageFont.truetype(f'/usr/share/fonts/truetype/liberation/LiberationSans-{b or "Regular"}.ttf', int(n*K))
def borra(*r): d.rectangle([v*K for v in r], fill=(0, 0, 0))
def t(x, y, s, n=14.5, c=(235, 235, 235), a='mm', b=''): d.text((x*K, y*K), s, font=f(n, b), fill=c, anchor=a)
def giro(x, y, s, n=13):
    w = Image.new('RGB', (int(f(n).getlength(s))+8, int(n*K*1.5))); ImageDraw.Draw(w).text((4, w.height/2), s, font=f(n), fill=(235, 235, 235), anchor='lm'); w = w.rotate(90, expand=True); im.paste(w, (int(x*K-w.width/2), int(y*K-w.height/2)))
borra(280, 18, 680, 54); t(480, 36, '28 de diciembre de 2026, 19:00 UT', 23, (255, 235, 60))
borra(640, 66, 840, 86); t(740, 77, 'Densidad del plasma (partículas por cm³)'); borra(655, 332, 820, 350); t(740, 341, 'Velocidad radial (km/s)')
import numpy as np                       # el rótulo se borra sin tocar la curva verde
for y, yt in ((94, 104), (357, 414)):
    a = np.asarray(im).copy(); q = a[y*K:(y+18)*K, 540*K:596*K]; v = q.astype(int); q[(v[..., 1]-v[..., 0] < 25) | (v[..., 1]-v[..., 2] < 25)] = 0; im.paste(Image.fromarray(a)); t(543, yt, 'TIERRA', 14, a='lm')
borra(8, 100, 28, 270); giro(18, 185, 'Densidad, r²N (por cm³)'); borra(8, 385, 28, 535); giro(18, 460, 'Velocidad (km/s)'); borra(38, 320, 54, 330)
borra(0, 581, 960, 600); t(4, 590, 'Modelo WSA-ENLIL, SWPC/NOAA', 13, a='lm'); t(956, 590, 'Simulación iniciada el 23 de diciembre de 2026 a las 19:00 UT', 13, a='rm')
im.save(os.path.join(P, 'swpc_enlil.jpg'), quality=93)
