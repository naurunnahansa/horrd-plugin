const rows = [...document.querySelectorAll('tbody tr')].map(tr => {
  const a = tr.querySelector('a')
  return {tr, input:tr.querySelector('input'), name:a.textContent, page:a.href,
    id:a.pathname.split('/').pop(), bytes:+tr.dataset.bytes, triangles:+tr.dataset.tri,
    keywords:tr.querySelector('th').innerText.toLowerCase()+' '+a.pathname}
})
const search = document.querySelector('[type=search]')
const only = document.querySelector('[type=checkbox]')
const save = document.querySelector('#save')
const fmt = n => n.toLocaleString('en-US')
const sets = {
  market:{'city-h025':1,'city-h031':1,'city-h418':1},
  cafe:{'home-502':2,'home-521':1,'home-045':2,'lighting-p01':1},
  clinic:{'city-h002':6,'city-h105':1,'city-h003':1,'lighting-p01':2},
  empty:{}
}
function refresh(){
  const items = []
  let bytes=0, triangles=0, copies=0, shown=0, invalid=false
  const query=search.value.trim().toLowerCase()
  for(const row of rows){
    const {input,tr,id,name,page}=row, count=input.valueAsNumber
    const ok=input.validity.valid
    invalid ||= !ok
    tr.hidden=ok && (only.checked && !count || !row.keywords.includes(query))
    if(!tr.hidden) shown++
    tr.classList.toggle('chosen',ok && count>0)
    if(!ok || !count) continue
    items.push({id,name,page,copies:count,glbBytes:row.bytes,trianglesPerCopy:row.triangles})
    copies+=count
    bytes+=row.bytes
    triangles+=row.triangles*count
  }
  save.disabled=invalid || !items.length
  document.querySelector('#shown').textContent=shown+' of '+rows.length+' shown'
  document.querySelector('output').textContent=invalid?'Enter whole numbers from 0 to 999 in the highlighted rows.':
    fmt(items.length)+(items.length===1?' GLB':' GLBs')+' · '+fmt(copies)+(copies===1?' copy':' copies')+
    ' · '+fmt(bytes)+' bytes · '+fmt(triangles)+' scene triangles'
  return {revision:'d7fe3169',uniqueGlbBytes:bytes,sceneTriangles:triangles,copies,items}
}
function loadPreset(key){
  search.value=''
  only.checked=false
  for(const row of rows) row.input.value=sets[key][row.id.split('-').slice(1,3).join('-')]??0
  refresh()
}
for(const button of document.querySelectorAll('[data-set]')) button.onclick=()=>loadPreset(button.dataset.set)
for(const input of document.querySelectorAll('input:not(#fruit-count)')) input.oninput=refresh
save.onclick=()=>{
  const data=refresh()
  if(save.disabled)return
  const a=document.createElement('a')
  a.href=URL.createObjectURL(new Blob([JSON.stringify(data,null,2)],{type:'application/json'}))
  a.download='horrd-scene.json'
  a.click()
  setTimeout(()=>URL.revokeObjectURL(a.href),30000)
}
loadPreset('market')

const fruit = document.getElementById('fruit-count')
if (fruit) {
  fruit.disabled = false
  fruit.oninput = () => {
    const n = fruit.valueAsNumber
    const triangles = 20348 + n * 84880
    const left = 350000 - triangles
    document.getElementById('fruit-cost').textContent =
      n + (n === 1 ? ' orange' : ' oranges') + ' and one crate · ' +
      fmt(triangles) + ' triangles · ' + fmt(Math.abs(left)) +
      (left < 0 ? ' over budget' : ' remaining')
  }
  fruit.oninput()
}
