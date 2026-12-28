const el = selector => document.querySelector(selector)
const fmt = n => n.toLocaleString('en-US')
const data = {bed:['Stand','Bed','Stand'],sofa:['Light','Sofa','Light'],desk:['Desk','Bookcase']}
function update(){
  const key=el('#room').value
  const wall=el('#wall').valueAsNumber, gap=el('#gap').valueAsNumber
  const output=el('output'), diagram=el('svg'), centres=el('#centres')
  diagram.replaceChildren()
  centres.textContent=''
  diagram.style.display='none'
  output.className='warn'
  if(el('input:invalid')){
    output.textContent='Enter whole millimetres. Wall width can be 1–20,000 and gap 0–2,000.'
    return
  }
  const widths=Array.from(document.querySelectorAll('#'+key+' [data-mm]'),a=>Number(a.dataset.mm))
  if(key!=='desk')widths.push(widths[0])
  const span=widths.reduce((a,b)=>a+b)+gap*(widths.length-1)
  const margin=(wall-span)/2
  const scale=760/Math.max(wall,span)
  const start=400-wall*scale/2
  diagram.style.display='block'
  const draw=(tag,attrs,label='')=>{
    const shape=document.createElementNS('http://www.w3.org/2000/svg',tag)
    for(const [k,v] of Object.entries(attrs))shape.setAttribute(k,v)
    shape.textContent=label
    diagram.append(shape)
  }
  draw('rect',{x:start,y:5,width:wall*scale,height:130,fill:'#fffdf8'})
  let left=margin
  const values=widths.map((width,i)=>{
    const name=data[key][i], centre=left+width/2
    const x=start+left*scale, w=width*scale
    draw('rect',{x,y:34,width:w,height:76,rx:4,stroke:'#fffdf8',fill:i===1?'#19483e':'#84603a'})
    if(w>=name.length*13+8)draw('text',{x:x+w/2,y:80,fill:'white','font-size':22,'text-anchor':'middle'},name)
    left+=width+gap
    return name+' '+fmt(centre)+' mm'
  })
  for(const x of [start,start+wall*scale])draw('line',{x1:x,x2:x,y1:4,y2:137,stroke:margin<0?'#bd3924':'#17332f','stroke-width':3})
  output.className=margin<0?'warn':''
  output.textContent=fmt(span)+' mm wide · '+(margin<0?fmt(-margin*2)+' mm too wide':fmt(margin)+' mm free at each end')
  centres.textContent=margin<0?'Increase the wall width or reduce the gap.':values.join(' · ')
}
el('#tool').hidden=false
for(const field of document.querySelectorAll('#tool input,#tool select'))field.addEventListener('input',update)
update()
