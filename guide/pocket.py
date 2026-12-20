from acoustic import *
for h in [1,.5]:
 P=np.array(json.load(open('void.json')))
 x=np.arange(h/2,190,h);y=np.arange(h/2,166,h)
 air=np.zeros((len(y),len(x)),bool)
 for i,t in enumerate(y):
  a=P;b=np.roll(P,1,axis=0);m=(a[:,1]>t)!=(b[:,1]>t)
  z=a[m,0]+(t-a[m,1])*(b[m,0]-a[m,0])/(b[m,1]-a[m,1])
  for lo,hi in np.sort(z).reshape(-1,2):air[i]|=(x>=lo)&(x<hi)
 ids=np.full(air.shape,-1);n=air.sum();ids[air]=np.arange(n)
 a=np.r_[ids[1:].ravel(),ids[:,1:].ravel()];b=np.r_[ids[:-1].ravel(),ids[:,:-1].ravel()]
 m=(a>=0)&(b>=0);a,b=a[m],b[m]
 I=np.r_[a,b];J=np.r_[b,a];deg=np.bincount(I,minlength=n)

 L=coo_matrix((-np.ones(len(I)),(I,J)),shape=(n,n)).tocsc()
 L.setdiag(deg)
 w,v=eigsh(L,k=6,sigma=-0.00001,which='LM',v0=np.ones(n))
 f=np.sqrt(abs(w))*343000/(2*np.pi*h)
 print(h,n,np.round(f,2),flush=True)

