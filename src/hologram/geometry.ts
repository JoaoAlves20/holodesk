import {
  Box3,
  type BufferGeometry,
  CylinderGeometry,
  Euler,
  LatheGeometry,
  Matrix4,
  Quaternion,
  SphereGeometry,
  SplineCurve,
  Vector2,
  Vector3,
} from 'three'
import type { HologramModel, HologramPart, Shape } from './model.ts'

const SEGMENTS = 32
const PROFILE_POINTS = 20

export function buildGeometry(shape: Shape): BufferGeometry {
  switch (shape.kind) {
    case 'sphere':
      return new SphereGeometry(shape.radius, SEGMENTS, SEGMENTS / 2)
    case 'cylinder':
      return new CylinderGeometry(
        shape.radiusTop,
        shape.radiusBottom,
        shape.height,
        SEGMENTS / 2,
        1,
      )
    case 'lathe': {
      const curve = new SplineCurve(shape.profile.map(([r, y]) => new Vector2(r, y)))
      // Smoothing can overshoot the axis, and a negative radius would fold the surface.
      const points = curve
        .getPoints(PROFILE_POINTS)
        .map((point) => new Vector2(Math.max(0, point.x), point.y))
      return new LatheGeometry(points, SEGMENTS)
    }
  }
}

export function partMatrix(part: HologramPart): Matrix4 {
  return new Matrix4().compose(
    new Vector3(...(part.position ?? [0, 0, 0])),
    new Quaternion().setFromEuler(new Euler(...(part.rotation ?? [0, 0, 0]))),
    new Vector3(...(part.scale ?? [1, 1, 1])),
  )
}

export function modelBounds(model: HologramModel): Box3 {
  const bounds = new Box3()
  for (const part of model.parts) {
    const geometry = buildGeometry(part.shape).applyMatrix4(partMatrix(part))
    geometry.computeBoundingBox()
    if (geometry.boundingBox) bounds.union(geometry.boundingBox)
    geometry.dispose()
  }
  return bounds
}

/** Centres any model and scales it to the same size, so a car and an apple both fit the stage. */
export function fitModel(model: HologramModel, size: number): { scale: number; offset: Vec3Tuple } {
  const bounds = modelBounds(model)
  const center = bounds.getCenter(new Vector3())
  const radius = bounds.getSize(new Vector3()).length() / 2
  const scale = radius > 0 ? size / radius : 1
  return { scale, offset: [-center.x * scale, -center.y * scale, -center.z * scale] }
}

type Vec3Tuple = [number, number, number]
