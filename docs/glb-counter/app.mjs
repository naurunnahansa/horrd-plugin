import {inspect} from './count.mjs'
const el=id=>document.getElementById(id),fmt=n=>n.toLocaleString('en-US')
let model,revision=0
function update(){
 const n=el('copies').valueAsNumber
 el('results').hidden=!model||!el('copies').validity.valid
 if(el('results').hidden)return
 el('bytes').textContent=fmt(model.bytes)
 el('faces').textContent=fmt(model.triangles*n)
 el('details').textContent=fmt(model.unique)+' triangles across distinct meshes · '+fmt(model.instances*n)+' mesh nodes · '+fmt(model.primitives*n)+' primitive instances across all copies'
}
el('copies').oninput=update
el('file').onchange=async e=>{
 const token=++revision,file=e.target.files[0]
 model=null
 update()
 el('status').textContent=file?'Reading header…':'Choose a GLB to begin.'
 if(!file)return
 try{
  const info=await inspect(file)
  if(token!==revision)return
  model=info
  el('status').textContent=file.name
 }catch(error){if(token===revision)el('status').textContent=error.message}
 update()
}
function hallway(){
 const n=el('lights').valueAsNumber
 el('total').textContent=fmt(801968+(n?475396:0))+' bytes · '+fmt(22692+7560*n)+' triangles'
 el('qty').textContent=n
}
el('lights').oninput=hallway
hallway()
