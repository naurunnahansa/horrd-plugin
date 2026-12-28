import {inspect} from '../docs/glb-counter/count.mjs'
import test from 'node:test'
import assert from 'node:assert/strict'
function fixture(mode=4,patch={}){
 const json=JSON.stringify({asset:{version:'2.0'},scenes:[{nodes:[0,1]}],nodes:[{mesh:0},{mesh:0}],meshes:[{primitives:[{indices:0,mode},{attributes:{POSITION:1}}]}],accessors:[{count:6},{count:3}],...patch})
 const body=json.padEnd(Math.ceil(json.length/4)*4)
 const header=new Uint32Array([0x46546c67,2,20+body.length,body.length,0x4e4f534a])
 return new Blob([header,body])
}
test('counts indexed and unindexed faces and reused mesh nodes',async()=>{
 for(const [mode,n] of [[0,1],[1,1],[4,3],[5,5],[6,5]]){
  const file=fixture(mode)
  assert.deepEqual(await inspect(file),{bytes:file.size,triangles:2*n,unique:n,instances:2,primitives:4})
 }
})
test('rejects bad headers, cyclic nodes and unsupported instances',async()=>{
 for(const file of [new Blob(['oops']),fixture(7),fixture(4,{nodes:[{children:[0]},{mesh:0}]}),fixture(4,{nodes:[{extensions:{EXT_mesh_gpu_instancing:{}}},{mesh:0}]})])
  await assert.rejects(inspect(file))
})
import {embeddedBytes} from '../docs/glb-counter/count.mjs'
test('image bytes merge shared and overlapping ranges but leave gaps alone',()=>{
 const d={images:[1,2,0,0].map(bufferView=>({bufferView})),buffers:[{byteLength:100}],bufferViews:[{buffer:0,byteLength:10},{buffer:0,byteOffset:8,byteLength:12},{buffer:0,byteOffset:80,byteLength:5}]}
 assert.equal(embeddedBytes(d,100),25)
 assert.equal(embeddedBytes(d,99),null)
 assert.equal(embeddedBytes({},0),0)
 for(const patch of [{images:[{uri:'data:image/png,...'}]},{images:[{uri:'https://example.com'}]},{images:[null]},{buffers:[{byteLength:84}]},{buffers:[{uri:'a',byteLength:100}]},{images:[{bufferView:3}]}])assert.equal(embeddedBytes({...d,...patch},100),null)
})
