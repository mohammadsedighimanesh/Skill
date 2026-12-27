import * as T from './three.module.js'
const R=new T.WebGLRenderer({antialias:true,preserveDrawingBuffer:true}),S=new T.Scene(),cam=new T.PerspectiveCamera()
R.setSize(1920,1080);S.background=new T.Color(0xc4d9e7);S.fog=new T.FogExp2(0x9aaebe,.0018)
S.add(new T.HemisphereLight(0xfffafa,0xb9ada0,1.8))
let sun=new T.DirectionalLight(0xfff6eb,2.1);sun.position.set(6,-5,9);S.add(sun)
async function read(n){
 const r=await fetch('cache/'+n+'.bin')
 if(!r.ok)throw Error('missing geometry '+n)
 return r.arrayBuffer()
}
let frames=await (await fetch('cache/motion.json')).json()
async function add(k){
 let g=new T.BufferGeometry(),p=new T.BufferAttribute(new Float32Array(await read(k+'v')),3)
 g.setIndex(new T.BufferAttribute(new Uint32Array(await read(k+'f')),1));g.setAttribute('position',p)
 let colors=new Uint8Array(await read(k+'c'));g.setAttribute('color',new T.BufferAttribute(Float32Array.from(colors,x=>Math.pow(x/255,2.2)),3))
 g.computeVertexNormals()
 let m=new T.Mesh(g,new T.MeshLambertMaterial({side:T.DoubleSide,vertexColors:true}));m.frustumCulled=false;S.add(m);return g
}
await add('s');const g=await add('d'),p=g.attributes.position
let tm=[],hist=new Map()
async function frame(j){if(!hist.has(j))hist.set(j,new Float32Array(await read(j)));return hist.get(j)}
const last=frames.length-1;for(let N of [window.previewCount||frames.length]){
 hist.clear()
 for(let i=0;i<N;i++){
  let ts=performance.now(),t=i*last/(N-1),j=Math.floor(t),h=Math.min(last,j+1),a=t-j
  hist.delete(j-1)
  let A=await frame(j),B=await frame(h)
  if(A.length!==p.array.length||B.length!==A.length)throw Error('topology mismatch')
  for(let z=0;z<A.length;z++)p.array[z]=A[z]+(B[z]-A[z])*a
  p.needsUpdate=true;g.computeVertexNormals()
  let x=new T.Matrix4().fromArray(frames[j].world),y=new T.Matrix4().fromArray(frames[h].world)
  cam.position.setFromMatrixPosition(x).lerp(new T.Vector3().setFromMatrixPosition(y),a)
  cam.quaternion.setFromRotationMatrix(x).slerp(new T.Quaternion().setFromRotationMatrix(y),a)
  cam.projectionMatrix.fromArray(frames[j].proj.map((v,k)=>v+(frames[h].proj[k]-v)*a))
  cam.projectionMatrixInverse.copy(cam.projectionMatrix).invert()
  R.render(S,cam)
  let body=await new Promise(ok=>R.domElement.toBlob(ok));if(!(await fetch('/save'+i,{method:'POST',body})).ok)throw Error('save failed')
  tm.push(performance.now()-ts);if(i%40==0)console.log(N,i)
 }
}
window.done=tm
