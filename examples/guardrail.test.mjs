import test from 'node:test'
import assert from 'node:assert/strict'
import { Box3, BoxGeometry, Mesh, Vector3 } from 'three'
import { guardrailRun } from './guardrail.mjs'
import { placeOnGround } from './placement.mjs'

test('five offset sections span eight metres without changing the template', () => {
  const mesh = new Mesh(new BoxGeometry(1.6, 0.676, 0.224).translate(0, 0.338, 0.042))
  const run = guardrailRun(mesh)
  const bounds = new Box3().setFromObject(run, true)
  assert.equal(run.children.length, 5)
  assert.ok(Math.abs(bounds.min.x) < 1e-6 && Math.abs(bounds.max.x - 8) < 1e-6)
  assert.ok(Math.abs(bounds.min.y) < 1e-6 && Math.abs(bounds.getCenter(new Vector3()).z) < 1e-6)
  assert.equal(mesh.position.length(), 0)
  assert.throws(() => placeOnGround(run.children[0], 0, 0), /detached/)
})
