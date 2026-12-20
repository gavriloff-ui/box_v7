const fs=require('fs')
let code=fs.readFileSync('check.cjs','utf8').split("eval(html")[0]
const test=`
let all=[]
for(let h of [380,480,800])for(let d of [260,320,500]){
$('h').value=h;$('d').value=d; $('cut').onclick()
let line=group.children.at(-1).children[0].geometry.parameters.path
let pts=line.getPoints(8).map(v=>[D/2-v.z,H/2-v.y])
all.push({H,D,profile,insert,pts})
}
fs.writeFileSync('samples.json',JSON.stringify(all))
`
eval(code+"eval(html.split('<script>')[1].split('</script>')[0]+test)")
