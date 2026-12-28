import { Group, InstancedMesh, Matrix4 } from 'three';

// Pass a freshly loaded GLTFLoader result. Spacing is centre to centre in metres.
// This helper targets static, opaque fixtures. Keep light sources separate.
export function streetRow(gltf, count = 7, spacing = 6) {
  if (!Number.isSafeInteger(count) || count < 1 || count > 1000 ||
      !Number.isFinite(spacing) || spacing <= 0) throw new RangeError('Invalid row');
  const root = gltf.scene;
  if (root.parent || gltf.animations.length) throw new Error('Use a detached static model');
  root.updateMatrixWorld(true);
  const row = new Group();
  const shift = new Matrix4();
  const matrix = new Matrix4();
  const groups = [];
  root.traverseVisible(part => {
    if (part.isLight || part.isLine || part.isPoints || part.isSkinnedMesh ||
        part.isInstancedMesh || part.morphTargetInfluences || part.isCamera)
      throw new Error('Expected static meshes only');
    if (!part.isMesh) return;
    if (part.matrixWorld.determinant() <= 0 ||
        [part.material].flat().some(m => m.transparent || m.transmission > 0))
      throw new Error('Unsupported transform or material');
    // Both heads of a parking lot light share their mesh and material.
    let group = groups.find(g => g.geometry === part.geometry && g.material === part.material);
    if (!group) {
      group = { geometry: part.geometry, material: part.material, transforms: [] };
      groups.push(group);
    }
    group.transforms.push(part.matrixWorld);
  });
  for (const { geometry, material, transforms } of groups) {
    const batch = new InstancedMesh(geometry, material, count * transforms.length);
    let index = 0;
    for (let i = 0; i < count; i++) {
      shift.makeTranslation((i - (count - 1) / 2) * spacing, 0, 0);
      for (const local of transforms)
        batch.setMatrixAt(index++, matrix.multiplyMatrices(shift, local));
    }
    batch.instanceMatrix.needsUpdate = true;
    batch.computeBoundingSphere();
    row.add(batch);
  }
  if (!row.children.length) throw new Error('No visible meshes');
  return row;
}
