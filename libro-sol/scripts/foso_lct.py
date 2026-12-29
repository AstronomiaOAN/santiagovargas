"""Seguimiento por correlación local de una secuencia de magnetogramas de SDO/HMI (NOAA 12470, 18 de diciembre de 2015, 14:00 a 19 de diciembre, 01:00 UT, uno cada 30 min).
Escribe datos/foso_lct.npy, que usa la figura del foso (f_pequena.py)."""
import os
import numpy as np; from PIL import Image; from scipy.ndimage import map_coordinates, gaussian_filter, shift, label
A_=os.path.dirname(os.path.abspath(__file__)); F=os.path.join(A_,'..','images','fotos','foso','')
M=np.stack([np.asarray(Image.open(F+f'm{i:02d}.png')).astype(float) for i in range(23)])-128
cen=[]
for m in M:
    s=gaussian_filter(m,6)<-90; l,n=label(s); k=l[230,220]; Y,X=np.nonzero(l==k); cen.append((Y.mean(),X.mean(),(l==k).sum()))
cen=np.array(cen); print(cen.round(1)[::4])
R=np.stack([shift(m,(220-c[0],220-c[1]),order=1,mode='nearest') for m,c in zip(M,cen)])
np.save(os.path.join(A_,'..','datos','foso_serie.npy'),R.round().clip(-128,127).astype(np.int8))
# LCT
win=11.
def lct(a,b,yx,sg):
    Y,X=np.mgrid[-24:25,-24:25]; g=np.exp(-(X**2+Y**2)/(2*sg**2)); y,x=yx; S=6; best=np.zeros((2*S+1,2*S+1))
    A=a[y-24:y+25,x-24:x+25]; A=(A-(A*g).sum()/g.sum())
    for i in range(-S,S+1):
        for j in range(-S,S+1):
            B=b[y-24+i:y+25+i,x-24+j:x+25+j]; B=B-(B*g).sum()/g.sum(); best[i+S,j+S]=(A*B*g).sum()/np.sqrt((A*A*g).sum()*(B*B*g).sum()+1e-9)
    return best
C=np.clip(R,-90,90); gr=range(40,401,20); V=[]
for y in gr:
    for x in gr:
        r=np.hypot(y-220,x-220)
        if r<62: continue
        c=sum(lct(C[t],C[t+1],(y,x),win) for t in range(22))/22; i,j=np.unravel_index(c.argmax(),c.shape)
        if 0<i<12 and 0<j<12:
            dy=.5*(c[i+1,j]-c[i-1,j])/(2*c[i,j]-c[i+1,j]-c[i-1,j]); dx=.5*(c[i,j+1]-c[i,j-1])/(2*c[i,j]-c[i,j+1]-c[i,j-1]); V.append((y,x,i-6+dy,j-6+dx,c.max()))
V=np.array(V); K=.5*725/1800; dy,dx=V[:,0]-220,V[:,1]-220; r=np.hypot(dy,dx); vr=(V[:,2]*dy+V[:,3]*dx)/r*K; vt=(V[:,3]*dy-V[:,2]*dx)/r*K
for a,b in ((62,85),(85,105),(105,130),(130,160),(160,200),(200,260)): m=(r>=a)&(r<b); print(a*.3625,b*.3625,m.sum(),'vr',vr[m].mean().round(3),vr[m].std().round(3),'vt',vt[m].mean().round(3),'|v|',np.hypot(vr[m],vt[m]).mean().round(3),'cc',V[m,4].mean().round(2))
np.save(os.path.join(A_,'..','datos','foso_lct.npy'),V)
