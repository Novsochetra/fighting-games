import { cp, mkdtemp, readdir, readFile, rm } from 'node:fs/promises';
import { tmpdir } from 'node:os';
import path from 'node:path';
import { Linter } from 'eslint';
import { afterAll, beforeAll, describe, expect, it } from 'vitest';
import { bundleGame, entriesOf } from '../../../build-steps/bundle-game.js';
import { offlineListOf } from '../../../../../server/src/offline/game-files.js';
import { GAMES_ROOT, WEB_ROOT } from '../../../../../server/src/paths.js';
import { isPublishedPath } from '../../../../../server/src/public-files.js';

// Garuda Skies starts a Web Worker, which vite builds apart from the page that starts it
const SOURCE = path.join(GAMES_ROOT, 'garuda-skies');
let gameRoot = '';
let bundles = [];
let worker = '';

const read = (file) => readFile(path.join(gameRoot, file), 'utf8');
const codeOf = async (names) =>
  Promise.all(names.map(async (name) => ({ name, code: await read(`build/${name}`) })));
const slashed = (file) => file.split(path.sep).join('/');

beforeAll(async () => {
  gameRoot = await mkdtemp(path.join(tmpdir(), 'bundled-worker-game-'));
  await cp(SOURCE, gameRoot, {
    recursive: true,
    filter: (source) => isPublishedPath(WEB_ROOT, source),
  });
  await bundleGame({ sourceRoot: SOURCE, gameRoot });
  const built = await readdir(path.join(gameRoot, 'build'), { recursive: true });
  bundles = built.map(slashed).filter((name) => name.endsWith('.js'));
  worker = bundles.find((name) => /(^|\/)world-worker-[\w-]{8}\.js$/.test(name));
}, 60000);

afterAll(() => rm(gameRoot, { recursive: true, force: true }));

describe('a game with a Web Worker, bundled by the build', () => {
  it('runs its page from a bundle in its own build folder', async () => {
    const scripts = entriesOf(await read('index.html'));

    expect(scripts).toEqual([expect.stringMatching(/^build\/src-main-[\w-]{8}\.js$/)]);
    expect(bundles).toContain(path.basename(scripts[0]));
  });

  it('builds the worker as a bundle of its own, which loads nothing from outside', async () => {
    expect(worker).toBeDefined();

    expect(await read(`build/${worker}`)).not.toMatch(/\bfrom\s*"(?!\.\/)/);
  });

  it('starts the worker by a name beside the bundle, never from the server’s root', async () => {
    const page = await codeOf(bundles.filter((name) => name !== worker));
    const starting = page.filter(({ code }) => code.includes('new Worker('));
    const addresses = starting.flatMap(({ code }) =>
      [...code.matchAll(/["'`]([^"'`]*world-worker[^"'`]*)["'`]/g)].map((match) => match[1]),
    );

    expect(starting.length).toBeGreaterThan(0);
    expect(addresses.length).toBeGreaterThan(0);
    for (const { name, code } of starting) {
      expect(code).toContain('import.meta.url');
      for (const address of addresses) {
        expect(path.posix.join(path.posix.dirname(name), address)).toBe(worker);
        expect(address.startsWith('/')).toBe(false);
      }
    }
  });

  it('leaves no module of the game’s source behind', async () => {
    const files = await readdir(gameRoot, { recursive: true });
    const left = files.map(slashed).filter((file) => /^src\/.*\.js$/.test(file));

    expect(left).toEqual([]);
  });

  it('keeps every bundle to ES2021, which phones on Chrome 85 and Safari 14 read', async () => {
    const linter = new Linter();
    const config = [{ languageOptions: { ecmaVersion: 2021, sourceType: 'module' } }];

    for (const { name, code } of await codeOf(bundles)) {
      const problems = linter.verify(code, config, { filename: name });

      expect(problems.filter((problem) => problem.fatal)).toEqual([]);
    }
    // it parses every bundle whole, longer while the whole suite runs
  }, 30000);

  it('keeps the worker in the game’s download for offline', async () => {
    const { files } = await offlineListOf(gameRoot);

    expect(files).toContain(`build/${worker}`);
  });
});
