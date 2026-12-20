import math,collections
from pathlib import Path
src=Path('FC2130-274.dxf').read_text().splitlines()
entities=[]
for code,v in zip(map(int,src[::2]),src[1::2]):
 if code==0: entities.append([(0,v)])
 else:entities[-1].append((code,v))
def points(e):return [(float(v),float(e[j+1][1])) for j,(k,v) in enumerate(e) if k==10]
def area(P):return abs(sum(x*b-y*a for (x,y),(a,b) in zip(P,P[1:]+P[:1])))/2
def dist(P,Q):
 def f(p,q):
  return min(math.hypot(x-a-t*dx,y-b-t*dy) for (a,b),(u,v) in zip(q,q[1:]+q[:1]) for dx,dy in [(u-a,v-b)] if dx or dy for x,y in p for t in [max(0,min(1,((x-a)*dx+(y-b)*dy)/(dx*dx+dy*dy)))])
 return f(P,Q) if len(P)==1 else min(f(P,Q),f(Q,P))
if __name__=='__main__':
 es={dict(e).get(8):e for e in reversed(entities)}
 for k in ['CORE','INSERT','SIDE','FRONT']:
  p=points(es[k]);print(k,area(p),min(p),max(p))
 print(dist(points(es['CORE']),[(x,y-1512) for x,y in points(es['INSERT'])]))
 print(collections.Counter(dict(e).get(8) for e in entities))
