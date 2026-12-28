import test from 'node:test'
import assert from 'node:assert/strict'
import {catalog,lookup,server} from './three-ws-catalog.mjs'
const id='universal-test-cc0'
const model={id,name:'Reading lamp',category:'Desk lights',group:'Office',license:'CC0-1.0',
  page:'https://horrd.com/asset/'+id,preview:'https://horrd.com/models/images/'+id+'.webp',
  glb:{url:'https://horrd.com/assets/files/'+id+'-model.glb',bytes:5,sha256:'a'.repeat(64)}}
const rows=(...models)=>catalog({provider:'horrd',license:'CC0-1.0',models})
test('only Horrd CC0 models with matching public paths qualify',()=>{
 for(const patch of [{id:'../escape'},{name:'bad\nname'},{license:'CC-BY'},{preview:'https://example.com/a'},
   {glb:{...model.glb,url:'https://example.com/a'}}])assert.throws(()=>rows({...model,...patch}))
 assert.throws(()=>rows(model,model))
})
test('search, detail and bounded paging',()=>{
 const query=s=>lookup(rows(model),new URLSearchParams(s))
 assert.equal(query('q=reading+lamp&category=desk-lights&tag=office')[1].matched,1)
 assert.equal(query('q=reading+chair')[1].matched,0)
 assert.equal(query('kind=animation')[1].matched,0)
 assert.equal(query('offset=1')[1].items.length,0)
 assert.equal(query('limit=51')[0],400)
 assert.equal(query('id=bad')[0],404)
 const [,view]=query('id=object:'+id)
 assert.equal(view.links.preview,model.page)
 for(const key of view.frameworks)assert(view.snippets[key].code.includes(model.glb.url))
})
test('read-only loopback endpoint returns metadata without fetching files',async t=>{
 const s=server(rows(model))
 await new Promise(ok=>s.listen(0,'127.0.0.1',ok))
 t.after(()=>s.close())
 const url='http://127.0.0.1:'+s.address().port+'/api/catalog'
 assert.equal((await (await fetch(url)).json()).matched,1)
 assert.equal((await fetch(url,{method:'POST'})).status,405)
 assert.equal((await fetch(url+'/bad')).status,404)
})
