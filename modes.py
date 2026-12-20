from PIL import Image,ImageDraw,ImageFont
import json,math
q=next(v for v in json.load(open('samples.json')) if v['D']==320 and v['H']==480)
p=q['pts']
print(sum(math.dist(u,v) for u,v in zip(p,p[1:]) if u[1]>=166 and u[0]>=0))
canvas=Image.new('RGB',(1160,750),'#f4f3ef')
d=ImageDraw.Draw(canvas)
def label(x,y,t,z,b=False,c='#21353a'):
 d.text((x,y),t,c,ImageFont.truetype('C:/Windows/Fonts/segoeui'+('b' if b else '')+'.ttf',z))
label(40,18,'DEXP FC-2130   /   Собственные колебания воздуха в корпусе',31,True)
label(40,66,'Жёсткие стенки и неподвижный диффузор   ·   Без заполнителя   ·   Поправка на выход 72 мм',21)
for i,f in enumerate([49,143,250]):
 x=40+380*i
 label(x,110,str(f)+' Гц',30,True)
 canvas.paste(Image.open('mode%d.png'%i),(x,162))
for x,c,t in [(40,'#096f7d','Сжатие'),(237,'#d2602c','Разрежение'),(477,'#faf9ef','Узел давления')]:
 d.rectangle((x,671,x+26,697),c,'#acaeaf')
 label(x+36,668,t,20)
label(40,707,'Цвет показывает относительное давление в один момент колебания. Для каждой частоты шкала своя.',20)
canvas.save('FC2130-modes.png')
canvas.resize((580,375)).save('small-modes.png')
