import react from '@vitejs/plugin-react'
import { defineConfig } from 'vitest/config'

export default defineConfig({
  plugins: [react()],
  // three.js alone is larger than Vite's default 500 kB warning.
  build: { chunkSizeWarningLimit: 1300 },
  test: { include: ['src/**/*.test.ts'] },
})
