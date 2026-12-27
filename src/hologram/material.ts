import { AdditiveBlending, Color, DoubleSide, ShaderMaterial } from 'three'

export const HOLOGRAM_COLOR = '#35d6ff'

const vertexShader = /* glsl */ `
  varying vec3 vNormal;
  varying vec3 vToCamera;
  varying float vHeight;

  void main() {
    vec4 world = modelMatrix * vec4(position, 1.0);
    vec4 view = viewMatrix * world;
    vNormal = normalize(normalMatrix * normal);
    vToCamera = normalize(-view.xyz);
    vHeight = world.y;
    gl_Position = projectionMatrix * view;
  }
`

const fragmentShader = /* glsl */ `
  uniform vec3 uColor;
  uniform float uTime;
  varying vec3 vNormal;
  varying vec3 vToCamera;
  varying float vHeight;

  void main() {
    // Brighter where the surface turns away from the viewer: a glowing outline.
    float rim = pow(1.0 - abs(dot(normalize(vNormal), normalize(vToCamera))), 2.0);
    float scan = 0.8 + 0.2 * sin(vHeight * 90.0 - uTime * 3.0);
    gl_FragColor = vec4(uColor, (0.07 + 0.75 * rim) * scan);
  }
`

export class HologramMaterial extends ShaderMaterial {
  private readonly time = { value: 0 }

  constructor() {
    super({
      vertexShader,
      fragmentShader,
      transparent: true,
      depthWrite: false,
      side: DoubleSide,
      blending: AdditiveBlending,
    })
    this.uniforms = { uColor: { value: new Color(HOLOGRAM_COLOR) }, uTime: this.time }
  }

  /** Moves the scan lines forward. */
  advance(seconds: number) {
    this.time.value += seconds
  }
}
