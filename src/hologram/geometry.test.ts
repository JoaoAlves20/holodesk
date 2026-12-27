import { Vector3 } from 'three'
import { describe, expect, it } from 'vitest'
import { apple } from '../models/apple.ts'
import { buildGeometry, fitModel, modelBounds } from './geometry.ts'
import type { HologramModel, Shape } from './model.ts'

const shapes: Shape[] = [
  { kind: 'sphere', radius: 1 },
  { kind: 'cylinder', radiusTop: 0.5, radiusBottom: 1, height: 2 },
  ...apple.parts.map((part) => part.shape),
]

describe('buildGeometry', () => {
  it.each(shapes)('builds a surface with finite coordinates for $kind', (shape) => {
    const position = buildGeometry(shape).getAttribute('position')
    expect(position.count).toBeGreaterThan(0)
    expect(Array.from(position.array).every(Number.isFinite)).toBe(true)
  })

  it('keeps a smoothed profile on the positive side of the axis', () => {
    const geometry = buildGeometry({
      kind: 'lathe',
      profile: [
        [1, 0],
        [0, 0.1],
        [0, 0.2],
        [1, 0.3],
      ],
    })
    // The first ring of a lathe lies on the plane x = 0, so its z is the radius itself.
    const position = geometry.getAttribute('position')
    for (let i = 0; i <= 20; i++) expect(position.getZ(i)).toBeGreaterThanOrEqual(0)
  })
})

describe('fitModel', () => {
  const far: HologramModel = {
    id: 'far',
    name: 'Far and large',
    parts: [
      { id: 'a', name: 'A', shape: { kind: 'sphere', radius: 40 }, position: [300, -20, 5] },
      { id: 'b', name: 'B', shape: { kind: 'sphere', radius: 10 }, position: [400, 0, 0] },
    ],
  }

  it.each([apple, far])('centres $name and gives it the requested size', (model) => {
    const { scale, offset } = fitModel(model, 1.6)
    const bounds = modelBounds(model)
    const center = bounds
      .getCenter(new Vector3())
      .multiplyScalar(scale)
      .add(new Vector3(...offset))
    expect(center.length()).toBeCloseTo(0)
    expect((bounds.getSize(new Vector3()).length() / 2) * scale).toBeCloseTo(1.6)
  })

  it('applies the position and scale of each part', () => {
    const model: HologramModel = {
      id: 'm',
      name: 'M',
      parts: [
        {
          id: 'p',
          name: 'P',
          shape: { kind: 'sphere', radius: 1 },
          position: [5, 0, 0],
          scale: [1, 2, 1],
        },
      ],
    }
    const bounds = modelBounds(model)
    expect(bounds.min.x).toBeCloseTo(4)
    expect(bounds.max.y).toBeCloseTo(2)
  })
})

describe('apple', () => {
  it('has a unique id for every part', () => {
    const ids = apple.parts.map((part) => part.id)
    expect(new Set(ids).size).toBe(ids.length)
  })
})
