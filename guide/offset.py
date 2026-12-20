from pathlib import Path
p=Path('slim.html')
s=p.read_text()
s=s[:s.index('// Erode')]+"""// Parallel offset of the guide, clipped to the roof and channel wall.
const right=16+(190-16)*(D-32)/288-16
const arc=profile.slice(-34,-1)
let normals=arc.slice(1).map(([x,y],i)=>{
 let dx=x-arc[i][0],dy=y-arc[i][1],l=Math.hypot(dx,dy)
 return [dy/l,-dx/l]
})
let edge=arc.map(([x,y],i)=>{
 let [a,b]=normals[Math.max(0,i-1)], [c,d]=normals[Math.min(i,normals.length-1)]
 let k=16/(1+a*c+b*d)
 return [x+k*(a+c),y+k*(b+d)]
})
let blend=(a,b,t)=>a.map((v,i)=>v+(b[i]-v)*t)
let start=edge.findIndex(([x])=>x<right),end=edge.findIndex(([x,y])=>y>H-16)
function cross(i,k,v){let a=edge[i-1],b=edge[i];return blend(a,b,(v-a[k])/(b[k]-a[k]))}
let bottom=cross(start,0,right),top=cross(end,1,H-16)
pocket=[]
function round(a,b,c){
 for(let i=0;i<17;i++){let t=i/16;pocket.push(blend(blend(a,b,t),blend(b,c,t),t))}
}
let cut=edge.findIndex(([x,y])=>y>bottom[1]+13),stop=edge.findIndex(([x])=>x<top[0]+13)
round([right,bottom[1]+16],bottom,edge[cut])
pocket.push(...edge.slice(cut+1,stop-1))
round(edge[stop-1],top,[top[0]+16,H-16])
round([right-8,H-16],[right,H-16],[right,H-24])
"""+s[s.index('wall=[['):]
p.write_text(s)
