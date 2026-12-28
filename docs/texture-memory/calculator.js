// JPEG bytes in the order diffuse, AO, displacement, roughness, normal.
const files = [
  [574381,269071,172991,211093,295279],
  [2043756,1052369,478534,788257,1160617],
  [6544897,5033981,1375034,2849392,4489686],
  [18417496,20011881,4023650,8986849,16137738]
]
const cap = document.querySelector('#cap')
const maps = [...document.querySelectorAll('fieldset input')]
function update(){
  const selected = maps.map(input=>input.checked)
  const gray = Number(document.querySelector('#layout').value)
  const stride = [4,gray,gray,gray,4].reduce((n,b,i)=>n+(selected[i]?b:0),0)
  const mipmaps = document.querySelector('#mips').checked
  const valid = Number.isFinite(cap.valueAsNumber) && cap.validity.valid
  let best
  for (const [i,row] of [...document.querySelectorAll('tbody tr')].entries()){
    const source = files[i].reduce((n,b,j)=>n+(selected[j]?b:0),0)
    const side = 1024 * 2**i
    let pixels = side*side
    if(mipmaps) for(let w=side/2;w>=1;w/=2) pixels+=w*w
    const mib = pixels*stride/1048576
    const fits = mib<=cap.valueAsNumber
    row.classList.remove('best')
    row.cells[1].textContent=(source/1e6).toFixed(2)
    row.cells[2].textContent=mib.toFixed(2)
    row.cells[3].textContent=!valid||!stride?'—':fits?'Yes':'No'
    if(valid && stride && fits) best=row
  }
  best?.classList.add('best')
  document.querySelector('output').textContent=!valid?'Enter a budget from 0 to 100,000 MiB.':
    !stride?'Choose at least one map.':best?
    best.cells[0].textContent+' fits at '+best.cells[2].textContent+' MiB.':'Even 1K exceeds this budget.'
}
document.addEventListener('input',update)
update()
