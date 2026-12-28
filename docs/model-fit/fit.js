const el=id=>document.getElementById(id)
const form=el('space'),{w,d,h,q,turn}=form.elements
const fields=[w,d,h,q]
const mm=n=>Math.round(n*100)
const fmt=values=>values.map(n=>n/100).join(' × ')
let rows,matches,shown
function next(){
 for(const {name,id,size,rotated,spare} of matches.slice(shown,shown+24)){
  const card=document.createElement('article'),link=document.createElement('a'),note=document.createElement('small')
  link.href='https://horrd.com/asset/'+id
  link.textContent=name
  note.textContent='Spare '+fmt(spare)+' mm'
  card.append(link,fmt(size)+' mm · '+(rotated?'Turn 90°':'As supplied'),note)
  el('list').append(card)
 }
 shown+=24
 el('more').hidden=shown>=matches.length
}
// Match whole fixture searches without including accessories like a tub screen.
function matchesName(name,words){
 const lower=name.toLowerCase()
 const term=words.join(' ')
 if(/^(?:bath|bathtub|bath tub|tub)s?$/.test(term))return lower.endsWith(' tub')
 if(/^toilets?$/.test(term))return /\btoilet(?: closed lid)?$/.test(lower)
 if(/^bathroom sinks?$/.test(term))return /^(?:pedestal sink|wall hung sink|oval porcelain vessel sink|floating oak drawer vanity with sink|round fluted marble basin)$/.test(lower)
 return words.every(word=>lower.includes(word))
}
function update(){
 if(!rows)return
 el('list').replaceChildren()
 el('share').hidden=el('more').hidden=true
 if(!form.checkValidity()){
  el('status').textContent='Enter three positive measurements in mm with up to two decimal places.'
  return
 }
 const limit=[w,d,h].map(input=>mm(input.valueAsNumber))
 const words=q.value.trim().toLowerCase().split(/\s+/)
 matches=[]
 for(const [name,id,x,y,z] of rows){
  if(!matchesName(name,words))continue
  for(const rotated of turn.checked?[false,true]:[false]){
   const size=(rotated?[y,x,z]:[x,y,z]).map(mm)
   const spare=limit.map((n,i)=>n-size[i])
   if(spare.some(n=>n<0))continue
   matches.push({name,id,size,rotated,spare})
   break
  }
 }
 matches.sort((a,b)=>b.size[0]*b.size[1]-a.size[0]*a.size[1])
 shown=0
 next()
 el('status').textContent=matches.length+' of '+rows.length.toLocaleString('en-US')+' models fit your filters.'+(matches.length?'':' Try a shorter name or more space.')
 el('share').href='#'+new URLSearchParams(new FormData(form))
 el('share').hidden=false
}
function restore(){
 const params=new URLSearchParams(location.hash.slice(1))
 form.reset()
 if(params.has('w')){
  for(const field of fields)field.value=(params.get(field.name)||'').slice(0,90)
  turn.checked=params.has('turn')
 }
 update()
}
form.oninput=update
form.onsubmit=e=>e.preventDefault()
el('more').onclick=next
for(const button of form.querySelectorAll('button'))button.onclick=()=>{
 const values=button.dataset.preset.split(',')
 fields.forEach((field,i)=>field.value=values[i])
 turn.checked=true
 update()
}
window.onhashchange=restore
try{
 const response=await fetch('models.json')
 if(!response.ok)throw Error()
 rows=await response.json()
 restore()
}catch{
 el('status').textContent='Measurements unavailable. Reload or visit the Horrd catalog above.'
}
