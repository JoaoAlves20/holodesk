import { HologramStage } from './hologram/HologramStage.tsx'
import { apple } from './models/apple.ts'
import { hasWebGL } from './webgl.ts'

const model = apple
const canRender = hasWebGL()

export function App() {
  if (!canRender) {
    return (
      <main className="message">
        <h1>Seu navegador não conseguiu abrir o 3D</h1>
        <p>
          Ative a aceleração de hardware nas configurações do navegador e abra esta página de novo.
        </p>
      </main>
    )
  }

  return (
    <main className="stage" aria-label={`Holograma: ${model.name}`}>
      <HologramStage model={model} />
      <h1 className="label">{model.name}</h1>
    </main>
  )
}
