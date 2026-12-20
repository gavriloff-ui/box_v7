from PIL import Image,ImageDraw,ImageFont
im=Image.new('RGB',(1600,998),'#faf9f5');d=ImageDraw.Draw(im)
ink='#183338';teal='#006c6d';wood='#efc58d'
def txt(x,y,s,n=26,c=ink,b=False,a='lm'):
 d.text((x,y),s,c,ImageFont.truetype('C:/Windows/Fonts/segoeui'+('b' if b else '')+'.ttf',n),anchor=a)
txt(64,59,'Фасад   /   скрытые штифты',43,ink,True)
txt(1536,59,'DEXP FC-2130     •     v0.6     •     мм',25,teal,True,'rm')
d.line((64,108,1536,108),fill='#bcc5bf',width=2)
txt(120,156,'Тыльная сторона фасада',29,ink,True)
txt(910,156,'Торец',29,ink,True,'mm')
def panel(x,w):
 d.rectangle((x,245,x+w*3,821),wood,ink,3)
 for u in sorted(set([8,w-8])):
  for v in [40,152]:
   X=x+3*u;Y=245+3*v
   d.ellipse((X-9.45,Y-9.45,X+9.45,Y+9.45),teal)
   d.line((X-16,Y,X+16,Y),ink,2);d.line((X,Y-16,X,Y+16),ink,2)
panel(120,192);panel(886,16)
d.ellipse((234,359,582,707),'#faf9f5',ink,3)
txt(408,527,'Ø116*',36,ink,True,'mm')
for y,t in [(305,'40'),(533,'112'),(761,'40')]:txt(72,y,t,24,ink,False,'mm')
for y in [245,365,701,821]:d.line((46,y,116,y),ink,2)
for x,t in [(144,'8'),(408,'176'),(672,'8'),(910,'16')]:txt(x,212,t,24,ink,False,'mm')
txt(408,860,'192 × 192 × 16',25,ink,True,'mm')
txt(910,860,'16 × 192',25,ink,True,'mm')
txt(1020,220,'Разрез по оси штифта',29,ink,True)
d.rectangle((1020,302,1212,494),wood,ink,3);d.rectangle((1212,302,1520,494),'#e2af71',ink,3)
d.rectangle((1116,360,1380,436),'#faf9f5',ink,2)
d.rectangle((1128,362,1368,434),teal)
txt(1248,396,'Ø6 × 20',25,'white',True,'mm')
txt(1164,272,'8',24,teal,True,'mm');txt(1296,272,'14',24,teal,True,'mm')
for x in [1116,1212,1380]:d.line((x,260,x,354),ink,2)
txt(1020,534,'Фасад',24);txt(1260,534,'Боковина',24)
for i,t in enumerate(['4 буковых штифта Ø6 × 20','Сверление Ø6,3 мм','Фасад с тыла — глубина 8 мм','Оба торца — глубина 14 мм','Ось по центру толщины МДФ','Размеры от верхней кромки']):txt(1020,614+i*45,t,25,teal if i<2 else ink,i<2)
txt(65,946,'* Вырез уточнить по динамику. Схема для разметки, не в масштабе. Сначала собрать насухо.',26)
im.save('FC2130-front.png')
