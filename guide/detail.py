import json
from diagram import *
q=json.load(open('void.json'))
poly(q,'#faf9f5')
txt(147,39,'Полость',8,ink,True,'mm')
txt(150,50,'0,61 л',8,ink,False,'mm')
a=curve([(174,166),(174,109,77,16,34,16)])
def dist(p,u,v):
 x,y=p[0]-u[0],p[1]-u[1];dx,dy=v[0]-u[0],v[1]-u[1]
 t=max(0,min(1,(x*dx+y*dy)/(dx*dx+dy*dy)))
 return math.hypot(x-t*dx,y-t*dy)
print(min(dist(p,u,v) for p in q for u,v in zip(a,a[1:])))
im.resize((1710,1785),Image.Resampling.LANCZOS).save('FC2130-slim.png')
im.crop((50,225,1290,1290)).resize((620,533),Image.Resampling.LANCZOS).save('guide-detail.png')
