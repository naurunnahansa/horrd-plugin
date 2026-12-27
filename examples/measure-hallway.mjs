import { Box3, Group, Vector3 } from 'three'
import { measureModel } from './measure-model.mjs'

// Three static, Y-up GLTFLoader scenes. Cloning a scene shares its geometry and materials.
export function measureHallway(renderer, rocker, acrylic, light) {
  const group = new Group()
  function place(source, x, y, z) {
    const copy = source.clone(true)
    const center = new Box3().setFromObject(copy, true).getCenter(new Vector3())
    copy.position.add(new Vector3(x, y, z).sub(center))
    group.add(copy)
    return copy
  }
  place(rocker, 0, 1.05, 0)
  const table = place(acrylic, 0, 0.2025, 0.35)
  place(light, -0.46, 1.45, 0)
  const second = place(light, 0.46, 1.45, 0)
  const materials = new Map()
  function opaque(m) {
    if (!(m.transmission > 0)) return m
    if (!materials.has(m)) {
      const copy = m.clone()
      copy.transmission = 0
      materials.set(m, copy)
    }
    return materials.get(m)
  }
  const rows = []
  try {
    for (const mode of ['original', 'table transmission off']) {
      if (mode !== 'original') table.traverse(o => {
        if (o.isMesh) o.material = Array.isArray(o.material) ? o.material.map(opaque) : opaque(o.material)
      })
      for (const lights of [1, 2]) {
        second.visible = lights === 2
        rows.push({ mode, lights, ...measureModel(renderer, group) })
      }
    }
    return rows
  } finally {
    for (const m of materials.values()) m.dispose()
  }
}
