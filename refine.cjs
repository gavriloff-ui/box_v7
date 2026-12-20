const fs=require('fs')
let s=fs.readFileSync('model.html','utf8').replace('R,profile','R,insert,profile').replace(/let a=Math.round[\s\S]*?wall=\[/,`let a=Math.round(.36*D),b=Math.round(.75*D),u=94,v=150,top=H-72
let step=(top-v)/4,L=a+16+Math.round(.13*D),Q=b-Math.round(.13*D)
function rounded(P){
let out=[],len=P.length
for(let i=0;i<len;i++){
let [x,y,t=0]=P[i], [j,k]=P[(i+len-1)%len],[l,m]=P[(i+1)%len]
let A=Math.hypot(j-x,k-y),B=Math.hypot(l-x,m-y),rad=Math.min(t,A/2,B/2)
if(!rad){out.push([x,y]);continue}
let ax=(j-x)/A,ay=(k-y)/A,bx=(l-x)/B,by=(m-y)/B
for(let z=0;z<=12;z++){
let theta=z*Math.PI/24,p=rad*(1-Math.sin(theta)),q=rad*(1-Math.cos(theta))
let X=x+ax*p+bx*q,Y=y+ay*p+by*q,last=out.at(-1)
if(!last||Math.hypot(X-last[0],Y-last[1])>1e-6)out.push([+X.toFixed(5),+Y.toFixed(5)])
}}
return out}
let mid=v+2*step
profile=rounded([[16,H],[D,H],[D,0],[0,0],[0,16,6],[D-16,16,58],[D-16,H-16,54],[a+16,H-16,42],
[a+16,mid+8,24],[L,mid+8,8],[L,mid-8,8],[a+16,mid-8,24],[a+16,v,8],[a,v,8],[a,H-16,36],[16,H-16,6]])
let inner=[[0,H-192],[16,H-192],[16,u,46],[b,u,40]]
for(let y of [v+step,v+3*step])inner.push([b,y-8,24],[Q,y-8,8],[Q,y+8,8],[b,y+8,24])
insert=rounded([...inner,[b,top,8],[b+16,top,8],[b+16,u-16,54],[0,u-16,46]])
wall=[`)
s=s.replace('m.rotation.y=Math.PI/2;', 'if(!end)m.add(board(insert,i%2?0xdcb279:0xe4bd85));m.rotation.y=Math.PI/2;')
.replace("N+' профилей", "N+' пар профилей")
.replace("let y=Math.ceil((N+2)/4)*(H+24);", "let base=Math.ceil((N+2)/4)*(H+24);for(let i=0;i<N;i++)poly(insert,i%4*(D+24),base+Math.floor(i/4)*(H+24),'INSERT');let y=base+Math.ceil(N/4)*(H+24);")
.replace('yaw=.96,pitch=.24','yaw=1.23,pitch=.13')
fs.writeFileSync('model.html',s)
