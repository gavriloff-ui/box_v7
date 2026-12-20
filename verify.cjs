const fs=require('fs')
let code=fs.readFileSync('check.cjs','utf8').split("eval(html")[0]
eval(code+"eval(html.split('<script>')[1].split('</script>')[0]+test)")
