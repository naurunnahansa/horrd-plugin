import {inspect} from './count.mjs?v=3'
const el=id=>document.getElementById(id),fmt=n=>n.toLocaleString('en-US')
let model,revision=0,other,otherRevision=0
function delta(a,b,unit){
 if(a===b)return 'No change'
 const pct=a?Math.abs(b-a)*100/a:0
 const amount=a?' ('+(pct<0.1?'<0.1':pct.toFixed(1))+'%)':''
 return fmt(Math.abs(b-a))+' '+unit+(b<a?' saved':' added')+amount
}
function imageShare(m){
 if(m.imageBytes===null)return 'Image breakdown unavailable for this layout.'
 if(!m.imageBytes)return 'No embedded image ranges declared.'
 return fmt(m.imageBytes)+' bytes in images ('+(m.imageBytes/m.bytes*100).toFixed(1)+'% of file) · '+fmt(m.bytes-m.imageBytes)+' other bytes'
}
function update(){
 const n=el('copies').valueAsNumber
 el('results').hidden=!model||!el('copies').validity.valid
 el('compare').hidden=!other||el('results').hidden
 if(el('results').hidden)return
 el('images').textContent=imageShare(model)
 if(other){
  el('newImages').textContent=imageShare(other)
  el('newFaces').textContent=fmt(other.triangles*n)+' triangles'
  el('newBytes').textContent=fmt(other.bytes)+' bytes'
  el('faceChange').textContent=delta(model.triangles*n,other.triangles*n,'triangles')
  el('byteChange').textContent=delta(model.bytes,other.bytes,'bytes')
 }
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
  const info=await inspect(file,true)
  if(token!==revision)return
  model=info
  el('status').textContent=file.name
 }catch(error){if(token===revision)el('status').textContent=error.message}
 update()
}
async function compare(){
 const token=++otherRevision,file=el('other').files[0]
 other=null
 el('clear').hidden=!file
 el('otherStatus').textContent=file?'Reading comparison…':''
 update()
 if(!file)return
 try{
  const info=await inspect(file,true)
  if(token!==otherRevision)return
  other=info
  el('otherStatus').textContent='Comparison · '+file.name
 }catch(error){if(token===otherRevision)el('otherStatus').textContent=error.message}
 update()
}
el('other').onchange=compare
el('clear').onclick=()=>{el('other').value='';compare();el('other').focus()}
function hallway(){
 const n=el('lights').valueAsNumber
 el('total').textContent=fmt(801968+(n?475396:0))+' bytes · '+fmt(22692+7560*n)+' triangles'
 el('qty').textContent=n
}
el('lights').oninput=hallway
hallway()
