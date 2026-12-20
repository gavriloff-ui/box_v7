from pathlib import Path
s=Path('rib.html').read_text(encoding='utf8')
s=s.replace('FC2130-rib','FC2130-pins').replace('Ребро жёсткости · 16 мм','Сборка на штифтах · v0.5').replace('<label>Синтепон','''<label>Штифты Ø6<input id="pins" type="checkbox" checked></label><small id="pinInfo"></small><label>Синтепон''').replace(",'fill']",",'fill','pins']").replace('В DXF нет отверстий под крепёж и поправок на фрезу.', 'DXF — слой BLIND_8 сверлить изнутри на 8 мм. Крепление динамика и поправки на фрезу не заданы.')
s=s.replace('function board(points,color,hole=false,solid=false){','''let outerPins,innerPins
function board(points,color,hole=false,solid=false,depth=16,blind=false){''')
s=s.replace('if(hole){','''const pattern=points===profile?outerPins:points===insert?innerPins:blind?[...outerPins,...innerPins]:[]
for(const [x,y] of pattern){let path=new T.Path();path.absarc(x,y,3.15,0,Math.PI*2,true);shape.holes.push(path)}
if(hole){''').replace('{depth:16,bevelEnabled','{depth,bevelEnabled')
s=s.replace('rib=Math.ceil(N/2)',"""rib=Math.ceil(N/2)
outerPins=[[48,H-8],[D-10,H-26],[D-10,26],[48,8]]
innerPins=section([[40,174],[246,112],[150,382]])
$('pinInfo').textContent='7 буковых стержней Ø6 × '+(N*16+12)+' мм. Сверление Ø6,3 мм. В боковинах — глухое, 8 мм изнутри.'
$('pins').disabled=solo
if(!solo&&$('pins').checked){
 for(const [x,y] of [...outerPins,...innerPins]){
  const pin=mesh(new T.CylinderGeometry(3,3,N*16+12,32),0x00848c)
  pin.name='pin';pin.rotation.z=Math.PI/2;pin.position.set(0,y-H/2,D/2-x)
 }
}""")
s=s.replace('false,i===rib)','''false,i===rib,end?8:16,end&&i!==0)
if(end){
 const inner=board(wall,0xd4a365,false,false,8,i===0)
 inner.position.z=8;m.add(inner)
}''')
s=s.replace("out.push(0,'CIRCLE',100,'AcDbEntity',8,'CUT'", """function drill(i,offset,list,name){
 for(const [a,b] of list)out.push(0,'CIRCLE',100,'AcDbEntity',8,name,100,'AcDbCircle',10,i%4*(D+24)+a,20,offset+Math.floor(i/4)*(H+24)+b,30,0,40,3.15)
}
for(let i=0;i<N;i++){drill(i,0,outerPins,'PIN_THRU');drill(i,base,innerPins,'PIN_THRU')}
for(let i=N;i<N+2;i++)drill(i,0,[...outerPins,...innerPins],'BLIND_8')
out.push(0,'CIRCLE',100,'AcDbEntity',8,'CUT'""")
# Present both cheeks in the drawing with inner faces upward, opposite handed.
s=s.replace("poly(i<N?profile:wall,i%4", "poly(i<N?profile:i===N?wall:wall.map(([x,y])=>[D-x,y]),i%4")
s=s.replace("drill(i,0,[...outerPins,...innerPins],'BLIND_8')","drill(i,0,[...outerPins,...innerPins].map(([x,y])=>[i===N?x:D-x,y]),'BLIND_8')")
Path('pins.html').write_text(s,encoding='utf8')
c=Path('rib.cjs').read_text(encoding='utf8')
c="const fs=require('fs'),html=fs.readFileSync('pins.html','utf8')\n"+c[c.index('const THREE'):c.index('eval(html')]
Path('pins.cjs').write_text(c,encoding='utf8')
