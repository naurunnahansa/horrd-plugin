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
