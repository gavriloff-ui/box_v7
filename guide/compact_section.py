from pathlib import Path
import math,json,re
exec(Path('front_study.py').read_text(encoding='utf-8-sig').split('print(D')[0])
model=Path('compact.html').read_text(encoding='utf8')
route=curve(json.loads(re.search(r'const route=section\((\[.*\])\)',model)[1]))
data=Path('FC2130-274.dxf').read_text().splitlines()
pairs=list(zip(map(int,data[::2]),data[1::2]))
def geom(name):
 i=pairs.index((8,name))+3
 assert pairs[i][0]==70
 i+=1;res=[]
 while pairs[i][0]==10:
  res.append((float(pairs[i][1]),float(pairs[i+1][1])))
  i+=2
 return res
for name,cmd in [('CORE',C),('INSERT',D)]:
 orig=curve(cmd);pts=geom(name)
 assert len(pts)==len(orig)
 for (x,y),(u,v) in zip(orig,pts):
  assert abs(x-u)<1e-6 and abs(y+v-(480 if name=='CORE' else 1992))<1e-6
print('DXF contours verified')
def contains(x,y,P):
 return sum((b>y)!=(d>y) and x<a+(c-a)*(y-b)/(d-b) for (a,b),(c,d) in zip(P,P[1:]+P[:1]))%2
for cmd in [C,D]:
 pts=curve(cmd)
 for x,y in route:assert not contains(x,y,pts)
 for i in range(16,55):
  rad=max(32,55-23*(i+1)/36)
  for y in range(math.ceil(96-rad),math.floor(96+rad)+1):assert not contains(i,y,pts)
im=Image.new('RGB',(468*S,587*S),'#faf9f5');d=ImageDraw.Draw(im)
txt(-37,-34,'DEXP FC-2130   /   274 мм',16,ink,True)
txt(376,-33,'v0.12',11,teal,True,'rm')
rect(0,0,274,480,air);poly(curve(C));poly(curve(D))
exec(src[src.index('for y,h in'):src.index('path=curve')])
line(route,teal,2)
for i in [24,64,96,129,160,193,226,259,292,len(route)-1]:
 if i>=len(route):continue
 x,y=route[i];u,v=route[i-1];a=math.atan2(y-v,x-u)
 poly([(x+math.cos(a)*p-math.sin(a)*q,y+math.sin(a)*p+math.cos(a)*q) for p,q in [(4,0),(-4,3),(-4,-3)]],teal,teal)
for x,y,t in [(168,180,-1),(233,180,1)]:poly([(x,y+5*t),(x-4,y-4*t),(x+4,y-4*t)],teal,teal)
for x,y in [(48,8),(264,26),(264,454),(48,472),(40,174),(200,112),(104,382)]:
 d.ellipse([pt(x-3.15,y-3.15),pt(x+3.15,y+3.15)],'#865236')
txt(74,77,'4,53 л',9,ink,True,'mm')
for y,t,u in [(84,'Камера','за динамиком'),(212,'Фасад','без уступа'),(329,'Два канала','48 и 50 мм'),(427,'Выход','вперёд')]:
 txt(290,y,t,11,ink,True);txt(290,y+16,u,9)
txt(-37,504,'480 × 192 × 274 мм   ·   МДФ 16 мм   ·   Разрез без боковины',10,ink,True)
im.resize((936,1174),Image.Resampling.LANCZOS).save('FC2130-274.png')
