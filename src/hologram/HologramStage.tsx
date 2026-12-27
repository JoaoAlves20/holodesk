import { Canvas } from '@react-three/fiber'
import { AdditiveBlending, DoubleSide } from 'three'
import { HologramObject } from './HologramObject.tsx'
import { HOLOGRAM_COLOR } from './material.ts'
import type { HologramModel } from './model.ts'

const RINGS = [
  { inner: 1.18, outer: 1.2, opacity: 0.9 },
  { inner: 1.3, outer: 1.38, opacity: 0.25 },
  { inner: 1.5, outer: 1.51, opacity: 0.6 },
]

function Projector() {
  return (
    <group position={[0, -1.6, 0]} rotation={[-Math.PI / 2, 0, 0]} scale={0.75}>
      {RINGS.map(({ inner, outer, opacity }) => (
        <mesh key={inner}>
          <ringGeometry args={[inner, outer, 96]} />
          <meshBasicMaterial
            color={HOLOGRAM_COLOR}
            transparent
            opacity={opacity}
            side={DoubleSide}
            depthWrite={false}
            blending={AdditiveBlending}
          />
        </mesh>
      ))}
    </group>
  )
}

const prefersStillness = window.matchMedia('(prefers-reduced-motion: reduce)').matches

export function HologramStage({ model }: { model: HologramModel }) {
  return (
    <Canvas camera={{ position: [0, 1.1, 6], fov: 42 }} dpr={[1, 2]}>
      <color attach="background" args={['#000000']} />
      <group position={[0, 0.35, 0]}>
        <HologramObject model={model} spin={!prefersStillness} />
        <Projector />
      </group>
    </Canvas>
  )
}
