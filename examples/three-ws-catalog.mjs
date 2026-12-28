// Local read-only adapter for the --api option in @three-ws/assets.
import {createServer} from 'node:http'
import {readFile} from 'node:fs/promises'
import {pathToFileURL} from 'node:url'

const origin='https://horrd.com'
const words=text=>text.toLowerCase().match(/[a-z0-9]+/g)||[]
const clean=s=>typeof s==='string'&&s.trim()&&!/[\x00-\x1f\x7f-\x9f]/.test(s)
export function catalog(data){
  if(data.provider!=='horrd'||data.license!=='CC0-1.0'||!Array.isArray(data.models))
    throw Error('Expected a Horrd CC0 model manifest')
  const entries=new Map()
  for(const m of data.models){
    const key=m?.id
    if(typeof key!=='string'||!/^universal-[a-z0-9-]{1,100}-cc0$/.test(key)||
       m.license!=='CC0-1.0'||![m.name,m.category,m.group].every(clean)||
       m.page!==origin+'/asset/'+key||m.preview!==origin+'/models/images/'+key+'.webp'||
       m.glb?.url!==origin+'/assets/files/'+key+'-model.glb'||
       !Number.isSafeInteger(m.glb.bytes)||m.glb.bytes<=0||!/^[a-f0-9]{64}$/.test(m.glb.sha256))continue
    const id='object:'+key
    if(entries.has(id))throw Error('Duplicate model ID')
    const category=words(m.category).join('-')
    const tags=[...new Set(words(m.name+' '+m.group+' '+m.category))]
    entries.set(id,{id,kind:'object',name:key,title:m.name,license:m.license,format:'glb',
      url:m.glb.url,thumb:m.preview,page:m.page,bytes:m.glb.bytes,sha256:m.glb.sha256,category,tags})
  }
  if(!entries.size)throw Error('No eligible models')
  return [...entries.values()]
}

export function lookup(items,params){
  if(params.has('id')){
    const item=items.find(x=>x.id===params.get('id'))
    if(!item)return [404,{message:'Unknown model ID'}]
    const frameworks=['three','model-viewer']
    const code="import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js'\n"+
      "const { scene: model } = await new GLTFLoader().loadAsync('"+item.url+"')\nscene.add(model)"
    return [200,{item,links:{preview:item.page},frameworks,snippets:{
      three:{code,notes:['Use an existing Three.js scene in an ES module.']},
      'model-viewer':{code:'<model-viewer src="'+item.url+'" camera-controls></model-viewer>',
        notes:['Register the model-viewer component first.']}
    }}]
  }
  const limit=Number(params.get('limit')??12),offset=Number(params.get('offset')??0)
  if(!Number.isInteger(limit)||limit<1||limit>50||!Number.isSafeInteger(offset)||offset<0)
    return [400,{message:'Use a limit of 1–50 and a nonnegative offset.'}]
  const terms=words(params.get('q')||'')
  const tag=params.get('tag')?.toLowerCase()
  const matches=items.filter(x=>(!params.has('kind')||params.get('kind')===x.kind)&&
    (!params.has('category')||params.get('category')===x.category)&&(!tag||x.tags.includes(tag))&&
    terms.every(t=>x.tags.includes(t)))
  return [200,{items:matches.slice(offset,offset+limit),matched:matches.length,total:items.length,
    next_offset:offset+limit<matches.length?offset+limit:null,relaxed:false}]
}

export function server(items){
  return createServer((req,res)=>{
    const send=(status,data)=>res.writeHead(status,{'Content-Type':'application/json','Cache-Control':'no-store'}).end(JSON.stringify(data))
    if(req.method!=='GET')return send(405,{message:'GET only'})
    if(req.headers.host!=='127.0.0.1:'+req.socket.localPort)return send(403,{message:'Use the loopback address'})
    if(req.url.split('?')[0]!=='/api/catalog')return send(404,{message:'Unknown route'})
    send(...lookup(items,new URLSearchParams(req.url.split('?').slice(1).join('?'))))
  })
}
if(process.argv[1]&&import.meta.url===pathToFileURL(process.argv[1]).href){
  const file=process.argv[2]
  if(!file)throw Error('Pass a local models.json path')
  const items=catalog(JSON.parse(await readFile(file,'utf8')))
  server(items).listen(49382,'127.0.0.1',()=>console.log(items.length+' models at http://127.0.0.1:49382'))
}
