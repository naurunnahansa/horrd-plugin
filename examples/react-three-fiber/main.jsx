import React, { Suspense, useMemo, useState } from 'react'
import { createRoot } from 'react-dom/client'
import { Canvas } from '@react-three/fiber'
import { Clone, OrbitControls, useGLTF } from '@react-three/drei'
import { Box3, Vector3 } from 'three'

function Row({ gap }) {
  const { scene } = useGLTF('/guest-chair.glb')
  const bounds = useMemo(() => new Box3().setFromObject(scene, true), [scene])
  const center = bounds.getCenter(new Vector3())
  const width = bounds.max.x - bounds.min.x
  return (
    <group dispose={null}>
      {[-1, 0, 1].map(i => (
        <group key={i} position={[i * (width + gap) - center.x, -bounds.min.y, -center.z]}>
          <Clone object={scene} />
        </group>
      ))}
    </group>
  )
}

function App() {
  const [gap, setGap] = useState(12)
  return <>
    <div id="scene">
      <Canvas frameloop="demand" camera={{ position: [1.2, 1.25, 3.7], fov: 33 }}>
        <hemisphereLight intensity={2.2} />
        <directionalLight position={[2, 4, 3]} intensity={2.7} />
        <Suspense fallback={null}><Row gap={gap / 100} /></Suspense>
        <OrbitControls target={[0, 0.4, 0]} enablePan={false} />
      </Canvas>
    </div>
    <label>Gap <input type="range" min="0" max="35" value={gap}
      onChange={event => setGap(Number(event.target.value))} /> {gap} cm</label>
  </>
}

createRoot(document.getElementById('root')).render(<App />)
