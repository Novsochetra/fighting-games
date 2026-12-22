import path from 'node:path';
import react from '@vitejs/plugin-react';
import { defineConfig } from 'vitest/config';

const TESTS = '*.test.{js,ts,tsx}';

const suite = (name) => ({
  extends: true,
  test: {
    name,
    include: [`apps/**/test/${name}/**/${TESTS}`, `tools/**/test/${name}/**/${TESTS}`],
  },
});

// The React plugin compiles the arcade's components for the tests as the build does.
export default defineConfig({
  plugins: [react()],
  resolve: {
    alias: [
      { find: /^@\//, replacement: `${path.join(import.meta.dirname, 'apps/web/arcade/src')}/` },
    ],
  },
  test: {
    // whole matches played in a test take seconds, and far longer while the computer is busy
    testTimeout: 30000,
    projects: [suite('unit'), suite('integration'), suite('regression')],
  },
});
