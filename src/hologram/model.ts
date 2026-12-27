/**
 * A hologram is plain data: a list of named parts, each one a simple shape.
 * Nothing in it is executable, so a model can later be loaded from a file or written by an AI.
 */
export type Vec3 = readonly [x: number, y: number, z: number]

export type Shape =
  | { kind: 'sphere'; radius: number }
  | { kind: 'cylinder'; radiusTop: number; radiusBottom: number; height: number }
  /** A profile of [radius, height] points, from bottom to top, spun around the vertical axis. */
  | { kind: 'lathe'; profile: readonly (readonly [radius: number, height: number])[] }

export interface HologramPart {
  id: string
  name: string
  shape: Shape
  position?: Vec3
  /** Radians, applied in XYZ order. */
  rotation?: Vec3
  scale?: Vec3
}

export interface HologramModel {
  id: string
  name: string
  parts: readonly HologramPart[]
}
