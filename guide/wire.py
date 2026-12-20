from PIL import Image,ImageDraw,ImageFont
im=Image.new('RGB',(1580,1030),'#faf9f5');d=ImageDraw.Draw(im)
ink='#183338';teal='#006c6d';wood='#efc58d'
def txt(x,y,s,n=26,c=ink,b=False,a='lm'):
 d.text((x,y),s,c,ImageFont.truetype('C:/Windows/Fonts/segoeui'+('b' if b else '')+'.ttf',n),anchor=a)
txt(64,53,'Подключение динамика   /   v0.8',43,ink,True)
txt(1512,55,'DEXP FC-2130     •     мм',25,teal,True,'rm')
txt(70,143,'Вид сзади',32,ink,True)
txt(560,143,'Левая боковина изнутри • верхняя часть',31,ink,True)
def rect(x,y,w,h):d.rectangle((x,y,x+w,y+h),wood,ink,3)
rect(70,206,384,600)
for x,col,t in [(214,ink,'−'),(310,'#b52e25','+')]:
 d.ellipse((x-21,473,x+21,515),col);txt(x,493,t,28,'white',True,'mm')
 txt(x,440,str((x-70)//2),22,ink,True,'mm')
 d.line((x,414,x,232),ink,1)
txt(262,242,'192',25,ink,True,'mm')
txt(102,494,'144 ↓',23,ink,True)
txt(262,594,'48 между осями',24,ink,True,'mm')
txt(262,734,'Низ не показан',22,ink,False,'mm')
rect(560,206,920,600)
for x in [174,238,304]:
 a=560+x*2.875
 d.rectangle((a,398,a+46,786),'#cd9c61')
for x,y in [(48,8),(310,26),(40,174),(246,112)]:
 a=560+x*2.875;b=206+y*2.875
 d.ellipse((a-9,b-9,a+9,b+9),ink)
d.rounded_rectangle((811.56,612.81,1377.94,627.19),7,teal)
for x,t in [(819,'90'),(1371,'282')]:
 d.line((x,505,x,608),ink,2);txt(x,480,t,25,ink,True,'mm')
txt(1020,302,'320',26,ink,True,'mm')
txt(592,620,'144 ↓',24,ink,True)
txt(1020,700,'Паз 5 × 4 • одна жила',26,ink,True,'mm')
txt(560,846,'Фасад слева. Размеры от внешних граней корпуса.',25)
txt(70,919,'Задние клеммы показаны условно. Диаметр сверления уточнить по втулкам купленной пары.',26,teal,True)
txt(70,970,'Вторая боковина зеркальная. Пазы загерметизировать заподлицо, оставить выходы в камере и у клемм.',25)
im.save('FC2130-wire.png')
