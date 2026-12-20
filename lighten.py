from pathlib import Path
p=Path('guide')
s=(p/'model.html').read_text(encoding='utf8')
s=s.replace('R,insert','R,pocket,insert').replace('if(hole){','if(points===profile)shape.holes.push(new T.Path(pocket.map(([x,y])=>new T.Vector2(x,y))))\nif(hole){')
i=s.index('wall=[[')
s=s[:i]+"""// Erode the space above the guide by 16 mm plus the 5 mm corner radius.
const right=16+(190-16)*(D-32)/288,rad=5,margin=16+rad
let hull=[[16,H-margin],[right-margin,H-margin],[right-margin,H-166],[16,H-166]]
const arc=profile.slice(-34,-1)
for(let i=1;i<arc.length;i++){
 const [x,y]=arc[i-1],dx=arc[i][0]-x,dy=arc[i][1]-y
 const dist=([u,v])=>((u-x)*dy-(v-y)*dx)/Math.hypot(dx,dy)-margin
 let next=[]
 hull.forEach((a,j)=>{
  let b=hull[(j+1)%hull.length],da=dist(a),db=dist(b)
  if(da>=0)next.push(a)
  if((da<0)!=(db<0))next.push(a.map((x,k)=>x+(b[k]-x)*da/(da-db)))
 })
 hull=next
}
pocket=[]
hull.forEach(([x,y],i)=>{
 const angle=j=>{let a=hull[j%hull.length],b=hull[(j+1)%hull.length];return Math.atan2(b[0]-a[0],a[1]-b[1])}
 let start=angle(i+hull.length-1),end=angle(i)
 if(end>start)end-=2*Math.PI
 let count=Math.max(1,Math.ceil((start-end)*12/Math.PI))
 for(let k=0;k<=count;k++){
  let t=start+(end-start)*k/count
  pocket.push([x+rad*Math.cos(t),y+rad*Math.sin(t)])
 }
})
"""+s[i:]
s=s.replace("let base=Math.ceil","for(let i=0;i<N;i++)poly(pocket,i%4*(D+24),Math.floor(i/4)*(H+24),'VOID')\nlet base=Math.ceil").replace('Камера с направляющей','Направляющая 16 мм').replace('FC2130-guide','FC2130-slim')
(p/'slim.html').write_text(s,encoding='utf8')
c=(p/'check.cjs').read_text(encoding='utf8-sig').replace('model.html','slim.html').replace('FC2130-draft','FC2130-slim').replace('FC2130.html','FC2130-slim.html')
c=c.replace('for(let id of ["whole"',"""for(let d of [260,320,500]){$("d").value=d;build();let A=P=>Math.abs(T.ShapeUtils.area(P.map(([x,y])=>new T.Vector2(x,y)))),ref=A(profile)-A(pocket),p=group.children[1].geometry.attributes.position,total=0;for(let i=0;i<p.count;i+=3)if([0,1,2].every(j=>p.getZ(i+j)==16))total+=A([i,i+1,i+2].map(j=>[p.getX(j),p.getY(j)]));console.log(D,A(pocket),ref,total);if(Math.abs(ref-total)>.1)throw Error("mesh");if(d===320)fs.writeFileSync("void.json",JSON.stringify(pocket.map(([x,y])=>[x,H-y])))}$("d").value=320;for(let id of ["whole" """)
(p/'slim.cjs').write_text(c,encoding='utf8')
