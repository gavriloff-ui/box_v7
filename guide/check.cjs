const fs=require('fs')
let html=fs.readFileSync('model.html','utf8').replace(/profile=\[\[16,H\].*\n\/\/ /,'// ').replace('u=H-86,v=H-160','u=102,v=180').replace('[16,H-16],[16,H-192],[16,u]','[16,H-16],[16,H-192],[32,H-192],[32,u]').replace('[b+2,H-85],[b+8,H-88],[b+14,H-85]','[b+2,H-75],[b+8,H-72],[b+14,H-75]')
fs.writeFileSync('model.html',html)
const THREE=require('../three.min.js'),window={},devicePixelRatio=1,els={}
THREE.WebGLRenderer=class{setSize(){}setPixelRatio(){}render(){}}
for(let [_,id,s] of html.matchAll(/id="(\w+)"([^>]*)>/g))els[id]={value:s.match(/value="(\d+)"/)?.[1],checked:s.includes('checked'),clientWidth:900,clientHeight:700}
const document={getElementById:id=>els[id]}
eval(html.split('<script>')[1].split('</script>')[0]+
'for(let id of ["whole","parts","cut"]){$(id).onclick();console.log(id,group.children.length)}; $("driver").checked=false;$("whole").onclick();console.log(new T.Box3().setFromObject(group).getSize(new T.Vector3()),dxf().match(/LWPOLYLINE/g).length);fs.writeFileSync("FC2130-draft.dxf",dxf())')
fs.writeFileSync('FC2130.html',html.replace(' src="three.min.js">',()=> '>'+fs.readFileSync('../three.min.js','utf8')))
