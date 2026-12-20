import math,collections,struct,zipfile
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
from math import sqrt,sin,cos,pi,atan,hypot
def diff(a,b):return tuple(x-y for x,y in zip(a,b))
def cross(a,b):return tuple(a[i-2]*b[i-1]-a[i-1]*b[i-2] for i in range(3))
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def solid(poly,depth):
 # local rear view x points opposite the thickness axis
 P=[(320-depth,y,16-x) for x,y in poly]
 if sum(a[1]*b[2]-a[2]*b[1] for a,b in zip(P,P[1:]+P[:1]))<0:P.reverse()
 Q=[(320,y,z) for _,y,z in P]
 faces=[]
 for i in range(1,len(P)-1):
  faces.extend([(P[0],P[i+1],P[i]),(Q[0],Q[i],Q[i+1])])
 for j in range(len(P)):
  faces.extend([(P[j-1],P[j],Q[j]),(Q[j],Q[j-1],P[j-1])])
 counts=collections.Counter((a,b) for t in faces for a,b in zip(t,t[1:]+t[:1]))
 assert all(n==1 and counts[b,a]==1 for (a,b),n in counts.items())
 volume=sum(dot(a,cross(b,c)) for a,b,c in faces)/6
 assert volume>0
 data=bytearray(80)+struct.pack('<I',len(faces))
 for a,b,c in faces:
  n=cross(diff(b,a),diff(c,a));length=sqrt(dot(n,n))
  data+=struct.pack('<12fH',*(x/length for x in n),*a,*b,*c,0)
 return data,volume
src=Path('PT57NG-edges.dxf').read_text().splitlines()
pairs=list(zip(map(int,src[::2]),src[1::2]))
cuts={};holes=[];total=0
with zipfile.ZipFile('PT57NG-CAD.zip','w',zipfile.ZIP_DEFLATED) as z:
 for j,(code,val) in enumerate(pairs):
  if code!=8:continue
  if val.startswith('REMOVE_'):
   layer=int(val.split('_')[-1]);off=(7-layer)*40
   k=j+1
   while pairs[k][0]!=90:k+=1
   n=int(pairs[k][1]);k+=2
   pts=[(float(pairs[k+i*3][1])-off,float(pairs[k+i*3+1][1]),float(pairs[k+i*3+2][1])) for i in range(n)]
   poly=[]
   for (x,y,b),(u,v,_) in zip(pts,pts[1:]+pts[:1]):
    poly.append((x,y))
    if not b:continue
    a=4*atan(b);r=hypot(u-x,v-y)/2/abs(sin(a/2))
    cx=(x+u)/2-(v-y)*(1-b*b)/(4*b);cy=(y+v)/2+(u-x)*(1-b*b)/(4*b)
    assert abs(r-25)<1e-8 and abs(cy-336)<1e-8 and abs(cx-(layer-5)*16)<1e-8
    t=math.atan2(y-cy,x-cx)
    poly.extend((cx+r*cos(t+a*i/96),cy+r*sin(t+a*i/96)) for i in range(1,96))
   cuts[layer]=poly
   data,V=solid(poly,16);total+=V
   z.writestr(f'layer-{layer}-subtract.stl',data)
  if val=='PT_BLIND_10':
   p=dict(pairs[j+2:j+6]);x=float(p[10])-off;y=float(p[20]);r=float(p[40])
   assert abs(x-(layer-5)*16)==22 and abs(y-336)==22
   holes.append((layer,x,y))
   data,V=solid([(x+r*cos(a*pi/32),y+r*sin(a*pi/32)) for a in range(64)],10)
   z.writestr(f'layer-{layer}-pilot-Y{y:.0f}.stl',data)
 assert len(holes)==4 and abs(total-16*pi*625)<1
 z.writestr('README.txt','Subtraction volumes only. Units mm. Default 320 x 480 x 16 local blank, origin front bottom left (viewed from speaker front). X towards rear, Y up, Z across thickness to the right. Preserve coordinates. Rear face X=320. Pilot radius 1 mm and depth 10 mm provisional. No tool compensation. Not machine code.')
 print(total,16*pi*625)
im=Image.new('RGB',(1520,800),'#faf9f5');d=ImageDraw.Draw(im)
ink='#183338';teal='#006c6d'
def txt(x,y,s,n=26,c=ink,b=False,a='lm'):
 d.text((x,y),s,c,ImageFont.truetype('C:/Windows/Fonts/segoeui'+('b' if b else '')+'.ttf',n),anchor=a)
txt(55,56,'PT 57 NG   /   торцы четырёх слоёв',42,ink,True)
txt(1460,58,'Вид сзади   •   мм',26,teal,True,'rm')
for cx,spacing,title in [(399,185,'До склейки'),(1150,112,'После совмещения')]:
 txt(cx,132,title,30,ink,True,'mm')
 for i,P in cuts.items():
  x=cx+(5.5-i)*spacing-56
  d.rectangle((x,218,x+112,666),'#efc58d',ink,2)
  txt(x+56,187,'№'+str(i),24,ink,True,'mm')
  d.polygon([(x+7*u,442-7*(v-336)) for u,v in P],'#e1f4ef',teal,2)
  for layer,u,v in holes:
   if layer==i:d.ellipse((x+7*u-7,442-7*(v-336)-7,x+7*u+7,442-7*(v-336)+7),'#ab4023')
txt(1150,442,'Ø50',44,teal,True,'mm')
txt(55,714,'Центр на 144 мм от верха. Зелёным показан снимаемый материал, красным — отверстия под шурупы.',25)
txt(55,758,'Слои нумеруются слева направо со стороны динамика. На схеме показан фрагмент задней стенки.',24)
im.save('PT57NG-edges.png')
