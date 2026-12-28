// Run node examples/build-fit.mjs <local copy of https://horrd.com/models/models.json>
import {readFileSync,writeFileSync} from 'node:fs'
import assert from 'node:assert/strict'
const {models}=JSON.parse(readFileSync(process.argv[2]))
const seen=new Set()
const rows=models.map(({id,name,page,license,glb:{bytes},triangles,measurementsMm:{width,depth,height}})=>{
 assert(/^[a-z0-9-]+$/.test(id)&&!seen.has(id)&&page==='https://horrd.com/asset/'+id)
 assert(license==='CC0-1.0'&&name&&[width,depth,height].every(v=>Number.isFinite(v)&&v>0))
 assert([bytes,triangles].every(v=>Number.isSafeInteger(v)&&v>0))
 seen.add(id)
 return [name,id,width,depth,height,bytes,triangles]
})
writeFileSync(new URL('../docs/model-fit/models.json',import.meta.url),JSON.stringify(rows))
