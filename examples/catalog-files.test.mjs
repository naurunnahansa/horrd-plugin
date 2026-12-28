import {test} from 'node:test'
import assert from 'node:assert/strict'
import {catalogCard, fileOptions} from './catalog-files.mjs'

const row = {id:'wood', license:'CC0-1.0', files:{Preview:{path:'https://example.org/wood.png?width=256'}}}
test('preserve absolute thumbnails and resolve GLBs relative to assets', () => {
  const card = catalogCard(row)
  assert.equal(card.preview, row.files.Preview.path)
  assert.equal(card.glb, null)
  assert.equal(card.page, 'https://horrd.com/asset/wood')
  const local = catalogCard({...row, files:{GLB:{path:'files/seat.glb'}, Preview:{path:'files/seat.png'}}})
  assert.equal(local.glb, 'https://horrd.com/assets/files/seat.glb')
  assert.equal(local.preview, 'https://horrd.com/assets/files/seat.png')
})

test('one metadata request lists resolution choices without fetching files', async () => {
  const url = 'https://horrd.com/v1/download/wood/1K'
  const calls = []
  const items = await fileOptions(row.id, async path => {
    calls.push(path)
    return {ok:true,json:async()=>({...row,files:{
      Preview:{url:'https://horrd.com/assets/files/preview.png'},
      '1K ZIP':{url,sourceBytes:42}, '2K ZIP':{}, '4K ZIP':{url:'https://example.org/4k'}
    }})}
  })
  assert.deepEqual(calls, ['https://horrd.com/v1/assets/wood'])
  assert.deepEqual(items, [{format:'1K ZIP',url,bytes:null,sourceBytes:42}])
})

test('reject invalid IDs, mismatched or unavailable items and license changes', async () => {
  const mock = item => async()=>({ok:true,json:async()=>item})
  await assert.rejects(fileOptions('../', mock(row)), /Invalid/)
  await assert.rejects(fileOptions('wood', mock({...row,id:'seat'})), /Unexpected/)
  await assert.rejects(fileOptions('wood', mock({...row,license:'CC-BY'})), /CC0/)
  await assert.rejects(fileOptions('wood', async()=>({ok:false,status:404})), /404/)
  assert.deepEqual(await fileOptions('wood', mock(row)), [])
})
