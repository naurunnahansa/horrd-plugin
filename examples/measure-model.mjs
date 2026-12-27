import { Box3, HemisphereLight, OrthographicCamera, Scene, Vector2, Vector3 } from 'three'

// Use a fresh, dedicated WebGLRenderer. This renders one frame and resets its counters.
// Input is a detached static GLTFLoader scene. It keeps ownership of its resources.
export function measureModel(renderer, model) {
  if (model.parent) throw new Error('Expected a detached model')
  if (renderer.getRenderTarget() || renderer.shadowMap.enabled || renderer.xr.enabled) {
    throw new Error('Use a dedicated renderer without a render target, shadows or XR')
  }
  const size = renderer.getDrawingBufferSize(new Vector2())
  if (!size.x || size.x !== size.y) throw new Error('Use a square drawing buffer')
  const scene = new Scene()
  scene.add(new HemisphereLight(0xffffff, 0x888888, 2))
  const box = new Box3().setFromObject(model, true)
  const radius = box.getSize(new Vector3()).length() / 2
  if (!(radius > 0 && Number.isFinite(radius))) throw new Error('Expected nonempty geometry')
  const center = box.getCenter(new Vector3())
  const half = 1.05 * radius
  const camera = new OrthographicCamera(-half, half, half, -half, radius, 5 * radius)
  camera.position.set(1, 0.75, 1).setLength(3 * radius).add(center)
  camera.lookAt(center)
  scene.add(model)
  try {
    renderer.info.reset()
    renderer.render(scene, camera)
    const { calls, triangles } = renderer.info.render
    return { calls, triangles }
  } finally {
    scene.remove(model)
  }
}
