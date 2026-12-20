const fs=require('fs')
let s=fs.readFileSync('model.html','utf8').replace(/let a=Math.round[\s\S]*?function rounded/,'let b=Math.round(D*.5)-8,u=94,top=H-86\nfunction rounded')
.replace(/let mid=v[\s\S]*?wall=/,`profile=rounded([[16,H],[D,H],[D,0],[0,0],[0,16,6],[D-16,16,82],[D-16,H-16,100],[16,H-16,6]])
// Two passages separated by one continuous curved divider.
let left=[],right=[],start=u+44,finish=top-30
for(let i=0;i<=120;i++){
let t=i/120,y=start+t*(finish-start)
let x=b+Math.min(D*.12,(finish-start)*.16)*Math.sin(2*Math.PI*t)*Math.sin(Math.PI*t)**2
left.push([x,y]);right.unshift([x+16,y])
}
insert=rounded([[0,H-192],[16,H-192],[16,u,44],[b,u,44],...left,[b,top,8],[b+16,top,8],...right,[b+16,u-16,60],[0,u-16,46]])
wall=`)
fs.writeFileSync('model.html',s)

