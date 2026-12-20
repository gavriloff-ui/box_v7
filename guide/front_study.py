from pathlib import Path
import json,re
src=Path('diagram.py').read_text(encoding='utf-8-sig')
exec(src[:src.index('txt(-40')])
code=Path('direct.html').read_text(encoding='utf8')
A,B=[json.loads(re.search(k+r'=section\((\[.*\])\)',code)[1]) for k in ['profile','insert']]
def shift(P):
 return [[z-46 if j%2==0 else z for j,z in enumerate(v)] for v in P]
C=[A[0]]+shift(A[1:3])+A[3:5]+shift(A[5:-2])+[[128,109,88,16,34,16],A[-1]]
D=[B[0]]+shift(B[1:-5])+[[24,390],[10.75,390,0,379.25,0,366],[0,192],[16,192]]
print(D[-7:])
canvas=Image.new('RGB',(800*S,626*S),'#faf9f5')
for j,(a,b,w) in enumerate([(A,B,320),(C,D,274)]):
 im=Image.new('RGB',(400*S,626*S),'#faf9f5');d=ImageDraw.Draw(im)
 txt(-35,-37,['Сейчас   /   320 мм','Эскиз   /   274 мм'][j],16,ink,True)
 rect(0,0,w,480,air);poly(curve(a));poly(curve(b))
 if not j:
  poly(json.load(open('void.json')),'#dbe1e6')
  txt(146,41,'0,55 л*',8,ink,True,'mm')
  rect(0,239,45,331,'#f8d7bf')
  line([(0,283),(46,283)],'#ab4523',1)
  txt(22,270,'46 мм',9,'#ab4523',True,'mm')
 else:
  line([(0,192),(0,366)],teal,2)
  txt(80,125,'Камера',8,ink,True,'mm')
 exec(src[src.index('for y,h in'):src.index('path=curve')])
 txt(-35,509,['Углубление под фасадом','Стенка вровень с фасадом'][j],12,ink,True)
 txt(-35,532,['* Обе полости с синтепоном суммарно','Сплошная направляющая, без полости'][j],10)
 canvas.paste(im,(j*400*S,0))
canvas.resize((1600,1252),Image.Resampling.LANCZOS).save('front-study.png')
exec(Path('acoustic.py').read_text().split("if __name__")[0].replace('320,h);y','width,h);y'))
for a,b,width in [(json.loads(re.search(r'profile=section\((\[.*\])\)',code)[1]),json.loads(re.search(r'insert=section\((\[.*\])\)',code)[1]),320),(C,D,274)]:
 A=np.array(curve(a));B=np.array(curve(b))
 calc(2,0);calc(2,72)

