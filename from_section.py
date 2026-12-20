import ast,json,re
from pathlib import Path
src=Path('diagram.py').read_text(encoding='utf-8-sig')
a,b,route=[ast.literal_eval(x) for x in re.findall(r'^(?:poly\(curve|path=curve)\((\[.*\])\)',src,re.M)]
a[0]=(16,0);a[-1]=(16,16)
b[0]=(16,166);b.append((16,192))
s=Path('model.html').read_text(encoding='utf-8-sig')
block="""// Original section coordinates in mm, measured from the front top edge.
function section(commands){
 const points=[]
 for(const v of commands){
  if(v.length===2){points.push(v);continue}
  const [x,y]=points.at(-1),[a,b,c,d,u,w]=v
  for(let i=1;i<=32;i++){
   let t=i/32,k=1-t
   points.push([k**3*x+3*k*k*t*a+3*k*t*t*c+t**3*u,k**3*y+3*k*k*t*b+3*k*t*t*d+t**3*w])
  }
 }
 return points.map(([x,y])=>[x<=16?x:x>=304?D+x-320:16+(x-16)*(D-32)/288,
 H-(y<=192?y:y>=464?H+y-480:192+(y-192)*(H-208)/272)])
}
profile=section(PROFILE)
insert=section(INSERT)
const route=section(ROUTE)
""".replace('PROFILE',json.dumps(a)).replace('INSERT',json.dumps(b)).replace('ROUTE',json.dumps(route))
s=s[:s.index('// Original section')]+block+s[s.index('wall=[['):]
if 'id="flow"' not in s:s=s.replace('<hr><b>ГАБАРИТЫ','<label>Путь волны<input id="flow" type="checkbox" checked></label><hr><b>ГАБАРИТЫ')
if 'const guide=' not in s:s=s.replace('span=W+',"""$('flow').disabled=!!e||$('side').checked
if(!$('flow').disabled&&$('flow').checked){
 const path=new T.CurvePath()
 const pts=route.map(([x,y])=>new T.Vector3(W/2-14,y-H/2,D/2-x))
 pts.slice(1).forEach((v,i)=>path.add(new T.LineCurve3(pts[i],v)))
 const guide=new T.Group();group.add(guide)
 function marker(g){let obj=new T.Mesh(g,new T.MeshBasicMaterial({color:0x006a70}));guide.add(obj);return obj}
 marker(new T.TubeGeometry(path,480,1.5,8,false))
 for(let i=0;i<16;i++){
  const t=(i+.94)/16,cone=marker(new T.ConeGeometry(5.4,13,16))
  cone.position.copy(path.getPoint(t))
  cone.quaternion.setFromUnitVectors(new T.Vector3(0,1,0),path.getTangent(t))
 }
}
span=W+""").replace("['gap','side','driver']","['gap','side','driver','flow']").replace("mode(Math.PI/2,0,0,false)","($('flow').checked=true,mode(Math.PI/2,0,0,false))")
s=s.replace('yaw=1.23,pitch=.13','yaw=1.31,pitch=.105')
Path('model.html').write_text(s,encoding='utf8')

