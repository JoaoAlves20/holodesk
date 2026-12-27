import { useFrame } from '@react-three/fiber'
import { useEffect, useMemo, useRef } from 'react'
import { AdditiveBlending, EdgesGeometry, type Group } from 'three'
import { buildGeometry, fitModel } from './geometry.ts'
import { HOLOGRAM_COLOR, HologramMaterial } from './material.ts'
import type { HologramModel, HologramPart } from './model.ts'

const FIT_RADIUS = 1.6
const TURN_SPEED = 0.35

function Part({ part, material }: { part: HologramPart; material: HologramMaterial }) {
  const { solid, edges } = useMemo(() => {
    const geometry = buildGeometry(part.shape)
    return { solid: geometry, edges: new EdgesGeometry(geometry, 1) }
  }, [part.shape])

  useEffect(
    () => () => {
      solid.dispose()
      edges.dispose()
    },
    [solid, edges],
  )

  return (
    <group position={part.position} rotation={part.rotation} scale={part.scale}>
      <mesh geometry={solid} material={material} />
      <lineSegments geometry={edges}>
        <lineBasicMaterial
          color={HOLOGRAM_COLOR}
          transparent
          opacity={0.22}
          depthWrite={false}
          blending={AdditiveBlending}
        />
      </lineSegments>
    </group>
  )
}

export function HologramObject({ model, spin }: { model: HologramModel; spin: boolean }) {
  const group = useRef<Group>(null)
  const material = useMemo(() => new HologramMaterial(), [])
  const { scale, offset } = useMemo(() => fitModel(model, FIT_RADIUS), [model])

  useEffect(() => () => material.dispose(), [material])

  useFrame((_, delta) => {
    if (!spin || !group.current) return
    group.current.rotation.y += delta * TURN_SPEED
    material.advance(delta)
  })

  return (
    <group ref={group}>
      <group position={offset} scale={scale}>
        {model.parts.map((part) => (
          <Part key={part.id} part={part} material={material} />
        ))}
      </group>
    </group>
  )
}
