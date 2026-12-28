import { Box3, Vector3 } from 'three'

// Use a detached GLTFLoader scene with its original scale and upright rotation.
export function placeOnGround(scene, x, z, groundY = 0) {
  if (scene.parent) throw new Error('Place the detached scene before adding it to a parent')
  if (![x,z,groundY].every(Number.isFinite)) throw new RangeError('Expected finite coordinates')
  const box = new Box3().setFromObject(scene, true)
  if (box.isEmpty()) throw new Error('No geometry to position')
  const center = box.getCenter(new Vector3())
  scene.position.add(new Vector3(x - center.x, groundY - box.min.y, z - center.z))
  scene.updateMatrixWorld(true)
  return box.getSize(new Vector3())
}

// Align the top centre of one named mount to a point in an untransformed scene.
// Use a detached static GLTFLoader scene in metres, with Y pointing up.
export function hangFromMount(scene, name, x, ceilingY, z) {
  if (scene.parent) throw new Error('Place the detached scene before adding it to a parent')
  if (![x,ceilingY,z].every(Number.isFinite)) throw new RangeError('Expected finite coordinates')
  const mounts = []
  scene.traverse(node => { if (node.isMesh && node.name === name) mounts.push(node) })
  if (!name || mounts.length !== 1) throw new Error('Expected exactly one named mount mesh')
  scene.updateMatrixWorld(true)
  const box = new Box3().setFromObject(scene, true)
  const mount = new Box3().setFromObject(mounts[0], true)
  if (mount.isEmpty() || box.max.y - mount.max.y > 1e-5) throw new Error('Mount must reach the top')
  const anchor = mount.getCenter(new Vector3())
  anchor.y = mount.max.y
  const delta = new Vector3(x, ceilingY, z).sub(anchor)
  scene.position.add(delta)
  scene.updateMatrixWorld(true)
  return box.translate(delta)
}
