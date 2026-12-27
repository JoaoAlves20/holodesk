export function hasWebGL(): boolean {
  const context = document.createElement('canvas').getContext('webgl2')
  // Browsers limit how many contexts can be alive, so this one is released right away.
  context?.getExtension('WEBGL_lose_context')?.loseContext()
  return context !== null
}
