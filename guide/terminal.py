from PIL import Image,ImageDraw,ImageFont
im=Image.new('RGB',(1500,930),'#faf9f5');d=ImageDraw.Draw(im)
ink='#183338';teal='#006c6d';wood='#efc58d';orange='#ad4227'
def txt(x,y,s,n=26,c=ink,b=False,a='lm'):
 d.text((x,y),s,c,ImageFont.truetype('C:/Windows/Fonts/segoeui'+('b' if b else '')+'.ttf',n),anchor=a)
txt(55,58,'Visaton PT 57 NG   /   посадка в заднюю стенку',40,ink,True)
txt(1440,60,'5192   •   мм',26,teal,True,'rm')
txt(55,134,'Вид сзади · верх корпуса',28,ink,True)
txt(662,134,'Узел крупно',28,ink,True)
d.rectangle((72,200,552,760),wood,ink,3)
for i in range(1,12):d.line((72+40*i,200,72+40*i,760),'#cc985d',1)
def pattern(x,y,k):
 def box(r):return x-k*r,y-k*r,x+k*r,y+k*r
 d.rectangle(box(28.5),'#d9e3dd',ink,3)
 d.ellipse(box(25),'#faf9f5',teal,5)
 for dx in [-22,22]:
  for dy in [-22,22]:
   a=x+k*dx;b=y+k*dy
   d.line((a-10,b,a+10,b),orange,3);d.line((a,b-10,a,b+10),orange,3)
pattern(312,560,2.5)
d.line((72,560,230,560),ink,2);txt(153,533,'96',26,ink,True,'mm')
d.line((312,200,312,481),ink,2);txt(334,331,'144',26,ink,True)
txt(312,560,'Ø50',22,teal,True,'mm')
txt(312,707,'Ширина 192',23,ink,True,'mm')
pattern(885,460,8)
txt(885,460,'Ø50 насквозь',28,teal,True,'mm')
txt(885,199,'57 × 57',25,ink,True,'mm')
txt(885,730,'44 между центрами',25,orange,True,'mm')
for i,t in enumerate(['Центры крепежа','X от левого края','Y от верха','','X 74     Y 122','X 118   Y 122','X 74     Y 166','X 118   Y 166','','Стенка 16','Глубина чашки 15']):
 txt(1160,251+i*42,t,25,ink if i<4 or i>8 else orange,i==0)
txt(55,825,'Центр выреза X 96, Y 144. Фрезеровать после склейки, до установки проводов.',28,teal,True)
txt(55,878,'Кресты — только центры. Сверло подобрать под комплектные шурупы. Схема без масштаба.',25)
im.save('PT57NG-rear.png')
