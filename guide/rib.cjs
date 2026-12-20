const fs=require('fs')
let html=fs.readFileSync('rib.html','utf8').replace(/profile=\[\[16,H\].*\n\/\/ /,'// ').replace('u=H-86,v=H-160','u=102,v=180').replace('[16,H-16],[16,H-192],[16,u]','[16,H-16],[16,H-192],[32,H-192],[32,u]').replace('[b+2,H-85],[b+8,H-88],[b+14,H-85]','[b+2,H-75],[b+8,H-72],[b+14,H-75]')
fs.writeFileSync('rib.html',html)
const THREE=require('../three.min.js'),window={},devicePixelRatio=1,els={}
THREE.WebGLRenderer=class{setSize(){}setPixelRatio(){}render(){}}
for(let [_,id,s] of html.matchAll(/id="(\w+)"([^>]*)>/g))els[id]={value:s.match(/value="(\d+)"/)?.[1],checked:s.includes('checked'),clientWidth:900,clientHeight:700}
for(let el of Object.values(els))el.style={}
const document={getElementById:id=>els[id]}
eval(html.split('<script>')[1].split('</script>')[0]+
'for(let d of [260,320,500]){$("d").value=d;build();let A=P=>Math.abs(T.ShapeUtils.area(P.map(([x,y])=>new T.Vector2(x,y)))),ref=A(profile)-A(pocket),p=group.children.find(m=>m.geometry?.parameters?.shapes?.holes?.length===1).geometry.attributes.position,total=0;for(let i=0;i<p.count;i+=3)if([0,1,2].every(j=>p.getZ(i+j)==16))total+=A([i,i+1,i+2].map(j=>[p.getX(j),p.getY(j)]));console.log(D,A(pocket),ref,total);if(Math.abs(ref-total)>.1)throw Error("mesh");if(d===320)fs.writeFileSync("void.json",JSON.stringify(pocket.map(([x,y])=>[x,H-y])))}$("d").value=320;for(let id of ["focus","whole" ,"parts","cut"]){$(id).onclick();console.log(id,group.children.length)}; $("driver").checked=false;$("whole").onclick();console.log(new T.Box3().setFromObject(group).getSize(new T.Vector3()),dxf().match(/LWPOLYLINE/g).length);console.log($("pack").textContent);if(group.children.filter(m=>m.name==="fill").length!==2||group.children.find(m=>m.name==="rib").geometry.parameters.shapes.holes.length!==0||dxf().match(/VOID/g).length!==9||dxf().match(/RIB/g).length!==1)throw Error("rib");fs.writeFileSync("FC2130-rib.dxf",dxf())')
fs.writeFileSync('FC2130-rib.html',html.replace(' src="three.min.js">',()=> '>'+fs.readFileSync('../three.min.js','utf8')))
