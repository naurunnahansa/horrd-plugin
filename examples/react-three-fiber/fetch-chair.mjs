import { createHash } from 'node:crypto'
import { mkdir, writeFile } from 'node:fs/promises'

const url = 'https://horrd.com/assets/files/universal-city-h002-stackable-guest-chair-cc0-model.glb'
const response = await fetch(url, { redirect: 'error' })
if (!response.ok) throw new Error('Chair download failed with HTTP ' + response.status)
const bytes = Buffer.from(await response.arrayBuffer())
if (createHash('sha256').update(bytes).digest('hex') !== '52f6b376aaca862ef772051cb2eeec156c93fe4699fea5fd9dd61296dd4f0a78') {
  throw new Error('Unexpected file. Check the listing for a newer revision.')
}
await mkdir('public', { recursive: true })
await writeFile('public/guest-chair.glb', bytes, { flag: 'wx' })
console.log('Verified guest chair saved to public/guest-chair.glb')
