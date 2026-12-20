from PIL import Image,ImageDraw,ImageFont
im=Image.new('RGB',(1540,852),'#faf9f5');d=ImageDraw.Draw(im)
ink='#183338';teal='#006c6d';wood='#efc58d';orange='#ad4227'
def txt(x,y,s,n=26,c=ink,b=False,a='lm'):
 d.text((x,y),s,c,ImageFont.truetype('C:/Windows/Fonts/segoeui'+('b' if b else '')+'.ttf',n),anchor=a)
txt(55,56,'PT 57 NG   /   посадка до склейки',42,ink,True)
txt(1480,58,'v0.10   •   мм',26,teal,True,'rm')
txt(55,138,'Задняя стенка · фрагмент',32,ink,True)
txt(899,138,'Вставка · лицевая сторона',32,ink,True)
for i in range(12):
 x=55+i*60
 for a,b in ([(220,330),(600,710)] if 4<=i<=7 else [(220,710)]):
  d.rectangle((x,a,x+60,b),wood if not 4<=i<=7 else '#d19757',ink,2)
 if i in range(1,11):txt(x+30,260,str(i),24,ink,True,'mm')
txt(415,418,'64 × 72',37,teal,True,'mm')
txt(415,473,'Окно',25,ink,True,'mm')
txt(415,512,'слои 4–7',25,ink,False,'mm')
txt(415,747,'Верх окна в 108 мм от верха корпуса',25,ink,False,'mm')
x=1140;y=465;k=7
d.rectangle((x-31.9*k,y-35.9*k,x+31.9*k,y+35.9*k),wood,ink,3)
d.ellipse((x-175,y-175,x+175,y+175),'#faf9f5',teal,5)
for u in [-154,154]:
 for v in [-154,154]:
  a=x+u;b=y+v;d.ellipse((a-7,b-7,a+7,b+7),orange)
  d.line((a-16,b,a+16,b),orange,2);d.line((a,b-16,a,b+16),orange,2)
txt(x,y-23,'Ø50',44,teal,True,'mm')
txt(x,y+24,'насквозь',24,ink,False,'mm')
txt(x,250,'63,8',25,ink,True,'mm')
txt(1416,y,'71,8',25,ink,True,'mm')
txt(x,750,'4 отверстия по квадрату 44 × 44',25,ink,False,'mm')
txt(55,806,'Вставка входит в общий DXF. Пилоты Ø2 × 10 мм — пробные, проверить по шурупам до фрезеровки.',25,teal,True)
im.save('PT57NG-inlay.png')
