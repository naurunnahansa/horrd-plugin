import { build } from 'vite'
import { readFile, rename } from 'node:fs/promises'
import { resolve } from 'node:path'

const source = await readFile('fetch-chair.mjs', 'utf8')
const url = source.match(/const url = '(https:\/\/horrd\.com\/assets\/files\/[a-z0-9-]+\.glb)'/)[1]
const outDir = resolve('../../docs/react-three-fiber')
await build({
  base: './', publicDir: false, configFile: false,
  define: { 'import.meta.env.VITE_CHAIR_URL': JSON.stringify(url) },
  build: { outDir, emptyOutDir: false, license: { fileName: 'licenses.md' },
    rolldownOptions: { input: resolve('demo.html') } }
})
await rename(resolve(outDir, 'demo.html'), resolve(outDir, 'index.html'))
