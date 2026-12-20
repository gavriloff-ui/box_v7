const fs=require('fs'),html=fs.readFileSync('pins.html','utf8')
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
}
for(const id of ['parts','focus','cut','whole'])$(id).onclick()
$('driver').checked=false;build()
assert.deepEqual(new T.Box3().setFromObject(group).getSize(new T.Vector3()).toArray().map(Math.round),[192,480,320])
fs.writeFileSync('FC2130-pins.dxf',dxf())
fs.writeFileSync('pins.json',JSON.stringify([...outerPins,...innerPins]))
`)
fs.writeFileSync('FC2130-pins.html',html.replace(' src="three.min.js">',()=> '>'+fs.readFileSync('../three.min.js','utf8')))
