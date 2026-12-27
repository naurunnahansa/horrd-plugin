import test from 'node:test'
import assert from 'node:assert/strict'
import { BoxGeometry, Group, Mesh } from 'three'
import { measureModel } from './measure-model.mjs'

function stub() {
  return {
    getRenderTarget: () => null,
    getDrawingBufferSize: v => v.set(256, 256),
    shadowMap: { enabled: false }, xr: { enabled: false },
    info: { reset() { this.render = { calls: 0, triangles: 0 } } },
    render(scene, camera) {
      assert.ok(camera.isOrthographicCamera)
      this.info.render.calls++
      this.info.render.triangles += 12
    },
  }
}

test('reports only this frame and releases the scene even on an error', () => {
  const renderer = stub()
  const model = new Mesh(new BoxGeometry())
  model.position.set(10, 5, -3)
  for (let i = 0; i < 2; i++) {
    assert.deepEqual(measureModel(renderer, model), { calls: 1, triangles: 12 })
    assert.equal(model.parent, null)
    assert.deepEqual(model.position.toArray(), [10, 5, -3])
  }
  renderer.render = () => { throw Error('failed frame') }
  assert.throws(() => measureModel(renderer, model), /failed frame/)
  assert.equal(model.parent, null)
})

test('rejects ambiguous inputs', () => {
  const model = new Mesh(new BoxGeometry())
  const renderer = stub()
  assert.throws(() => measureModel(renderer, new Group()), /nonempty/)
  const parent = new Group().add(model)
  assert.throws(() => measureModel(renderer, model), /detached/)
  assert.equal(model.parent, parent)
  parent.remove(model)
  renderer.shadowMap.enabled = true
  assert.throws(() => measureModel(renderer, model), /dedicated/)
  renderer.shadowMap.enabled = false
  renderer.getDrawingBufferSize = v => v.set(256, 128)
  assert.throws(() => measureModel(renderer, model), /square/)
})

test('hallway toggles the lamp and leaves the three input scenes intact', async () => {
  const { measureHallway } = await import('./measure-hallway.mjs')
  const { MeshPhysicalMaterial } = await import('three')
  const models = [0, 1, 0].map(transmission =>
    new Group().add(new Mesh(new BoxGeometry(), new MeshPhysicalMaterial({ transmission }))))
  const renderer = stub()
  const frames = []
  renderer.render = scene => {
    const group = scene.children.find(o => o.isGroup)
    const [, table, first, second] = group.children
    assert.equal(first.children[0].geometry, second.children[0].geometry)
    frames.push([second.visible, table.children[0].material.transmission])
  }
  assert.equal(measureHallway(renderer, ...models).length, 4)
  assert.deepEqual(frames, [[false, 1], [true, 1], [false, 0], [true, 0]])
  assert.equal(models[1].children[0].material.transmission, 1)
  assert.ok(models.every(m => m.parent === null && m.position.length() === 0))
})
