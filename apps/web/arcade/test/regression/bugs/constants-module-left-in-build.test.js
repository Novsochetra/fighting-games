import { mkdir, mkdtemp, readdir, rm, writeFile } from 'node:fs/promises';
import { tmpdir } from 'node:os';
import path from 'node:path';
import { afterAll, beforeAll, describe, expect, it } from 'vitest';
import { bundleGame } from '../../../build-steps/bundle-game.js';

// Map Sandbox's src/config.js holds only constants: the bundler wrote their values into the code
// that used them and named the module in no chunk, so the build kept it beside the bundles and in
// the game's download for offline
const GAME = {
  'index.html': '<script type="module" src="src/main.js"></script>',
  'src/main.js': "import { TILE } from './config.js';\nwindow.tile = TILE * 2;\n",
  'src/config.js': 'export const TILE = 16;\n',
};

let sourceRoot = '';
let gameRoot = '';

async function writeGame(root) {
  for (const [name, body] of Object.entries(GAME)) {
    await mkdir(path.dirname(path.join(root, name)), { recursive: true });
    await writeFile(path.join(root, name), body);
  }
}

beforeAll(async () => {
  sourceRoot = await mkdtemp(path.join(tmpdir(), 'constants-source-'));
  gameRoot = await mkdtemp(path.join(tmpdir(), 'constants-build-'));
  await writeGame(sourceRoot);
  await writeGame(gameRoot);
  await bundleGame({ sourceRoot, gameRoot });
}, 60000);

afterAll(async () => {
  await rm(sourceRoot, { recursive: true, force: true });
  await rm(gameRoot, { recursive: true, force: true });
});

describe('a module of constants alone, once the build has bundled the game', () => {
  it('is left out with the rest of the modules', async () => {
    const files = await readdir(gameRoot, { recursive: true });

    expect(files.filter((file) => file.endsWith('.js') && !file.startsWith('build'))).toEqual([]);
  });
});
