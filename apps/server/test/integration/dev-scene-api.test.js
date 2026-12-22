import { copyFile, mkdir, mkdtemp, readFile, rm, writeFile } from 'node:fs/promises';
import os from 'node:os';
import path from 'node:path';
import { pathToFileURL } from 'node:url';
import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { specFingerprint } from '../../../web/games/steel-and-dust-2/dev/tour/src/editor/spec-ops.js';
import { createDevRoutes, DEV_SCENE_PATH } from '../../src/dev/dev-routes.js';
import { startTestServer } from '../support/test-server.js';

const REPO_ROOT = path.join(import.meta.dirname, '../../../..');

// a game written as Steel & Dust writes its missions: an index listing the specs, a spec taking a
// zone from a file beside it, helpers in the folder above, and a row of stones worked out in code
const FILES = {
  'index.js': [
    "import { ROAD } from './specs/01-road.js';",
    '',
    'export const MISSION_SPECS = [ROAD];',
    '',
  ],
  'covers.js': [
    'export const cover = (at, name) => [at, `cover-${name}`, { width: 41, height: 40 }];',
    '',
  ],
  'helpers.js': [
    'export const band = (name, from, count) =>',
    '  Array.from({ length: count }, (_, i) => [from + i * 32, name]);',
    '',
  ],
  'specs/01-road.js': [
    "import { YARD } from './01-road-yard.js';",
    '',
    "export const ROAD = { name: 'Road', zones: [YARD] };",
    '',
  ],
  'specs/01-road-yard.js': [
    "import { band } from '../helpers.js';",
    "import { cover } from '../covers.js';",
    '',
    'export const YARD = {',
    "  label: 'Yard',",
    '  screens: 2,',
    "  platforms: [{ at: 488, width: 88, top: 0, kind: 'raft' }],",
    '  fences: [300],',
    "  covers: [cover(232, 'lintel'), cover(600, 'cart')],",
    "  breakables: [[160, 'jar'], [296, 'basket', 'top']],",
    '  dress: [',
    "    ...band('kerb', 400, 3),",
    "    ...[368, 472].map((at) => [at, 'ripple', 148]),",
    "    [630, 'egret'],",
    "    [24, 'pedestal', 'behind'],",
    '  ],',
    '};',
    '',
  ],
};

// a road's painted backdrop, its zone scene in a file beside it
const BACKDROP_FILES = {
  'index.js': [
    "import { YARD_BACKDROP } from './yard.js';",
    '',
    'export const PAINTED_BACKDROPS = { yard: YARD_BACKDROP };',
    '',
  ],
  'yard.js': [
    "import { YARD_SCENES } from './yard-scenes.js';",
    '',
    "export const YARD_BACKDROP = { folder: 'yard', scenes: YARD_SCENES };",
    '',
  ],
  'yard-scenes.js': [
    'export const YARD_SCENES = {',
    '  village: {',
    "    layers: [{ name: 'village-near', parallax: 0.45 }],",
    "    fronts: [{ name: 'village-front', parallax: 1.2, offsetY: 46, lights: [[72, 150]] }],",
    '  },',
    '};',
    '',
  ],
};

let gamesRoot;
let server;
let missions;

const yardFile = () => path.join(missions, 'specs', '01-road-yard.js');

async function currentSpec() {
  const url = `${pathToFileURL(path.join(missions, 'specs', '01-road.js')).href}?${Math.random()}`;

  return (await import(url)).ROAD;
}

async function put(ops, { base, headers = {} } = {}) {
  const body = {
    game: 'steel-and-dust-2',
    mission: 0,
    base: base ?? specFingerprint(await currentSpec()),
    ops,
  };

  return fetch(`${server.baseUrl}${DEV_SCENE_PATH}`, {
    method: 'PUT',
    headers: { 'Content-Type': 'application/json', Origin: server.baseUrl, ...headers },
    body: JSON.stringify(body),
  });
}

const set = (list, index, field, value) => ({
  op: 'set',
  zone: 0,
  list,
  index,
  path: field,
  value,
});

beforeEach(async () => {
  gamesRoot = await mkdtemp(path.join(os.tmpdir(), 'arcade-scene-'));
  missions = path.join(gamesRoot, 'steel-and-dust-2', 'src', 'data', 'missions');
  await mkdir(path.join(missions, 'specs'), { recursive: true });
  await Promise.all(
    Object.entries(FILES).map(([file, lines]) =>
      writeFile(path.join(missions, file), lines.join('\n')),
    ),
  );
  const backdrops = path.join(gamesRoot, 'steel-and-dust-2', 'src', 'data', 'backdrops');
  await mkdir(backdrops, { recursive: true });
  await Promise.all(
    Object.entries(BACKDROP_FILES).map(([file, lines]) =>
      writeFile(path.join(backdrops, file), lines.join('\n')),
    ),
  );
  await copyFile(
    path.join(REPO_ROOT, '.prettierrc.json'),
    path.join(gamesRoot, '.prettierrc.json'),
  );
  server = await startTestServer({ devRoutes: createDevRoutes({ gamesRoot }) });
});

afterEach(async () => {
  await server?.close();
  await rm(gamesRoot, { recursive: true, force: true });
});

