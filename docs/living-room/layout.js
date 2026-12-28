'use strict'
const el=id=>document.getElementById(id)
const form=document.querySelector('form')
const all=[...document.querySelectorAll('#library article')].map(card=>{
 const {key,w,d,bytes,role}=card.dataset
 const link=card.querySelector('a')
 return {key,w:+w,d:+d,bytes:+bytes,role,link,name:link.textContent}
})
const combos=[]
for(const a of all.filter(x=>x.role==='sofa')){
 for(const b of all.filter(x=>x.role==='table'))combos.push({a,b,width:Math.max(a.w,b.w),depth:a.d+b.d,bytes:a.bytes+b.bytes})
}
combos.sort((x,y)=>x.bytes-y.bytes)
for(const m of all)el(m.role==='sofa'?'s':'t').add(new Option(m.name,m.key))
const mb=n=>(n/1e6).toFixed(2)+' MB'
function checkRugs(width,depth,table){
 const result=el('rug-result')
 result.hidden=!table
 let n=0
 for(const item of el('rugs').children){
  const w=Number(item.dataset.w),d=Number(item.dataset.d)
  const fits=(x,y)=>x>=table.w&&x<=width&&y>=table.d&&y<=depth
  const label=!table?'':fits(w,d)?'Fits':fits(d,w)?'Fits after a 90° turn':''
  item.querySelector('strong').textContent=label
  if(label)n++
 }
 result.textContent=table?n+' of 9 rug bounds fit. Maximum centred size '+width+' × '+depth+' mm.':''
}
function render(){
 const valid=form.checkValidity()
 for(const id of ['share','picks','plan','count'])el(id).hidden=!valid
 el('plan').closest('figure').hidden=!valid
 el('pairs').replaceChildren()
 if(!valid){
  checkRugs(0,0,null)
  el('result').textContent='Use whole mm up to 50,000. Width and depth must be positive. A zero gap is allowed.'
  return
 }
 const [w,d,g]=['w','d','g'].map(k=>el(k).valueAsNumber)
 const choice=combos.find(c=>c.a.key===el('s').value && c.b.key===el('t').value)
 const {a,b,width,depth,bytes}=choice
 const length=depth+g
 const diff=x=>Math.abs(x)+' mm '+(x<0?'over':'spare')
 const over=width>w||length>d
 // Equal overhang in front and behind, limited by the nearer edge.
 checkRugs(w,b.d+2*Math.min(g,d-length),over?null:b)
 el('result').dataset.over=over
 el('result').textContent=(over?'Too large':'Fits')+' · '+mb(bytes)+' combined. Width '+diff(w-width)+', depth '+diff(d-length)+'.'
 el('picks').replaceChildren(a.link.cloneNode(true),b.link.cloneNode(true))
 el('share').href='#'+new URLSearchParams({s:a.key,t:b.key,w,d,g})
 const maxW=Math.max(w,width),maxD=Math.max(d,length),pad=Math.max(maxW,maxD)*0.05
 const svg=el('plan')
 svg.setAttribute('viewBox',[-pad,-pad,maxW+2*pad,maxD+2*pad].join(' '))
 svg.replaceChildren()
 function box(x,y,z,color){
  const rect=document.createElementNS('http://www.w3.org/2000/svg','rect')
  for(const [key,value] of Object.entries({x:(maxW-x)/2,y:z,width:x,height:y,fill:color}))rect.setAttribute(key,value)
  svg.append(rect)
  return rect
 }
 box(a.w,a.d,0,'#256455')
 box(b.w,b.d,a.d+g,'#bb603c')
 const outline=box(w,d,0,'none')
 outline.setAttribute('stroke','#142823')
 outline.setAttribute('stroke-width',pad/4)
 outline.setAttribute('stroke-dasharray',pad/2)
 const matches=combos.filter(c=>c.width<=w&&c.depth+g<=d)
 el('count').textContent=matches.length?matches.length+' of 80 pairs fit · smallest files first':'No pair fits. Increase the space or reduce the gap.'
 for(const c of matches){
  const button=document.createElement('button')
  button.textContent=mb(c.bytes)+' · '+c.a.name+' + '+c.b.name
  button.onclick=()=>{
   el('s').value=c.a.key
   el('t').value=c.b.key
   render()
   el('s').focus({preventScroll:true})
   el('tool').scrollIntoView()
  }
  el('pairs').append(button)
 }
}
function restore(){
 const p=new URLSearchParams(location.hash.slice(1))
 for(const [key,defaultKey] of [['s','149'],['t','folio']]){
  el(key).value=p.get(key)||defaultKey
  if(!el(key).value)el(key).value=defaultKey
 }
 for(const key of ['w','d','g']){
  const raw=p.get(key)
  el(key).value=/^\d{1,5}$/.test(raw)?raw:el(key).defaultValue
  if(!el(key).validity.valid)el(key).value=el(key).defaultValue
 }
 render()
}
form.onsubmit=e=>e.preventDefault()
form.oninput=render
window.addEventListener('hashchange',restore)
el('tool').hidden=false
restore()
