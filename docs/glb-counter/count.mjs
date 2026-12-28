// Read only the JSON header. No buffers, images or external URLs are loaded.
export async function inspect(file,includeImages=false){
 const check=(ok,message='Invalid GLB structure.')=>{if(!ok)throw Error(message)}
 check(file.size>=20,'Choose a binary glTF 2.0 file (.glb).')
 const head=new DataView(await file.slice(0,20).arrayBuffer())
 const word=i=>head.getUint32(i,true)
 check(word(0)===0x46546c67&&word(4)===2&&word(8)===file.size&&word(16)===0x4e4f534a,'Expected a complete GLB 2.0 file.')
 const length=word(12)
 check(length%4===0&&length<=file.size-20)
 check(length<=8388608,'The JSON header exceeds 8 MiB.')
 let data
 try{data=JSON.parse(await file.slice(20,20+length).text())}catch{throw Error('Unreadable GLB JSON.')}
 check(data?.asset?.version==='2.0')
 const get=(list,i)=>{check(Array.isArray(list)&&Number.isInteger(i)&&i>=0&&i<list.length&&list[i]);return list[i]}
 check(data.scene!==undefined||data.scenes?.length===1,'Choose a GLB with one scene or a default scene.')
 const roots=get(data.scenes,data.scene??0).nodes
 check(Array.isArray(roots)&&roots.length,'No nodes in the selected scene.')
 const stack=roots.slice(),seen=new Set(),meshes=new Map()
 let triangles=0,instances=0,primitives=0,unique=0
 while(stack.length){
  const id=stack.pop(),node=get(data.nodes,id)
  check(!seen.has(id),'Repeated or cyclic node in the scene.')
  seen.add(id)
  check(!node.extensions?.EXT_mesh_gpu_instancing&&!node.extensions?.MSFT_lod,'GPU instancing and LOD extensions are unsupported.')
  if(node.children!==undefined){
   check(Array.isArray(node.children))
   for(const child of node.children)stack.push(child)
  }
  if(node.mesh===undefined)continue
  if(!meshes.has(node.mesh)){
   const parts=get(data.meshes,node.mesh).primitives
   check(Array.isArray(parts)&&parts.length)
   let count=0
   for(const p of parts){
    const mode=p.mode??4
    check(Number.isInteger(mode)&&mode>=0&&mode<=6)
    if(mode<4)continue
    const n=get(data.accessors,p.indices??p.attributes?.POSITION).count
    check(Number.isSafeInteger(n)&&n>=3)
    if(mode===4)check(n%3===0)
    count+=mode===4?n/3:n-2
   }
   meshes.set(node.mesh,count)
   unique+=count
  }
  triangles+=meshes.get(node.mesh)
  primitives+=data.meshes[node.mesh].primitives.length
  instances++
 }
 check(instances>0,'No mesh nodes in this scene.')
 check(Number.isSafeInteger(triangles*999),'Triangle count exceeds the supported range.')
 return {bytes:file.size,triangles,instances,primitives,unique,...(includeImages?{imageBytes:embeddedBytes(data,file.size-20-length-8)}:{})}
}

// Measure the union of declared image ranges in buffer zero, once per file.
// Give no estimate for URI images, extension storage or inconsistent bounds.
export function embeddedBytes(data,capacity){
 if(data.images===undefined)return 0
 if(!Array.isArray(data.images))return null
 const ranges=[]
 for(const image of data.images){
  const i=image?.bufferView
  if(!Number.isSafeInteger(i)||i<0||image.uri!==undefined||!Array.isArray(data.bufferViews))return null
  const view=data.bufferViews[i],buffer=data.buffers?.[0]
  if(view?.buffer!==0||view.extensions||!buffer||buffer.uri!==undefined)return null
  const {byteOffset:start=0,byteLength:size}=view
  if(![start,size,buffer.byteLength,capacity].every(Number.isSafeInteger)||start<0||size<1||
     start+size>buffer.byteLength||buffer.byteLength>capacity)return null
  ranges.push([start,start+size])
 }
 let total=0,end=0
 for(const [a,b] of ranges.sort((x,y)=>x[0]-y[0])){
  total+=Math.max(0,b-Math.max(a,end))
  end=Math.max(end,b)
 }
 return total
}