describe('saving a scene edited on the map tour under npm run dev', () => {
  it('writes each step on the one number or entry it changes, and nothing else', async () => {
    const response = await put([
      set('dress', 5, [0], 655),
      set('dress', 5, [2], 6),
      set('dress', 3, [0], 370),
      { op: 'copy', zone: 0, list: 'dress', index: 5, value: [671, 'egret', 6] },
      set('dress', 7, [2], null),
      set('platforms', 0, ['at'], 490),
      set('fences', 0, [], 310),
      { op: 'remove', zone: 0, list: 'breakables', index: 0 },
    ]);

    expect(response.status).toBe(200);
    expect(await response.json()).toEqual({ saved: true, files: ['01-road-yard.js'] });
    const written = await readFile(yardFile(), 'utf8');
    expect(written).toContain("...[370, 472].map((at) => [at, 'ripple', 148]),");
    expect(written).toContain("[655, 'egret', 6],\n    [671, 'egret', 6],");
    expect(written).toContain("[24, 'pedestal'],");
    expect(written).toContain("platforms: [{ at: 490, width: 88, top: 0, kind: 'raft' }],");
    expect(written).toContain('fences: [310],');
    expect(written).toContain("breakables: [[296, 'basket', 'top']],");
    expect(written).toContain("...band('kerb', 400, 3),");
  });

  it('refuses a piece worked out in code, and writes nothing', async () => {
    const before = await readFile(yardFile(), 'utf8');
    const response = await put([set('dress', 1, [0], 440)]);

    expect(response.status).toBe(422);
    expect((await response.json()).error).toMatch(/kerb .* is worked out in code/);
    expect(await readFile(yardFile(), 'utf8')).toBe(before);
  });

  it('refuses an edit made on a spec the files no longer say', async () => {
    const response = await put([set('dress', 5, [0], 655)], { base: '1-deadbeef' });

    expect(response.status).toBe(409);
  });

  it('refuses what is not an edit, and a call from another site', async () => {
    expect(
      (await put([{ op: 'set', zone: 0, list: 'waves', index: 0, path: [0], value: 1 }])).status,
    ).toBe(400);
    expect((await put([set('dress', 5, [0], 'x y')])).status).toBe(400);
    expect(
      (await put([set('dress', 5, [0], 655)], { headers: { Origin: 'https://other.example' } }))
        .status,
    ).toBe(403);
  });

  it('says so for a mission the game does not have', async () => {
    const body = {
      game: 'steel-and-dust-2',
      mission: 4,
      base: 'x',
      ops: [set('dress', 0, [0], 1)],
    };
    const response = await fetch(`${server.baseUrl}${DEV_SCENE_PATH}`, {
      method: 'PUT',
      headers: { 'Content-Type': 'application/json', Origin: server.baseUrl },
      body: JSON.stringify(body),
    });

    expect(response.status).toBe(404);
  });
});

describe('saving a thing raised that its entry has no height for', () => {
  it('writes the entry out whole in its place: a fence as [place, height], a cover made by a helper', async () => {
    const response = await put([
      set('fences', 0, [], [300, 5]),
      { op: 'set', zone: 0, list: 'covers', index: 0, path: [2, 'where'], value: 6 },
    ]);

    expect(response.status).toBe(200);
    const written = await readFile(yardFile(), 'utf8');
    expect(written).toContain('fences: [[300, 5]],');
    expect(written).toContain(
      "covers: [[232, 'cover-lintel', { width: 41, height: 40, where: 6 }], cover(600, 'cart')],",
    );
  });
});

describe("saving a road's painted layers moved on the map tour", () => {
  it('writes the shift and the drop of the layer it moved, and nothing else', async () => {
    const file = path.join(
      gamesRoot,
      'steel-and-dust-2',
      'src',
      'data',
      'backdrops',
      'yard-scenes.js',
    );
    const url = `${pathToFileURL(path.join(path.dirname(file), 'index.js')).href}?${Math.random()}`;
    const { PAINTED_BACKDROPS } = await import(url);
    const at = ['scenes', 'village', 'fronts', 0];
    const response = await fetch(`${server.baseUrl}${DEV_SCENE_PATH}`, {
      method: 'PUT',
      headers: { 'Content-Type': 'application/json', Origin: server.baseUrl },
      body: JSON.stringify({
        game: 'steel-and-dust-2',
        backdrop: 'yard',
        base: specFingerprint(PAINTED_BACKDROPS.yard),
        ops: [
          { op: 'set', at, path: ['offsetY'], value: 36 },
          { op: 'set', at, path: ['shiftX'], value: 51 },
        ],
      }),
    });

    expect(response.status).toBe(200);
    expect(await response.json()).toEqual({ saved: true, files: ['yard-scenes.js'] });
    const written = await readFile(file, 'utf8');
    expect(written).toContain(
      "{ name: 'village-front', parallax: 1.2, offsetY: 36, lights: [[72, 150]], shiftX: 51 },",
    );
    expect(written).toContain("layers: [{ name: 'village-near', parallax: 0.45 }],");
  });
});

describe('the scene route outside npm run dev', () => {
  it('is not there', async () => {
    await server.close();
    server = await startTestServer();
    const response = await put([set('dress', 5, [0], 655)]);

    expect(response.status).not.toBe(200);
    expect(await readFile(yardFile(), 'utf8')).toContain("[630, 'egret'],");
  });
});
