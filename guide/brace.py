from pathlib import Path
s=Path('slim.html').read_text(encoding='utf8')
s=s.replace('Направляющая 16 мм','Ребро жёсткости · 16 мм').replace('<label>Правая стенка','''<button id="focus" style="width:100%">Ребро и синтепон</button>
<label>Синтепон<input id="fill" type="checkbox" checked></label>
<small id="pack"></small><label>Правая стенка''').replace('let H,D','let rib,solo=false,H,D')
s=s.replace('hole=false','hole=false,solid=false').replace('if(points===profile)','if(points===profile&&!solid)')
s=s.replace('for(let i=0;i<N+2;i++){',"""rib=Math.ceil(N/2)
const leftDepth=(rib-1)*16,rightDepth=(N-rib)*16
const area=Math.abs(T.ShapeUtils.area(pocket.map(([x,y])=>new T.Vector2(x,y))))
const describe=v=>v+' мм ('+(area*v/1e6).toFixed(3).replace('.',',')+' л)'
$('pack').textContent='Ребро — профиль № '+rib+' слева, если смотреть на фасад. Синтепон слева — '+describe(leftDepth)+', справа — '+describe(rightDepth)+'.'
function wad(start,depth){
 const g=new T.ExtrudeGeometry(new T.Shape(pocket.map(([x,y])=>new T.Vector2(x,y))),{depth,bevelEnabled:false})
 const m=mesh(g,0x93d9ed)
 m.name='fill';m.rotation.y=Math.PI/2;m.position.set(start,-H/2,D/2)
 m.add(new T.LineSegments(new T.EdgesGeometry(g,28),new T.LineBasicMaterial({color:0x317289})))
}
if($('fill').checked&&(solo||!e)){
 const x=(rib-1-N/2)*16
 wad(x-leftDepth-(solo?e*140:0),leftDepth)
 wad(x+16+(solo?e*140:0),rightDepth)
}
for(let i=0;i<N+2;i++){
if(solo&&i!==rib)continue""")
s=s.replace('end?0xd4a365:i%2?0xdcb279:0xe4bd85)','end?0xd4a365:i===rib?0xbc692c:i%2?0xdcb279:0xe4bd85,false,i===rib)\nif(i===rib)m.name="rib"')
s=s.replace('if(!end)m.add','if(!end&&!solo)m.add').replace('*(16+32*e)','*(16+(solo?0:32*e))')
s=s.replace('let f=board','if(!solo){\nlet f=board').replace("$('flow').disabled=!!e","}\n$('flow').disabled=solo||!!e")
s=s.replace('span=W+','span=solo?W+280*e:W+')
s=s.replace('function mode(angle,tilt,g,side){',"""$('focus').onclick=()=>{$('fill').checked=true;mode(.73,.18,60,false,true)}
function mode(angle,tilt,g,side,only=false){solo=only;""")
s=s.replace("['gap','side','driver','flow']","['gap','side','driver','flow','fill']")
s=s.replace('function build(){',"""function build(){
$('focus').style.background=solo?'#d3eee7':''
for(const k of ['side','driver'])$(k).disabled=solo
""")
s=s.replace("if(i===N+1", "if(i===N+1")
s=s.replace("i<N?'CORE':'SIDE'","i===rib-1?'RIB':i<N?'CORE':'SIDE'").replace('i<N;i++)poly(pocket','i<N;i++)if(i!==rib-1)poly(pocket')
s=s.replace('FC2130-slim','FC2130-rib').replace('Канал без акустического расчёта.', 'Синтепон показан голубым. В разборке он разделён по слоям.')
s=s.replace('if(!end&&!solo)m.add',"""if(!solo&&e&&$('fill').checked&&!end&&i!==rib)wad((i-(N+1)/2)*(16+32*e)-8,16)
if(!end&&!solo)m.add""")
Path('rib.html').write_text(s,encoding='utf8')
c=Path('slim.cjs').read_text(encoding='utf8').replace('slim.html','rib.html').replace('slim.dxf','rib.dxf').replace('group.children[1].geometry','group.children.find(m=>m.geometry?.parameters?.shapes?.holes?.length===1).geometry').replace("const document=", "for(let el of Object.values(els))el.style={}\nconst document=")
c=c.replace('for(let id of ["whole"', '''for(let id of ["focus","whole"''').replace('fs.writeFileSync("FC2130-rib.dxf"', '''console.log($("pack").textContent);if(group.children.filter(m=>m.name==="fill").length!==2||group.children.find(m=>m.name==="rib").geometry.parameters.shapes.holes.length!==0||dxf().match(/VOID/g).length!==9||dxf().match(/RIB/g).length!==1)throw Error("rib");fs.writeFileSync("FC2130-rib.dxf"''')
Path('rib.cjs').write_text(c,encoding='utf8')
