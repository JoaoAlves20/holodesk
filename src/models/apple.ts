import type { HologramModel } from '../hologram/model.ts'

export const apple: HologramModel = {
  id: 'apple',
  name: 'Maçã',
  parts: [
    {
      id: 'body',
      name: 'Polpa',
      shape: {
        kind: 'lathe',
        profile: [
          [0, -0.74],
          [0.2, -0.88],
          [0.48, -0.86],
          [0.78, -0.52],
          [0.98, 0],
          [0.98, 0.42],
          [0.76, 0.76],
          [0.44, 0.84],
          [0.18, 0.7],
          [0, 0.52],
        ],
      },
    },
    {
      id: 'stem',
      name: 'Cabo',
      shape: { kind: 'cylinder', radiusTop: 0.055, radiusBottom: 0.035, height: 0.62 },
      position: [0.05, 0.83, 0],
      rotation: [0, 0, -0.16],
    },
    {
      id: 'leaf',
      name: 'Folha',
      shape: { kind: 'sphere', radius: 0.3 },
      position: [0.38, 1.08, 0],
      rotation: [0.3, 0, 0.35],
      scale: [1, 0.09, 0.45],
    },
  ],
}
