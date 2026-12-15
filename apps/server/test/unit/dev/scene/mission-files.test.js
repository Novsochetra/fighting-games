import { mkdir, mkdtemp, rm, writeFile } from 'node:fs/promises';
import os from 'node:os';
import path from 'node:path';
import { pathToFileURL } from 'node:url';
import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import {
  findDocument,
  readMissionFiles,
  withOutsideImportsPinned,
} from '../../../../src/dev/scene/mission-files.js';
import { loadParser } from '../../../../src/dev/scene/source-tree.js';
import { sameSpec } from '../../../../src/dev/scene/workbench.js';

let gamesRoot;
let specs;

beforeEach(async () => {
  gamesRoot = await mkdtemp(path.join(os.tmpdir(), 'scene-files-'));
  specs = path.join(gamesRoot, 'game', 'src', 'data', 'missions', 'specs');
  await mkdir(specs, { recursive: true });
  await writeFile(
    path.join(specs, '..', 'index.js'),
    "import { A } from './specs/01-a.js';\nimport { B as BEE } from './specs/02-b.js';\nexport const MISSION_SPECS = [A, BEE];\n",
  );
  const backdrops = path.join(gamesRoot, 'game', 'src', 'data', 'backdrops');
  await mkdir(backdrops, { recursive: true });
  await writeFile(
    path.join(backdrops, 'index.js'),
    "import { LAKE } from './lake.js';\nexport const PAINTED_BACKDROPS = { lake: LAKE };\n",
  );
  await writeFile(
    path.join(specs, '02-b.js'),
    "import { YARD } from './02-b-yard.js';\nexport const B = { zones: [YARD] };\n",
  );
  await writeFile(
    path.join(specs, '02-b-yard.js'),
    "import { band } from '../helpers.js';\nexport const YARD = {};\n",
  );
});

afterEach(() => rm(gamesRoot, { recursive: true, force: true }));

describe("a mission's files", () => {
  it('are found by its place in MISSION_SPECS, by the name its file exports', async () => {
    const ts = await loadParser();

    expect(await findDocument(ts, { gamesRoot, game: 'game', mission: 1 })).toEqual({
      file: path.join(specs, '02-b.js'),
      exportName: 'B',
    });
    expect(await findDocument(ts, { gamesRoot, game: 'game', mission: 5 })).toBeNull();
    expect(await findDocument(ts, { gamesRoot, game: 'none', mission: 0 })).toBeNull();
    expect(await findDocument(ts, { gamesRoot, game: 'game', backdrop: 'lake' })).toEqual({
      file: path.join(gamesRoot, 'game', 'src', 'data', 'backdrops', 'lake.js'),
      exportName: 'LAKE',
    });
    expect(await findDocument(ts, { gamesRoot, game: 'game', backdrop: 'sea' })).toBeNull();
  });

  it('are its spec and what it takes from its own folder, not the helpers above', async () => {
    const ts = await loadParser();
    const { files } = await readMissionFiles(ts, path.join(specs, '02-b.js'));

    expect([...files.keys()].map((file) => path.basename(file)).sort()).toEqual([
      '02-b-yard.js',
      '02-b.js',
    ]);
  });

  it('reach the helpers above by their full address once copied elsewhere', async () => {
    const ts = await loadParser();
    const file = path.join(specs, '02-b-yard.js');
    const text = "import { band } from '../helpers.js';\nimport { X } from './02-b.js';\n";
    const helpers = pathToFileURL(path.join(specs, '..', 'helpers.js')).href;

    expect(withOutsideImportsPinned(ts, { file, text })).toBe(
      `import { band } from ${JSON.stringify(helpers)};\nimport { X } from './02-b.js';\n`,
    );
  });
});

describe('two specs', () => {
  it('are the same whatever order their keys were written in', () => {
    expect(sameSpec({ a: 1, b: [{ x: 1, y: 2 }] }, { b: [{ y: 2, x: 1 }], a: 1 })).toBe(true);
    expect(sameSpec({ a: [1, 2] }, { a: [2, 1] })).toBe(false);
  });
});
