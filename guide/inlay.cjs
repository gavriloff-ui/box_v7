const fs=require('fs'),html=fs.readFileSync('inlay.html','utf8')
const THREE=require('../three.min.js'),window={},devicePixelRatio=1,els={}
THREE.WebGLRenderer=class{setSize(){}setPixelRatio(){}render(){}}
for(let [_,id,s] of html.matchAll(/id="(\w+)"([^>]*)>/g))els[id]={value:s.match(/value="(\d+)"/)?.[1],checked:s.includes('checked'),clientWidth:900,clientHeight:700}
for(let el of Object.values(els))el.style={}
const document={getElementById:id=>els[id]}
const assert=require('node:assert/strict')
eval(html.split('<script>')[1].split('</script>')[0]+String.raw`
function clearance([x,y],P,inside=true){
 let hit=false,min=Infinity
 P.forEach(([a,b],j)=>{
 const [u,v]=P[(j+1)%P.length],dx=u-a,dy=v-b
 if((b>y)!=(v>y)&&x<a+dx*(y-b)/dy)hit=!hit
 let t=Math.max(0,Math.min(1,((x-a)*dx+(y-b)*dy)/(dx*dx+dy*dy)))
 min=Math.min(min,Math.hypot(x-a-dx*t,y-b-dy*t))
 })
 assert.equal(hit,inside)
 return min-3.15
}
for(const [d,h,n] of [[260,380,9],[500,800,18],[260,800,10],[500,380,10],[320,480,10]]){
 $('d').value=d;$('h').value=h;$('n').value=n;$('whole').onclick()
 const gaps=[...outerPins.map(p=>Math.min(clearance(p,profile),clearance(p,pocket,false))),...innerPins.map(p=>clearance(p,insert)),...[...outerPins,...innerPins].map(p=>clearance(p,wall))]
 console.log(D,H,Math.min(...gaps))
 assert(Math.min(...gaps)>1.9)
 assert.equal(group.children.filter(m=>m.name==='pin').length,7)
 assert.equal(dxf().match(/PIN_THRU/g).length,N*7)
 assert.equal(dxf().match(/BLIND_8/g).length,14)
 assert.equal(dxf().match(/FACE_BACK_8/g).length,4)
 group.updateMatrixWorld(true)
 let centers=[],pins=[]
 group.traverse(o=>{
  if(o.name==='edgeBores') for(let y of [40,152])centers.push(o.localToWorld(new T.Vector3(8,y,14)))
  if(o.name==='frontPin')pins.push(o.getWorldPosition(new T.Vector3()))
 })
 assert.equal(pins.length,4);assert.equal(centers.length,4)
 for(let p of pins)assert(centers.some(q=>q.distanceTo(p.clone().add(new T.Vector3(0,0,3)))<1e-6))
 for(let [x,y] of frontPins){
 assert(clearance([x,y],face)>4.8)
 assert(Math.hypot(x-W/2,y-96)>R+3.15)
 for(let [a,b] of [...innerPins,...outerPins]) assert(Math.hypot(Math.max(0,a-30),b-H+192-y)>6.3)
 }
 $('cable').onclick()
 const wires=group.children.filter(m=>m.name==='wire')
 assert.equal(wires.length,2)
 console.log('wire length',wires[0].userData.length)
 assert.equal(dxf().match(/WIRE_POCKET_4/g).length,2)
 for(let p of groove){
 assert(clearance(p,wall)>0)
 for(let q of [...outerPins,...innerPins])assert(Math.hypot(p[0]-q[0],p[1]-q[1])>3.15)
 }
 $('back').onclick()
 const area=P=>Math.abs(T.ShapeUtils.area(P.map(([x,y])=>new T.Vector2(x,y))))
 const [up,down]=layerParts()
 assert(Math.abs(area(profile)-area(up)-area(down)-16*72)<.001)
 outerPins.forEach((p,i)=>assert(clearance(p,i<2?up:down)>4))
 for(const p of pocket)assert(clearance(p,up)>-3.15)
 assert.equal(dxf().match(/PT_LOWER/g).length,windowWidth()/16)
 for(const data of [dxf(),rearDrawing()]){
  assert.equal(data.match(/PT_BLIND_10/g).length,4)
  assert.equal(data.match(/PT_CUT_D50/g).length,1)
  assert.equal(data.match(/PT_PLATE/g).length,1)
 }
 assert.equal(group.children.find(o=>o.name==='inlayFace').geometry.parameters.shapes.holes.length,5)
 assert.equal(group.children.find(o=>o.name==='inlayBack').geometry.parameters.shapes.holes.length,1)
 console.log('seat mm',windowWidth(),72)
 $('panel').onclick()

}
$('mount').onclick()
let count=0;group.traverse(o=>{if(o.name==='screw')count++});assert.equal(count,4)
assert.equal(template().match(/TEST_PILOT_13/g).length,4)
assert(!dxf().includes('PILOT'))
$('pcd').value=124;build();assert.equal(fixings.length,0)
$('pcd').value=138;build()

for(const id of ['parts','focus','cut','whole'])$(id).onclick()
$('driver').checked=false;build()
for(let m of group.children)if(m.position.z<=-D/2)m.visible=false
const body=new T.Group()
for(let m of [...group.children])if(m.visible&&m.geometry?.type==='ExtrudeGeometry')body.add(m)
assert.deepEqual(new T.Box3().setFromObject(body).getSize(new T.Vector3()).toArray().map(Math.round),[192,480,320])
fs.writeFileSync('PT57NG-inlay.dxf',rearDrawing())
fs.writeFileSync('FC2130-inlay.dxf',dxf())

`)
fs.writeFileSync('FC2130-inlay.html',html.replace(' src="three.min.js">',()=> '>'+fs.readFileSync('../three.min.js','utf8')))
