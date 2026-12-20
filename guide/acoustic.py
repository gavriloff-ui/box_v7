import sys,json,math,os
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent.parent/'.aclibs'))
os.environ['OPENBLAS_NUM_THREADS']='1'
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import eigsh
from PIL import Image,ImageDraw,ImageFont
q=next(v for v in json.load(open('samples.json')) if v['D']==320 and v['H']==480)
A,B=[np.array(q[k])*[1,-1]+[0,480] for k in ('profile','insert')]
route=np.array(q['pts'])
def length(p):return np.linalg.norm(np.diff(p,axis=0),axis=1).sum()
print('guide mm',length(route)-27,length(route[(route[:,1]>=174)&(route[:,0]>=0)]) ,flush=True)
def calc(h,extra,plot=False):
 x=np.arange(-extra+h/2,320,h);y=np.arange(h/2,480,h)
 air=np.zeros((len(y),len(x)),bool)
 for i,t in enumerate(y):
  for P in [A,B]:
   a=P;b=np.roll(P,1,axis=0);m=(a[:,1]>t)!=(b[:,1]>t)
   z=a[m,0]+(t-a[m,1])*(b[m,0]-a[m,0])/(b[m,1]-a[m,1])
   for lo,hi in np.sort(z).reshape(-1,2):air[i]|=(x>=lo)&(x<hi)
  air[i]=~air[i]&((x>=16) if t<192 else ((x>=0) if t>=464 else True))
 if extra==0:
  print('grid mm, litres, chamber to y=166',h,air.sum()*h*h*.00016,air[y<166].sum()*h*h*.00016,flush=True)
 ids=np.full(air.shape,-1);n=air.sum();ids[air]=np.arange(n)
 a=np.r_[ids[1:].ravel(),ids[:,1:].ravel()];b=np.r_[ids[:-1].ravel(),ids[:,:-1].ravel()]
 m=(a>=0)&(b>=0);a,b=a[m],b[m]
 I=np.r_[a,b];J=np.r_[b,a];deg=np.bincount(I,minlength=n)
 deg[ids[:,0][air[:,0]]]+=2
 L=coo_matrix((-np.ones(len(I)),(I,J)),shape=(n,n)).tocsc()
 L.setdiag(deg)
 w,v=eigsh(L,k=6,sigma=0,which='LM',v0=np.ones(n))
 f=np.sqrt(w)*343000/(2*np.pi*h)
 print(h,extra,np.round(f,2),flush=True)
 if plot:
  for i in range(3):
   field=np.zeros(ids.shape);field[air]=v[:,i]/abs(v[:,i]).max()
   if field[y<166].sum()<0:field*=-1
   rgb=np.full((*ids.shape,3),[248.,247.,239.])
   for sign,color in [(1,[9,111,125]),(-1,[210,96,44])]:
    rgb+=np.maximum(0,field*sign)[:,:,None]*(np.array(color)-[248,247,239])
   rgb[~air]=[48,60,67]
   Image.fromarray(rgb[:,int(extra/h):].astype('uint8')).save('mode%d.png'%i)
 return f
if __name__=='__main__':
 for h,e in [(4,0),(2,0),(2,72),(2,96),(1,72)]:
  calc(h,e,h==1)