from PIL import Image,ImageDraw,ImageFont
import csv,zipfile
entities=[e for e in entities if e[0][1] in ('LWPOLYLINE','CIRCLE')]
def layer(e):return dict(e)[8]
def local(e):
 x,y=points(e)[0]
 base=3024 if y>=3024 else 1512 if y>=1512 else 0
 col=int(x//298);row=int((y-base)//504)
 i=4*row+col
 return (24 if base==3024 else i),[(a-col*298,b-base-row*504) for a,b in points(e)]
def kind(k):
 if k.startswith('CORE'):return 'outer'
 return {'SIDE':'side','FRONT':'front','INSERT':'inner'}.get(k)
def inside(p,P):
 x,y=p
 return sum((a>y)!=(b>y) and x<u+(v-u)*(y-a)/(b-a) for (u,a),(v,b) in zip(P,P[1:]+P[:1]))%2==1
def check(P,Q):
 assert not inside(P[0],Q) and not inside(Q[0],P)
 def side(a,b,c):return (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
 for a,b in zip(P,P[1:]+P[:1]):
  for c,d in zip(Q,Q[1:]+Q[:1]):
   assert not (side(a,b,c)*side(a,b,d)<0 and side(c,d,a)*side(c,d,b)<0)
 return dist(P,Q)
def prepare(W,H):
 big=W==2800
 # (index in source, speaker, left, bottom, clockwise rotation, width, height)
 places=[]
 for k in range(26):
  speaker=k//10 if k<20 else k%2
  i=k%10 if k<20 else (10 if k<22 else 11) if k<24 else 24
  if big:
   if k<21:x,y,turn=20+(k//7)*496,H-28-(k%7)*290-274,True
   elif k<24:x,y,turn=1508,H-60-(k-21)*496-480,False
   else:x,y,turn=1508,H-60-3*496-(k-24)*208-192,False
  else:
   if k<24:x,y,turn=20+(k%8)*290,H-20-(k//8)*496-480,False
   else:x,y,turn=20+(k-24)*208,H-20-3*496-192,False
  w,h=(192,192) if i==24 else ((480,274) if turn else (274,480))
  assert min(x,y,W-x-w,H-y-h)>=20
  for _,_,u,v,_,a,b in places: assert max(x-u-a,u-x-w,y-v-b,v-y-h)>=16
  places.append((i,speaker,x,y,turn,w,h))
 assert len(set((p[0],p[1]) for p in places))==26
 return places
def run(W,H):
 name=f'MDF16-{W}x{H}'
 big=W==2800;places=prepare(W,H)
 parts=[];labels=[];tab=[];score=0
 colors={'outer':'#bc7846','inner':'#52ae9f','side':'#8298b4','front':'#e5af53'}
 for i,sp,x,y,t,w,h in places:
  key='AB'[sp]+(str(i+1).zfill(2) if i<10 else {10:'L',11:'R',24:'F'}[i])
  labels.append((x+w/2,y+h/2,key,t))
  def move(a,b):return (x+b,y+274-a) if t else (x+a,y+b)
  outlines=[]
  for e in entities:
   idx,P=local(e)
   if idx!=i:continue
   k=layer(e);ty=kind(k)
   if ty:
    outlines.append(P)
    score+=area(P)
    tab.append([key,k,x,y,90 if t else 0,'4–7' if k.startswith('CORE_EDGE_') else ''])
   if k=='CUT':score-=math.pi*58**2
   if k=='PIN_THRU':score-=math.pi*3.15**2
   pts=[move(a,b) for a,b in P]
   assert all(x-1e-6<=a<=x+w+1e-6 and y-1e-6<=b<=y+h+1e-6 for a,b in pts)
   parts.append((e,k,pts))
  assert len(outlines)==(2 if i<10 else 1)
  if i==0 and sp==0:assert abs(check(*outlines)-36)<.0001
  for e in entities:
   idx,P=local(e);k=layer(e)
   if idx!=i or kind(k):continue
   radius=float(dict(e).get(40,0))
   assert any(all(inside(p,outline) for p in P) and dist(P,outline)>radius for outline in outlines)
 assert len(tab)==46 and len(parts)==2*len(entities)
 print(name,len(parts),score/1e6,'m2',max(x+w for i,sp,x,y,t,w,h in places),min(y for i,sp,x,y,t,w,h in places))
 with open(name+'.csv','w',encoding='utf-8-sig',newline='') as f:
  wr=csv.writer(f,delimiter=';');wr.writerow(['Позиция','Слой DXF','X блока, мм','Y блока, мм','По часовой, град','Торцевая операция для профилей']);wr.writerows(tab)
 out=[0,'SECTION',2,'HEADER',9,'$ACADVER',1,'AC1015',9,'$INSUNITS',70,4,0,'ENDSEC',0,'SECTION',2,'ENTITIES']
 for e,k,P in parts:
  n=0
  for a,b in e:
   if a==10:b=round(P[n][0],6)
   if a==20:b=round(P[n][1],6);n+=1
   out.extend([a,b])
  assert n==len(P)
 Path(name+'.dxf').write_bytes(('\r\n'.join(map(str,out+[0,'ENDSEC',0,'EOF']))+'\r\n').encode())
 # Illustration, separate from cutting contours.
 sc=1.5
 im=Image.new('RGB',(int((W+180)*sc),int((H+605)*sc)),'#faf9f5');d=ImageDraw.Draw(im)
 def xy(x,y):return round((x+90)*sc),round((H-y+245)*sc)
 def box(a,b,c,e,color,line=None):d.rectangle((xy(a,e),xy(c,b)),color,line,3)
 def text(x,y,v,size=34,c='#183338',bold=False,anchor='lm'):
  font=ImageFont.truetype('C:/Windows/Fonts/segoeui'+('b' if bold else '')+'.ttf',int(sc*size))
  d.text(xy(x,y),v,c,font,anchor=anchor)
 text(0,H+148,'DEXP FC-2130   /   раскрой на две колонки',65,bold=True)
 text(0,H+62,f'МДФ 16 мм    •    {W} × {H} мм    •    46 заготовок    •    размеры в мм',40)
 text(W,H+142,'v0.12',45,'#006c6d',True,'rm')
 box(0,0,W,H,'#f3e8d5','#75573e')
 if big:
  box(1802,0,W,H,'#dbe9df','#71978a')
  text(2301,1140,'Цельный остаток',56,'#295644',True,'mm')
  text(2301,1040,'≈ 1 000 × 2 070',78,'#295644',True,'mm')
  text(2301,942,'до учёта пропила',39,'#295644',False,'mm')
 else:
  box(436,20,W-20,306,'#dbe9df','#71978a')
  text(1420,160,'Свободная зона   /   1 984 × 286',46,'#295644',True,'mm')
 for e,k,P in sorted(parts,key=lambda p:not kind(p[1])):
  ty=kind(k)
  if len(P)==1:
   u,v=P[0];r=float(dict(e)[40]);d.ellipse((xy(u-r,v+r),xy(u+r,v-r)),'#faf9f5' if k=='CUT' else '#132b32','#203334',2)
  else:d.polygon([xy(a,b) for a,b in P],colors.get(ty,'#263b4a'),'#24363b',2)
 for x,y,key,t in labels:
  edge=key[1:] in ['04','05','06','07']
  if key[-1].isdigit():
   x+=-8 if t else -18;y+=18 if t else -8
  box(x-39,y-18,x+39,y+18,'#8e3927' if edge else '#193a40')
  text(x,y+1,key,25,'white',True,'mm')
 for j,(k,title) in enumerate(zip(colors,['Профили × 20','Вставки × 20','Боковины × 4','Фасады × 2'])):
  x=j*W/4;box(x,-112,x+52,-60,colors[k]);text(x+78,-84,title,40,bold=True)
 text(0,-181,'A и B — две колонки. Красные номера 04–07 — дополнительная обработка торцов под клеммник.',36)
 text(0,-257,'Минимальный зазор 16 мм. Пазы боковин и глухие отверстия обращены вверх.',36)
 im.resize((W+180,H+605),Image.Resampling.LANCZOS).save(name+'.png')
for size in [(2800,2070),(2440,1830)]:run(*size)



files=['CUTTING-274.md','PT57NG-edges.dxf','PT57NG-edges.png','FC2130-front.png']
with zipfile.ZipFile('MDF16-pair.zip','w',zipfile.ZIP_DEFLATED) as z:
 for k in ('2800x2070','2440x1830'):
  base='MDF16-'+k
  files.extend(base+'.'+ext for ext in ('csv','png','dxf'))
  data=Path(base+'.dxf').read_text().splitlines()
  assert collections.Counter(b for a,b in zip(data[::2],data[1::2]) if a=='8')==collections.Counter(layer(e) for e in entities*2)
 for name in files:z.write(name)
with zipfile.ZipFile('MDF16-pair.zip') as z:assert len(z.namelist())==10 and z.testzip() is None
