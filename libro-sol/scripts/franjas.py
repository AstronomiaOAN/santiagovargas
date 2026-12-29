"""Disco de SDO/HMI del 8 de agosto de 2024 con paralelos heliográficos."""
import os, numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from PIL import Image
I = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'images', 'fotos'); B0 = np.radians(6.25); s = 1030/1000
im = np.asarray(Image.open(I+'/hmi_2024.jpg').convert('L')); fig = plt.figure(figsize=(5, 5)); ax = fig.add_axes([0, 0, 1, 1]); ax.imshow(im, cmap='gray', extent=[-s, s, -s, s], vmin=20, vmax=215)
for la in (-30, -15, 0, 15, 30):
    f = np.radians(la); o = np.linspace(-np.pi, np.pi, 1500); x = np.cos(f)*np.sin(o); y = np.sin(f)*np.cos(B0)-np.cos(f)*np.cos(o)*np.sin(B0); z = np.sin(f)*np.sin(B0)+np.cos(f)*np.cos(o)*np.cos(B0); v = z > 0
    x[~v] = np.nan; ax.plot(x, y, color='#e00000' if la == 0 else '#0000d0', lw=1.6 if la == 0 else 1.1, ls='-' if la == 0 else (0, (6, 3)))
    ax.text(0, np.sin(f-B0)+.025, 'ecuador' if la == 0 else f'{abs(la)}° {"N" if la > 0 else "S"}', color='#e00000' if la == 0 else '#0000d0', ha='center', va='bottom', fontsize=11, weight='bold')
ax.set_xlim(-s, s); ax.set_ylim(-s, s); ax.axis('off'); fig.savefig(I+'/hmi_franjas.png', dpi=220); 
