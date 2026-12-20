let test=`
function validate(){
for(let m of group.children.slice(1,N+1))for(let part of [m,m.children[1]]){
let p=part.geometry.attributes.position,area=0
for(let i=0;i<p.count;i+=3)if([0,1,2].every(j=>p.getZ(i+j)==16))area+=Math.abs((p.getX(i+1)-p.getX(i))*(p.getY(i+2)-p.getY(i))-(p.getY(i+1)-p.getY(i))*(p.getX(i+2)-p.getX(i)))/2
let ref=Math.abs(T.ShapeUtils.area((part===m?profile:insert).map(([x,y])=>new T.Vector2(x,y))))
if(Math.abs(ref-area)>.2)throw Error([area,ref])}}
validate()
fs.writeFileSync('section.svg','<svg xmlns="http://www.w3.org/2000/svg" viewBox="-25 -15 360 510" width="540" height="765"><rect x="-25" y="-15" width="360" height="510" fill="#253535"/><g transform="translate(0 480) scale(1 -1)" fill="#eaba80" stroke="#674528">'+[profile,insert,[[0,288],[16,288],[16,326],[0,326]],[[0,442],[16,442],[16,480],[0,480]]].map(p=>'<polygon points="'+p.join(' ')+'"/>').join('')+'</g></svg>')
for(let h of [380,480,800])for(let d of [260,320,500]){$('h').value=h;$('d').value=d;build();validate()}
console.log('OK')
`
const fs=require('fs')
let code=fs.readFileSync('check.cjs','utf8').split("eval(html")[0]
eval(code+"eval(html.split('<script>')[1].split('</script>')[0]+test)")
