"""Ejercicio C.2: rotación a partir de trazadores. Se parte de un magnetograma real de HMI,
se rota 24 h con una ley conocida y se intenta recuperarla por correlación cruzada."""
from pathlib import Path
import warnings; warnings.filterwarnings("ignore")
import numpy as np
from astropy.io import fits
from scipy.ndimage import map_coordinates
f = Path(__file__).resolve().parent.parent/"datos"/"HMI20110607_063211_los_lowres.fits"
with fits.open(f) as h:
    k = 0 if h[0].data is not None else 1
    d = np.nan_to_num(np.asarray(h[k].data, float)); c = h[k].header
cx, cy = c["CRPIX1"]-1, c["CRPIX2"]-1; R = c.get("RSUN_OBS", 945.4)/abs(c["CDELT1"])
sg = np.cos(np.radians(c.get("CROTA2", 0)))    # el mapa original está girado 180 grados
lat, lon = np.radians(np.arange(-55, 55.1, .15)), np.radians(np.arange(-45, 45.1, .15))
LO, LA = np.meshgrid(lon, lat)                 # B0 ~ 0 en junio
def proyecta(LO): return map_coordinates(d, [cy+sg*R*np.sin(LA), cx+sg*R*np.cos(LA)*np.sin(LO)], order=1)
ley = lambda la: 14.713-2.396*np.sin(la)**2-1.787*np.sin(la)**4    # sidérea, grados/día
sin = 0.9856                                   # movimiento orbital de la Tierra
rng = np.random.default_rng(2)
m1 = proyecta(LO)+rng.normal(0, 8, LO.shape)
m2 = proyecta(LO-np.radians(ley(LA)-sin))+rng.normal(0, 8, LO.shape)
x, y = [], []
for l0 in range(-50, 51, 10):
    i = abs(np.degrees(lat)-l0) < 4; a, b = m1[i], m2[i]
    a, b = np.clip(a, -200, 200), np.clip(b, -200, 200); s = np.arange(60, 121)
    q = np.array([np.corrcoef(a[:, 130:-130].ravel(), b[:, 130+j:b.shape[1]-130+j].ravel())[0, 1] for j in s])
    j = np.clip(np.argmax(q), 1, len(s)-2); de = .5*(q[j-1]-q[j+1])/(q[j-1]-2*q[j]+q[j+1])
    w = (s[j]+de)*.15+sin; x.append(np.sin(np.radians(l0))**2); y.append(w)
    print(f"lat {l0:+3d}  medida {w:6.2f}  impuesta {ley(np.radians(l0)):6.2f}  grados/día  (r = {q.max():.2f})")
X = np.vander(x, 3, increasing=True); ABC, *_ = np.linalg.lstsq(X, np.array(y), rcond=None)
res = np.array(y)-X@ABC; cov = np.linalg.inv(X.T@X)*(res@res)/(len(y)-3)
print("A, B, C =", np.round(ABC, 2), "+/-", np.round(np.sqrt(np.diag(cov)), 2), " (impuestos: 14.71, -2.40, -1.79)")
