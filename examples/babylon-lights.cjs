// Run from a folder containing this script and the two Babylon.js packages.
// Only use trusted, self-contained GLBs. The loader can resolve external files.
const fs = require('node:fs')
const crypto = require('node:crypto')
const B = require('babylonjs')
require('babylonjs-loaders')

async function inspect(file) {
  const bytes = fs.readFileSync(file)
  if (bytes.length < 20 || bytes.toString('ascii', 0, 4) !== 'glTF' ||
      bytes.readUInt32LE(4) !== 2 || bytes.readUInt32LE(8) !== bytes.length) {
    throw new Error('Expected a complete binary glTF 2.0 file')
  }
  const doc = JSON.parse(bytes.toString('utf8', 20, 20 + bytes.readUInt32LE(12)))
  if ([...(doc.buffers || []), ...(doc.images || [])].some(entry => entry.uri)) {
    throw new Error('Use a GLB with embedded buffers and images')
  }
  B.Logger.LogLevels = B.Logger.ErrorLogLevel
  const engine = new B.NullEngine()
  try {
    const scene = new B.Scene(engine)
    await B.ImportMeshAsync(new Uint8Array(bytes), scene, {pluginExtension: '.glb'})
    const lights = {}
    for (const light of scene.lights) {
      const type = light.getClassName()
      lights[type] = (lights[type] || 0) + 1
    }
    return {
      babylon: B.Engine.Version,
      sha256: crypto.createHash('sha256').update(bytes).digest('hex'),
      total: scene.lights.length,
      lights
    }
  } finally {
    engine.dispose()
  }
}

if (require.main === module) {
  if (process.argv.length !== 3) {
    console.error('Usage: node babylon-lights.cjs lamp.glb')
    process.exitCode = 2
  } else {
    inspect(process.argv[2]).then(result => console.log(JSON.stringify(result, null, 2)))
      .catch(error => { console.error(error.message); process.exitCode = 1 })
  }
}
module.exports = inspect
