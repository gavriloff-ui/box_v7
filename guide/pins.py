import json
from pathlib import Path
src=Path('diagram.py').read_text(encoding='utf-8-sig')
exec(src.split('path=curve')[0].replace('Боковой разрез','Штифты для склейки'))
poly(json.load(open('void.json')),'#faf9f5')
txt(335,14,'Координаты, мм',13,ink,True)
txt(335,35,'X от фасада вправо',9)
txt(335,49,'Y от верха вниз',9)
txt(335,78,'№              X                 Y',10,teal,True)
for i,(x,y) in enumerate(json.load(open('pins.json'))):
 y=480-y
 col='#005e62' if i<4 else '#983924'
 d.ellipse([pt(x-3.15,y-3.15),pt(x+3.15,y+3.15)],col)
 u=x+(-20 if x>200 else 20);v=y+(17 if y<40 else -17)
 line([(x,y),(u,v)],col,.8)
 d.ellipse([pt(u-8,v-8),pt(u+8,v+8)],col)
 txt(u,v,str(i+1),9,'white',True,'mm')
 for pos,n in [(335,i+1),(385,x),(445,y)]:txt(pos,101+22*i,str(n),11,col,True)
txt(335,270,'1–4   Наружный профиль',10,'#005e62',True)
txt(335,290,'5–7   Вставка',10,'#983924',True)
for i,t in enumerate(['7 стержней Ø6 × 172 мм','Сверление Ø6,3 мм','','Профили — насквозь.','Боковины — изнутри','на глубину 8 мм.','','Правая боковина в DXF','зеркально развёрнута.']):
 txt(335,330+17*i,t,9)
txt(0,503,'Фасад слева   /   480 × 192 × 320 мм   /   v0.5',10,ink,True)
im.resize((1425,1488),Image.Resampling.LANCZOS).save('FC2130-pins.png')
