// node three_preview.cjs CACHE NEW_FRAMES_DIR [COUNT]. Local packages only.
const fs=require('fs'),http=require('http'),pp=require('puppeteer-core'),path=require('path')
const [cache,out,count]=process.argv.slice(2)
const frames=JSON.parse(fs.readFileSync(path.join(cache,'motion.json')))
const n=Number(count||frames.length)
if(!Number.isInteger(n)||n<2||n>10000||frames.length<2)throw Error('invalid count')
if(!process.env.CHROME_PATH) throw Error('set CHROME_PATH')
const lib=path.dirname(require.resolve('three'))
fs.mkdirSync(out)
const server=http.createServer((req,res)=>{
 const name=req.url.slice(1)
 if(req.headers.host!=='127.0.0.1:'+server.address().port){res.writeHead(403);return res.end()}
 if(!name)return res.end('<script>window.previewCount='+n+'</script><script type=module src="/run.js"></script>')
 let file
 if(/^three\.(module|core)\.js$/.test(name))file=path.join(lib,name)
 else if(name==='run.js')file=path.join(__dirname,'three_view.mjs')
 else if(/^cache\/([sd][vfc]\.bin|\d+\.bin|motion\.json)$/.test(name))file=path.join(cache,name.slice(6))
 else if(/^save\d+$/.test(name)&&Number(name.slice(4))<n&&req.method==='POST'&&req.headers.origin==='http://'+req.headers.host){
  let w=fs.createWriteStream(path.join(out,name.slice(4).padStart(4,'0')+'.png'),{flags:'wx'})
  w.on('error',()=>{res.writeHead(409);res.end()})
  w.on('finish',()=>res.end('ok'));req.pipe(w);return
 }
 if(!file||!fs.existsSync(file)){res.writeHead(404);return res.end()}
 if(name.endsWith('.js'))res.setHeader('Content-Type','text/javascript')
 fs.createReadStream(file).pipe(res)
})
server.listen(0,'127.0.0.1',async()=>{
 let b
 try {
  b=await pp.launch({executablePath:process.env.CHROME_PATH,args:['--enable-gpu']})
  const p=await b.newPage()
  const error=new Promise((_,fail)=>p.once('pageerror',fail))
  await p.goto('http://127.0.0.1:'+server.address().port)
  await Promise.race([p.waitForFunction('window.done',{timeout:550000}),error])
  fs.writeFileSync(path.join(out,'timing.json'),JSON.stringify({sourceFrames:frames.length,count:n,retimed:n!==frames.length,ms:await p.evaluate(()=>window.done)}))
 } catch(e){console.error(e);process.exitCode=1}
 finally {if(b)await b.close();server.close()}
})
